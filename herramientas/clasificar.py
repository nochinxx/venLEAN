#!/usr/bin/env python3
"""
clasificar.py — clasifica las diferencias entre dos copias, artículo por artículo.

`cotejar.py` dice *si* dos copias difieren. Esta herramienta dice *de qué tipo*
es la diferencia, que es lo que decide si un artículo se puede codificar.

Categorías, de menos a más grave:

  IDENTICO     sin diferencia tras normalizar
  TIPOGRAFIA   solo difieren signos tipográficos (º/°, comillas, guiones)
  MAYUSCULAS   solo difiere el uso de mayúsculas/minúsculas
  TILDES       solo difieren tildes (período/periodo)
  PUNTUACION   solo difiere puntuación
  SUSTANTIVA   difieren las palabras — NO se puede codificar

Solo IDENTICO habilita codificar un artículo sin más trabajo. Las demás
categorías exigen una decisión humana registrada, y SUSTANTIVA exige un facsímil.

Uso:
    python3 clasificar.py --base a.md --contra b.md [--json salida.json]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cotejar import extraer_articulos, normalizar  # noqa: E402

TIPOGRAFICOS = str.maketrans({
    "º": "o", "°": "o", "ª": "a",
    "“": '"', "”": '"', "‘": "'", "’": "'", "«": '"', "»": '"',
    "–": "-", "—": "-", "−": "-",
})

PUNTUACION = ".,;:()[]¡!¿?\"'-/"


def sin_tildes(t: str) -> str:
    desc = unicodedata.normalize("NFD", t)
    return "".join(c for c in desc if unicodedata.category(c) != "Mn")


def sin_puntuacion(t: str) -> str:
    # Hay que recolapsar espacios después de quitar puntuación. Si no, "- "
    # pierde el guion y deja el espacio sobrante, las cadenas no coinciden, y
    # el artículo cae a SUSTANTIVA saltándose la categoría PUNTUACION — que por
    # eso no se asignaba nunca a nadie.
    limpio = "".join(c for c in t if c not in PUNTUACION)
    return re.sub(r"\s+", " ", limpio).strip()


def clasificar(a: str, b: str) -> str:
    if a == b:
        return "IDENTICO"
    ta, tb = a.translate(TIPOGRAFICOS), b.translate(TIPOGRAFICOS)
    if ta == tb:
        return "TIPOGRAFIA"
    if ta.lower() == tb.lower():
        return "MAYUSCULAS"
    if sin_tildes(ta).lower() == sin_tildes(tb).lower():
        return "TILDES"
    if sin_puntuacion(sin_tildes(ta).lower()) == sin_puntuacion(sin_tildes(tb).lower()):
        return "PUNTUACION"
    return "SUSTANTIVA"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True, type=Path)
    ap.add_argument("--contra", required=True, type=Path)
    ap.add_argument("--json", type=Path)
    ap.add_argument("--max", type=int, default=350)
    args = ap.parse_args()

    numeros = set(range(1, args.max + 1))
    base = extraer_articulos(args.base, numeros)
    otro = extraer_articulos(args.contra, numeros)

    filas = []
    for n in sorted(numeros):
        ab, ao = base[n], otro[n]
        if not ab:
            filas.append({"num": n, "cat": "SIN_BASE", "apar": 0}); continue
        if not ao:
            filas.append({"num": n, "cat": "AUSENTE", "apar": len(ab)}); continue
        # Se compara aparición por aparición, en orden.
        cats = []
        for i, tb in enumerate(ab):
            to = ao[i] if i < len(ao) else ao[-1]
            cats.append(clasificar(tb, to))
        peor = max(cats, key=lambda c: ORDEN.index(c))
        filas.append({"num": n, "cat": peor, "apar": len(ab), "todas": cats})

    resumen: dict[str, list[int]] = {}
    for f in filas:
        resumen.setdefault(f["cat"], []).append(f["num"])

    print("=" * 70)
    print(f"CLASIFICACIÓN  {args.base.name}  vs  {args.contra.name}")
    print("=" * 70)
    for cat in ORDEN + ["AUSENTE", "SIN_BASE"]:
        nums = resumen.get(cat, [])
        if not nums:
            continue
        print(f"\n{cat:<12} {len(nums):>4} artículos")
        if cat != "IDENTICO":
            print(f"  {_rangos(nums)}")

    seguros = sorted(resumen.get("IDENTICO", []))
    print("\n" + "=" * 70)
    print(f"CODIFICABLES SIN DECISIÓN HUMANA: {len(seguros)} de {args.max}")
    print("=" * 70)

    if args.json:
        args.json.write_text(json.dumps(
            {"seguros": seguros, "filas": filas}, ensure_ascii=False, indent=1))
        print(f"\nJSON -> {args.json}")
    return 0


ORDEN = ["IDENTICO", "TIPOGRAFIA", "MAYUSCULAS", "TILDES", "PUNTUACION", "SUSTANTIVA"]


def _rangos(nums: list[int]) -> str:
    """Compacta [1,2,3,7] en '1-3, 7'."""
    if not nums:
        return ""
    nums = sorted(nums)
    partes, ini, prev = [], nums[0], nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n; continue
        partes.append(f"{ini}-{prev}" if prev > ini else f"{ini}")
        ini = prev = n
    partes.append(f"{ini}-{prev}" if prev > ini else f"{ini}")
    return ", ".join(partes)


if __name__ == "__main__":
    sys.exit(main())
