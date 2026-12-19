#!/usr/bin/env python3
"""
generar_perfil.py — emite el perfil publicable a partir de los registros.

El perfil **no se redacta**. Lo emite este programa.

## Por qué

El validador protege un JSON; **el daño se produce en la prosa**. La selección,
la yuxtaposición y el orden hacen el trabajo que a los adjetivos se les tiene
prohibido: dos citas ciertas puestas una junto a otra afirman algo que ninguna
de las dos dice, y ninguna regla sobre el vocabulario lo impide.

Lo señaló la revisión adversarial encargada por el proyecto: mientras la
síntesis se escriba a mano, toda la contención se aplica al insumo de un proceso
cuyo producto nadie inspecciona.

Así que el orden es fijo, cada frase lleva visible el `id` del registro del que
sale, y una frase sin `id` no existe.

## Reglas que impone, no que recomienda

1. **`atribuido` no se imprime.** Se registra y se queda fuera. Repetir una
   imputación es publicarla, y nombrar al tercero no traslada la
   responsabilidad (Art. 57 CRBV; TSJ/SC 1013-2001).
2. **Orden cronológico.** No por tema, no por gravedad, no por interés.
3. **`Autodeclarado` va en sección aparte** de lo que consta en registro
   oficial. Lo que alguien dice de sí mismo no es un registro.
4. **La advertencia de cobertura la estampa el programa.** Si sólo hay un
   sujeto de los declarados en `REGISTRO.md`, lo dice en la primera línea. No
   se puede olvidar porque no lo escribe un humano.
5. **Concentración de fuentes publicada.** Cuántas afirmaciones salen de cada
   medio. Es lo único que permite al lector descontar el sesgo del archivo.

Uso:
    python3 herramientas/generar_perfil.py --caso Planes/smith-vfw
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

ORDEN_SECCIONES = [
    ("hizo", "Documentado",
     "Lo que consta en registro oficial",
     "Actos recogidos por *Gaceta Oficial* o registro equivalente."),
    ("dijo", "Documentado",
     "Lo que dijo, según fuentes independientes",
     "Palabras suyas recogidas por terceros: prensa, transcripciones, actas."),
    ("dijo", "Autodeclarado",
     "Lo que dice de sí mismo y de su propuesta",
     "Procede de material que él mismo publica. **No es registro oficial**: es "
     "su propia versión, y como tal se presenta."),
]


def etiqueta(af: dict) -> str:
    rel = af.get("fuente", {}).get("relacion_con_el_sujeto", "")
    if af["tipo"] == "atribuido":
        return "Atribuido"
    return "Autodeclarado" if rel and rel != "independiente" else "Documentado"


def clave_fecha(af: dict) -> str:
    return (af.get("fecha_hecho") or "9999") + af["id"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--caso", required=True, type=Path)
    ap.add_argument("--salida", type=Path)
    args = ap.parse_args()

    caso = RAIZ / args.caso if not args.caso.is_absolute() else args.caso
    registros: list[dict] = []
    for f in sorted(caso.rglob("afirmaciones*.json")):
        datos = json.loads(f.read_text(encoding="utf-8"))
        registros += datos if isinstance(datos, list) else datos.get("afirmaciones", [])

    if not registros:
        print(f"ERROR: no hay afirmaciones en {caso}", file=sys.stderr)
        return 2

    vigentes = [r for r in registros if r.get("estado", "vigente") == "vigente"]
    publicables = [r for r in vigentes if r["tipo"] != "atribuido"]
    omitidos = len(vigentes) - len(publicables)

    sujeto = publicables[0]["sujeto"] if publicables else "—"

    # Advertencia de cobertura, estampada por el programa.
    reg = RAIZ / "Planes/REGISTRO.md"
    declarados = hechos = 0
    if reg.exists():
        for ln in reg.read_text(encoding="utf-8").splitlines():
            if ln.startswith("|") and "|" in ln[1:] and "Sujeto" not in ln and "---" not in ln:
                if "pendiente de declarar" in ln:
                    declarados += 1
                elif ln.count("|") >= 5:
                    declarados += 1
                    if "no iniciado" not in ln:
                        hechos += 1

    out: list[str] = []
    A = out.append

    A(f"# Registro documentado — {sujeto}")
    A("")
    A("> **ARCHIVO GENERADO.** No se edita a mano. Se emite con:")
    A("> ```")
    A(f"> python3 herramientas/generar_perfil.py --caso {args.caso}")
    A("> ```")
    A("> Cada frase lleva el `id` del registro del que sale. Una frase sin `id`")
    A("> no existe, porque este documento no lo escribe una persona.")
    A("")
    if hechos <= 1 and declarados > 1:
        A(f"> ## ⚠ Cobertura: {hechos} de {declarados} sujetos declarados")
        A(">")
        A("> **Esto no es una comparación; es la demostración del método sobre un")
        A("> caso.** Analizar a una persona con rigor y no analizar a las demás")
        A("> produce un resultado injusto aunque cada afirmación sea cierta.")
        A(">")
        A("> Ver [`../REGISTRO.md`](../REGISTRO.md) para qué falta.")
        A("")
    n_doc = sum(1 for r in publicables if etiqueta(r) == "Documentado")
    if publicables and n_doc == 0:
        A("> ## ⚠ Nada de esto está corroborado por una fuente independiente")
        A(">")
        A(f"> Las {len(publicables)} afirmaciones son **`Autodeclarado`**: salen de")
        A("> material que publica el propio sujeto. Ninguna procede de registro")
        A("> oficial ni de un tercero independiente.")
        A(">")
        A("> **Eso no las hace falsas.** Las hace *su versión*. Lo que aquí consta")
        A("> es qué dice de sí mismo y de su propuesta — no que sea exacto.")
        A(">")
        A("> Los cargos, programas y titulaciones que menciona **no se han")
        A("> contrastado** contra *Gaceta Oficial* ni registros universitarios.")
        A("")
    A("---")
    A("")
    A("## Cómo leer esto")
    A("")
    A("| Etiqueta | Significa |")
    A("|---|---|")
    A("| **Documentado** | Consta en una fuente independiente del sujeto |")
    A("| **Autodeclarado** | Procede de material del propio sujeto. Es su versión, no un registro |")
    A("")
    A("**No hay valoraciones.** Este documento no dice si alguien es competente,")
    A("honesto o acertado: registra qué dijo y qué consta, con su cita y su")
    A("fuente. Lo demás no es comprobable y no se publica.")
    A("")
    if omitidos:
        A(f"**{omitidos} registro(s) de tipo `atribuido` quedan fuera.** Son")
        A("imputaciones de terceros. Repetir una imputación es publicarla, y")
        A("nombrar al medio no traslada la responsabilidad. Se conservan en los")
        A("datos y no se imprimen.")
        A("")

    total_por_seccion = []
    for tipo, et, titulo, nota in ORDEN_SECCIONES:
        items = [r for r in publicables if r["tipo"] == tipo and etiqueta(r) == et]
        total_por_seccion.append((titulo, len(items)))
        if not items:
            continue
        A("---")
        A("")
        A(f"## {titulo}")
        A("")
        A(nota)
        A("")
        for r in sorted(items, key=clave_fecha):
            f = r["fuente"]
            fecha = r.get("fecha_hecho") or "sin fecha"
            A(f"### `{r['id']}` · {fecha}")
            A("")
            A(r["texto"])
            A("")
            A(f"> {r['cita_textual']}")
            A("")
            A(f"**Fuente:** [{f.get('medio','—')}]({f['url']}) · "
              f"recuperado {f['recuperado']} · `{f.get('sha256','')[:12]}`")
            if f.get("archivo_web"):
                A(f" · [copia archivada]({f['archivo_web']})")
            A("")
            dil = r.get("diligencia") or {}
            if dil.get("no_confirmado"):
                A(f"**No se pudo confirmar:** {dil['no_confirmado']}")
                A("")
            av = r.get("aviso_previo") or {}
            if av.get("respuesta"):
                A(f"**Respuesta del sujeto:** {av['respuesta']}")
                A("")

    # Concentración de fuentes.
    medios = Counter(r["fuente"].get("medio", "—") for r in publicables)
    A("---")
    A("")
    A("## De dónde sale esto")
    A("")
    A(f"**{len(publicables)} afirmaciones publicadas** de {len(registros)} registradas.")
    A("")
    A("| Sección | Afirmaciones |")
    A("|---|---|")
    for t, n in total_por_seccion:
        A(f"| {t} | {n} |")
    A("")
    A("| Medio | Afirmaciones | % |")
    A("|---|---|---|")
    for m, n in medios.most_common():
        A(f"| {m} | {n} | {100*n/len(publicables):.0f} % |")
    A("")
    top = medios.most_common(1)[0][1] / len(publicables) if publicables else 0
    if top > 0.5:
        A(f"> ⚠ **Más de la mitad de las afirmaciones procede de una sola fuente")
        A(f"> ({100*top:.0f} %).** El perfil hereda lo que ese archivo recoge y lo")
        A("> que omite. No es un defecto corregible escribiendo mejor: es una")
        A("> propiedad del material disponible, y el lector debe poder descontarla.")
        A("")
    A("---")
    A("")
    A("## Corregir esto")
    A("")
    A("Si una cita es inexacta, está fuera de contexto o la fuente no dice lo")
    A("que aquí se afirma, **es un error y se corrige**. Se abre un *issue* en")
    A("el repositorio o se escribe por el canal indicado en el `README`.")
    A("")
    A("Toda corrección aceptada se registra en")
    A("[`../../CORRECCIONES.md`](../../CORRECCIONES.md) con su valor anterior,")
    A("igual que cualquier otra cifra del proyecto. No se borra nada.")

    destino = args.salida or (caso / "PERFIL.md")
    destino.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Escrito {destino.relative_to(RAIZ)}")
    print(f"  {len(publicables)} publicadas, {omitidos} atribuido(s) omitido(s)")
    for t, n in total_por_seccion:
        print(f"  {t}: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
