#!/usr/bin/env python3
"""
comprobar_fuente_lean.py — guardia de integridad sobre el código Lean.

Idea tomada de `degrootruben/lean-dutch-law` (`tools/check_lean_source.py`), que
es la mejor pieza de ese repositorio: convierte la afirmación *"aquí no hay
trampas"* en una **propiedad mecánica** en vez de una promesa escrita en el
README.

Este proyecto dice de sí mismo que nunca admite una demostración sin probar y
que nunca delega la comprobación al compilador. Hasta ahora eso dependía de que
alguien se acordara. Ahora lo comprueba CI, **sin necesitar Lean**, en un
segundo.

## Qué se prohíbe, y por qué

| Prohibido | Por qué |
|---|---|
| `sorry`, `admit` | Una demostración admitida sin probar. La etiqueta **Lean** sería falsa. |
| `native_decide` | Delega la comprobación al compilador y mete `Lean.ofReduceBool` en la base axiomática. El núcleo deja de ser el árbitro. |
| `axiom` | Un axioma propio es una afirmación aceptada sin demostrar. |
| `unsafe`, `partial`, `opaque` | Rompen la garantía de terminación o la transparencia. |
| `implemented_by`, `extern` | Sustituyen la definición por código externo no verificado. |
| `@[simp]` sobre `sorry` | (cubierto por la prohibición de `sorry`) |

Se ignoran comentarios y literales de cadena: este mismo archivo, y la prosa de
los módulos que explica *por qué* se evita `native_decide`, no deben disparar la
alarma.

Uso:
    python3 herramientas/comprobar_fuente_lean.py            # todo el proyecto
    python3 herramientas/comprobar_fuente_lean.py VenLEAN/   # una parte

Devuelve 0 si está limpio, 1 si encuentra algo.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

PROHIBIDO = {
    "sorry": "demostración admitida sin probar",
    "admit": "demostración admitida sin probar",
    "native_decide": "delega la comprobación al compilador (Lean.ofReduceBool)",
    "axiom": "axioma propio, aceptado sin demostrar",
    "unsafe": "rompe las garantías del núcleo",
    "partial": "sin garantía de terminación",
    "opaque": "definición no transparente",
    "implemented_by": "sustituye la definición por código externo",
    "extern": "sustituye la definición por código externo",
}

# `theorem`/`lemma`/`example` cuya demostración debe ser comprobada por el núcleo.
RE_TEOREMA = re.compile(r"^\s*(?:private\s+|protected\s+)?(theorem|lemma)\s+(\S+)", re.MULTILINE)


def despojar(texto: str) -> str:
    """Quita comentarios de bloque, de línea y literales de cadena."""
    # Comentarios de bloque /- ... -/ (incluidos los de documentación /-- y /-!).
    salida, i, prof = [], 0, 0
    while i < len(texto):
        if texto.startswith("/-", i):
            prof += 1
            i += 2
        elif texto.startswith("-/", i):
            prof = max(0, prof - 1)
            i += 2
        else:
            if prof == 0:
                salida.append(texto[i])
            i += 1
    t = "".join(salida)
    # Comentarios de línea.
    t = re.sub(r"--[^\n]*", " ", t)
    # Literales de cadena (los textos constitucionales viven aquí).
    t = re.sub(r'"(?:[^"\\]|\\.)*"', '""', t, flags=re.DOTALL)
    return t


def revisar(ruta: Path) -> list[str]:
    bruto = ruta.read_text(encoding="utf-8", errors="replace")
    limpio = despojar(bruto)
    fallos = []

    for palabra, motivo in PROHIBIDO.items():
        for m in re.finditer(rf"\b{re.escape(palabra)}\b", limpio):
            linea = limpio[:m.start()].count("\n") + 1
            fallos.append(f"{ruta.relative_to(RAIZ)}:{linea}: PROHIBIDO «{palabra}» — {motivo}")

    return fallos


def main(argv: list[str]) -> int:
    objetivos = [RAIZ / a for a in argv[1:]] or [RAIZ]
    archivos: list[Path] = []
    for o in objetivos:
        if o.is_file() and o.suffix == ".lean":
            archivos.append(o)
        elif o.is_dir():
            archivos += [f for f in o.rglob("*.lean") if ".lake" not in f.parts]

    archivos = sorted(set(archivos))
    if not archivos:
        print("ERROR: no se encontró ningún archivo .lean", file=sys.stderr)
        return 2

    fallos, teoremas = [], 0
    for f in archivos:
        fallos += revisar(f)
        teoremas += len(RE_TEOREMA.findall(despojar(
            f.read_text(encoding="utf-8", errors="replace"))))

    if fallos:
        print("FALLO — el código Lean contiene construcciones prohibidas:\n")
        for x in fallos:
            print("  " + x)
        print(f"\n{len(fallos)} problema(s) en {len(archivos)} archivo(s).")
        print("\nEste proyecto afirma que el núcleo es el único árbitro. Si una de")
        print("estas construcciones entra, esa afirmación deja de ser cierta y las")
        print("etiquetas **Lean** del repositorio pasan a estar mal puestas.")
        return 1

    print(f"ok: {len(archivos)} archivos Lean, {teoremas} teoremas; "
          f"sin sorry/admit/native_decide/axiom/unsafe/partial/opaque")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
