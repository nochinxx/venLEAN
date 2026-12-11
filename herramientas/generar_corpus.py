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
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cotejar import extraer_articulos  # noqa: E402
from clasificar import clasificar  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
BASE = RAIZ / "fuentes/go-5908-2009/cebm-texto.md"
CONTRA = RAIZ / "fuentes/go-5908-2009/tsj-texto.md"
SALIDA = RAIZ / "VenLEAN/Const/Corpus.lean"
TOTAL = 350

# Veredicto del cotejo -> constructor de Lean.
CTOR = {
    "IDENTICO": "Cotejo.identico",
    "TIPOGRAFIA": "Cotejo.tipografia",
    "MAYUSCULAS": "Cotejo.mayusculas",
    "TILDES": "Cotejo.tildes",
    "PUNTUACION": "Cotejo.puntuacion",
    "SUSTANTIVA": "Cotejo.sinResolver",
    "AUSENTE": "Cotejo.sinResolver",
    "SIN_BASE": "Cotejo.sinResolver",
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
    for n in range(1, TOTAL + 1):
        ab = base.get(n) or []
        ao = otro.get(n) or []
        if not ab:
            print(f"AVISO: artículo {n} no se extrajo del texto base", file=sys.stderr)
            continue
        # Primera aparición = cuerpo de 1999.
        cat = clasificar(ab[0], ao[0]) if ao else "AUSENTE"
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
  /-- El cotejo automático no concluye. NO significa que difieran. -/
  | sinResolver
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

/-- El cuerpo tiene exactamente {total} artículos. -/
theorem hay_{total}_articulos : corpus.length = {total} := by
  rfl

/-- Están numerados de 1 a {total}, **sin huecos y sin repeticiones**. -/
theorem numeracion_completa : numeros = List.range' 1 {total} := by
  rfl

/-- {identicos} artículos están corroborados por las dos ediciones. -/
theorem corroborados_son_{identicos} : corroborados.length = {identicos} := by
  rfl

/-!
### Una comprobación que NO está aquí

"Ningún artículo tiene texto vacío" se comprueba en `generar_corpus.py`, no en
Lean. `decide` sobre {total} cadenas agota el presupuesto del núcleo: se probó
con `maxHeartbeats` a 2.000.000 y seguía sin terminar en 72 segundos.

Se deja constancia en vez de disimularlo. Es un límite real de la herramienta, y
esa comprobación es por tanto **Lectura**, no **Lean**.
-/

#print axioms hay_{total}_articulos
#print axioms numeracion_completa
#print axioms corroborados_son_{identicos}

end VenLEAN.Const.Corpus
'''

if __name__ == "__main__":
    sys.exit(main())
