#!/usr/bin/env python3
"""
referencias.py — extrae y comprueba las referencias cruzadas del texto.

Un artículo que remite a "el artículo 999" remite a nada. Ese tipo de error
existe en los textos constitucionales y es **mecánicamente comprobable**: basta
extraer cada referencia y preguntar si el artículo destino existe.

Esto es justo lo que una formalización puede aportar y una lectura humana no
hace a escala: nadie revisa a mano 350 artículos buscando referencias rotas.

Uso:
    python3 referencias.py --texto fuentes/.../cebm-texto.md [--max 350]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cotejar import extraer_articulos  # noqa: E402

# El último artículo numerado absorbe todo lo que viene después (disposición
# derogatoria, transitorias, final). Hay que cortarlo ahí: las disposiciones
# transitorias NO son el artículo 350, y atribuirle sus referencias sería un
# error de lectura con apariencia de dato.
CORTE_FINAL = re.compile(r"DISPOSICI[ÓO]N(?:ES)?\s+(?:DEROGATORIA|TRANSITORIAS|FINAL)",
                         re.IGNORECASE)

# "artículo 123", "artículos 1, 2 y 3", "artículo 258 de esta Constitución".
# Se captura el número; las listas se tratan en segunda pasada.
REF = re.compile(r"art[íi]culos?\s+((?:\d+\s*(?:,|y|e)?\s*)+)", re.IGNORECASE)
NUM = re.compile(r"\d+")


def extraer_refs(texto: str) -> list[int]:
    nums: list[int] = []
    for m in REF.finditer(texto):
        nums.extend(int(x) for x in NUM.findall(m.group(1)))
    return nums


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--texto", required=True, type=Path)
    ap.add_argument("--max", type=int, default=350)
    ap.add_argument("--json", type=Path)
    args = ap.parse_args()

    numeros = set(range(1, args.max + 1))
    arts = extraer_articulos(args.texto, numeros)
    existentes = {n for n, ap_ in arts.items() if ap_}

    rotas: list[dict] = []
    total_refs = 0
    por_articulo: dict[int, list[int]] = {}

    ultimo = max(existentes) if existentes else 0
    transitorias_txt = ""

    for n in sorted(existentes):
        # Solo la primera aparición: el cuerpo de 1999.
        cuerpo = arts[n][0]
        if n == ultimo:
            corte = CORTE_FINAL.search(cuerpo)
            if corte:
                transitorias_txt = cuerpo[corte.start():]
                cuerpo = cuerpo[:corte.start()]
        refs = extraer_refs(cuerpo)
        if not refs:
            continue
        por_articulo[n] = refs
        total_refs += len(refs)
        for r in refs:
            if r < 1 or r > args.max:
                rotas.append({"desde": n, "hacia": r, "motivo": "fuera de rango"})
            elif r not in existentes:
                rotas.append({"desde": n, "hacia": r, "motivo": "no extraído"})

    refs_trans = extraer_refs(transitorias_txt)
    total_refs += len(refs_trans)
    for r in refs_trans:
        if r < 1 or r > args.max or r not in existentes:
            rotas.append({"desde": "transitorias", "hacia": r,
                          "motivo": "fuera de rango o no extraído"})

    print("=" * 70)
    print(f"REFERENCIAS CRUZADAS — {args.texto.name}")
    print("=" * 70)
    print(f"\nArtículos extraídos           : {len(existentes)}")
    print(f"Artículos que citan a otros   : {len(por_articulo)}")
    print(f"Referencias totales           : {total_refs}")
    print(f"  en artículos numerados      : {total_refs - len(refs_trans)}")
    print(f"  en disposiciones transitorias: {len(refs_trans)}")
    print(f"Referencias problemáticas     : {len(rotas)}")

    if rotas:
        print("\nDETALLE:")
        for r in rotas:
            print(f"  Art. {r['desde']:>3} → Art. {r['hacia']:<5} ({r['motivo']})")
    else:
        print("\n✔ Todas las referencias apuntan a artículos existentes.")

    # Los más citados: dato descriptivo útil.
    conteo: dict[int, int] = {}
    for refs in list(por_articulo.values()) + [refs_trans]:
        for r in refs:
            conteo[r] = conteo.get(r, 0) + 1
    top = sorted(conteo.items(), key=lambda kv: -kv[1])[:10]
    print("\nARTÍCULOS MÁS CITADOS:")
    for num, c in top:
        print(f"  Art. {num:>3} citado {c} veces")

    if args.json:
        args.json.write_text(json.dumps(
            {"rotas": rotas, "por_articulo": por_articulo,
             "transitorias": refs_trans, "conteo": conteo},
            ensure_ascii=False, indent=1))
        print(f"\nJSON -> {args.json}")

    return 1 if rotas else 0


if __name__ == "__main__":
    sys.exit(main())
