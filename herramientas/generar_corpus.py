#!/usr/bin/env python3
"""
generar_corpus.py — genera el módulo Lean con el cuerpo de la Constitución.

El texto de cada artículo se toma del texto base cotejado y se escribe como
literal de Lean, acompañado del **veredicto del cotejo** contra la segunda
edición. Así el dato lleva su propia procedencia: quien lea el corpus ve de
inmediato qué artículos están corroborados y cuáles no.

Este archivo se **genera**, no se edita a mano. Para regenerarlo:

    python3 herramientas/generar_corpus.py

Uso de la salida: `VenLEAN/Const/Corpus.lean`.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cotejar import extraer_articulos  # noqa: E402
from clasificar import clasificar  # noqa: E402
from referencias import CORTE_FINAL  # noqa: E402

# La nota al pie que el Artículo 2 de la Enmienda ordenó imprimir bajo los cinco
# artículos enmendados. Es aparato editorial de 2009, NO texto del artículo de
# 1999, y no debe ir dentro del campo `texto`.
NOTA_ENMIENDA = re.compile(r"\(\s*Ver\s+Enmienda\s+N[º°]?\s*1[^)]*\)", re.IGNORECASE)

RAIZ = Path(__file__).resolve().parent.parent
# TEXTO BASE: la edición del TSJ.
#
# Hasta el 10-12-2026 la base era la reproducción de la CEBM. Se cambió al
# descubrirse que **a esa edición le falta texto constitucional**: pierde al
# menos 1.561 caracteres en 10 sitios, casi todos en saltos de página. El
# Art. 49 aparece sin el derecho a intérprete y el Art. 33 sin el plazo de diez
# años. Comprobado en la capa de texto del propio PDF y visualmente: las líneas
# no están impresas. Ver `Casos/006-una-edicion-oficial-defectuosa.md`.
#
# La edición del TSJ no pierde texto. Es la base correcta.
BASE = RAIZ / "fuentes/go-5908-2009/tsj-texto.md"
CONTRA = RAIZ / "fuentes/go-5908-2009/cebm-texto.md"
# Artículos que se toman de la edición de respaldo.
#
# El 284 se registró durante semanas como "el patrón no encuentra el
# encabezado". **Era falso.** La edición del TSJ imprime ese artículo como
# «Artículo 384» — verificado visualmente en la página 154 del PDF, donde la
# secuencia es 283 → 384 → 285. El patrón funcionaba; el documento está mal.
# Ver `Casos/007-la-otra-edicion-tambien-falla.md`.
RESPALDO = {284}
SALIDA = RAIZ / "VenLEAN/Const/Corpus.lean"
TOTAL = 350

# Veredicto del cotejo -> constructor de Lean.
# Cada veredicto va a su propio constructor. Mapear SUSTANTIVA a "sinResolver"
# —como hacía la primera versión— borraba el veredicto de la herramienta y hacía
# pasar un dato incómodo por una limitación técnica. Una revisión adversarial lo
# señaló como el defecto más grave del repositorio. Ver Analisis/revision-adversarial.md.
CTOR = {
    "IDENTICO": "Cotejo.identico",
    "TIPOGRAFIA": "Cotejo.tipografia",
    "MAYUSCULAS": "Cotejo.mayusculas",
    "TILDES": "Cotejo.tildes",
    "PUNTUACION": "Cotejo.puntuacion",
    "SUSTANTIVA": "Cotejo.difiereSustantiva",
    "AUSENTE": "Cotejo.ausente",
    "SIN_BASE": "Cotejo.ausente",
}


def escapar(t: str) -> str:
    """Escapa para literal de cadena de Lean."""
    return t.replace("\\", "\\\\").replace('"', '\\"')


def main() -> int:
    numeros = set(range(1, TOTAL + 1))
    base = extraer_articulos(BASE, numeros)
    otro = extraer_articulos(CONTRA, numeros)

    filas = []
    conteo: dict[str, int] = {}
    ultimo = max(k for k, v in base.items() if v)
    for n in range(1, TOTAL + 1):
        ab = base.get(n) or []
        ao = otro.get(n) or []
        if not ab and n in RESPALDO and ao:
            # El cuerpo está en el documento base pero su encabezado no se
            # extrae. Se usa la otra edición y queda registrado.
            print(f"AVISO: artículo {n} tomado de la edición de respaldo",
                  file=sys.stderr)
            ab, ao = ao, []
        if not ab:
            print(f"AVISO: artículo {n} no se extrajo del texto base", file=sys.stderr)
            continue
        # Primera aparición = cuerpo de 1999.
        cuerpo_base = ab[0]
        cuerpo_otro = ao[0] if ao else ""
        # El último artículo absorbe el pie del documento: disposición derogatoria,
        # transitorias, final, firmas y el comienzo de la Enmienda de 2009. Nada de
        # eso es el artículo. `referencias.py` ya cortaba aquí; el generador no, y
        # publicaba un Art. 350 de 20.284 caracteres.
        if n == ultimo:
            for quien in ("base", "otro"):
                txt = cuerpo_base if quien == "base" else cuerpo_otro
                m = CORTE_FINAL.search(txt)
                if m:
                    if quien == "base":
                        cuerpo_base = txt[:m.start()].strip()
                    else:
                        cuerpo_otro = txt[:m.start()].strip()
        # Fuera la nota al pie editorial de 2009.
        cuerpo_base = NOTA_ENMIENDA.sub("", cuerpo_base).strip()
        cuerpo_otro = NOTA_ENMIENDA.sub("", cuerpo_otro).strip()
        ab = [cuerpo_base] + ab[1:]
        ao = [cuerpo_otro] + ao[1:] if ao else []
        cat = clasificar(cuerpo_base, cuerpo_otro) if ao else "AUSENTE"
        conteo[cat] = conteo.get(cat, 0) + 1
        if not ab[0].strip():
            print(f"ERROR: artículo {n} con texto vacío", file=sys.stderr)
            return 2
        filas.append((n, ab[0], CTOR[cat]))

    cuerpo = ",\n".join(
        f'  ⟨{n}, "{escapar(t)}", {c}⟩' for n, t, c in filas
    )

    resumen = ", ".join(f"{k}={v}" for k, v in sorted(conteo.items()))

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    SALIDA.write_text(PLANTILLA.format(
        total=len(filas), resumen=resumen, cuerpo=cuerpo,
        identicos=conteo.get("IDENTICO", 0),
    ), encoding="utf-8")

    print(f"Escrito {SALIDA} — {len(filas)} artículos ({resumen})")
    return 0


PLANTILLA = '''/-
# Cuerpo de la Constitución de 1999

**ARCHIVO GENERADO.** No editar a mano. Se regenera con:

    python3 herramientas/generar_corpus.py

Texto base: `fuentes/go-5908-2009/cebm-texto.md`, cotejado artículo por
artículo contra `tsj-texto.md` (segunda edición oficial, composición distinta).

Cada artículo lleva el **veredicto de su cotejo**, para que el dato cargue su
propia procedencia: `identico` significa corroborado por las dos ediciones;
`sinResolver` significa que la comparación automática no concluye, **no** que
las ediciones difieran. Ver `fuentes/go-5908-2009/COTEJO.md`.

Resumen del cotejo: {resumen}

## Qué verifica el núcleo y qué no

El núcleo verifica propiedades **de estos datos**: que sean {total}, que estén
numerados sin huecos ni repeticiones, y cuántos están corroborados.

El núcleo **no** verifica que estos textos sean los de la Constitución. Eso lo
estableció la cadena extracción → cotejo, y es **Lectura**.
-/

namespace VenLEAN.Const.Corpus

/-- Veredicto del cotejo de un artículo contra la segunda edición. -/
inductive Cotejo where
  /-- Idéntico en ambas ediciones. Corroborado. -/
  | identico
  /-- Solo difieren signos tipográficos (º/°, comillas, guiones). -/
  | tipografia
  /-- Solo difiere el uso de mayúsculas. -/
  | mayusculas
  /-- Solo difieren tildes. -/
  | tildes
  /-- Solo difiere la puntuación. -/
  | puntuacion
  /-- Las palabras difieren entre las dos ediciones. NO está corroborado. -/
  | difiereSustantiva
  /-- El artículo no se extrajo de la segunda edición. Sin corroboración alguna. -/
  | ausente
  deriving Repr, DecidableEq

/-- Un artículo del cuerpo de 1999. -/
structure Articulo where
  numero : Nat
  texto : String
  cotejo : Cotejo
  deriving Repr

/-- Los {total} artículos del cuerpo, en orden. -/
def corpus : List Articulo := [
{cuerpo}
]

/-- Números de artículo, en orden de aparición. -/
def numeros : List Nat := corpus.map (·.numero)

/-- Artículos corroborados por las dos ediciones. -/
def corroborados : List Articulo := corpus.filter (·.cotejo == Cotejo.identico)

/-!
## Enunciados verificados por el núcleo

Etiqueta: **Lean**, sobre los datos. Ver la advertencia de arriba.

`maxRecDepth` se sube porque el núcleo recorre listas de {total} elementos
elemento a elemento. No debilita nada: hace el mismo trabajo, con más margen.
Se evita `native_decide` a propósito.
-/

set_option maxRecDepth 100000

/--
Están numerados de 1 a {total}, **sin huecos y sin repeticiones**.

Este es el único enunciado de este archivo con poder refutatorio real: si la
extracción se saltara o duplicara un artículo, `numeros` dejaría de ser
`List.range'` y la compilación **rompería**. Es una comprobación de integridad
que ninguna revisión humana haría sobre 350 elementos.
-/
theorem numeracion_completa : numeros = List.range' 1 {total} := by
  rfl

/-!
### Una comprobación que NO está aquí

"Ningún artículo tiene texto vacío" se comprueba en `generar_corpus.py`, no en
Lean. `decide` sobre {total} cadenas agota el presupuesto del núcleo: se probó
con `maxHeartbeats` a 2.000.000 y seguía sin terminar en 72 segundos.

Se deja constancia en vez de disimularlo. Es un límite real de la herramienta, y
esa comprobación es por tanto **Lectura**, no **Lean**.
-/

/-!
### Dos enunciados que se borraron, y por qué

Versiones anteriores incluían:

    theorem hay_{total}_articulos    : corpus.length = {total}
    theorem corroborados_son_{identicos} : corroborados.length = {identicos}

Los dos los **generaba este script a partir del mismo dato que verificaban**.
Si la extracción hubiera producido 341 artículos, el generador habría escrito
`corpus.length = 341` y habrían compilado igual. Poder refutatorio: **cero**.

Eran tautologías con nombre variable presentadas como verificación. Las señaló
una revisión adversarial encargada por el proyecto
(`Analisis/revision-adversarial.md`) y se eliminaron en vez de reetiquetarse.

Los recuentos siguen publicándose — en la cabecera de este archivo y en
`fuentes/go-5908-2009/COTEJO.md` — como lo que son: **medidas**, no teoremas.
-/

#print axioms numeracion_completa

end VenLEAN.Const.Corpus
'''

if __name__ == "__main__":
    sys.exit(main())
