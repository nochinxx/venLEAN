#!/usr/bin/env python3
"""
descargar_wikisource.py — baja el wikitexto crudo de constituciones históricas.

Usa `?action=raw` de MediaWiki, que devuelve los bytes del servidor tal cual.
**Nunca** se pasa el texto por un modelo de lenguaje: parafrasearía, y un texto
parafraseado no sirve para comparar.

Wikisource es una **transcripción humana**, no un facsímil. Ya se demostró en
este proyecto que comete errores reales: omite "o reelegida" en el Art. 230 de
la enmienda de 2009. Por eso el corpus histórico lleva esa advertencia encima y
no se le da el mismo estatus que al texto vigente cotejado.

Uso:
    python3 descargar_wikisource.py --lista paginas.txt --destino fuentes/historico
    python3 descargar_wikisource.py --pagina "Constitución de Venezuela (1811)" --anio 1811
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
import unicodedata
from pathlib import Path
from urllib.parse import quote

BASE = "https://es.wikisource.org/wiki/"


def slug(t: str) -> str:
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^A-Za-z0-9]+", "-", t).strip("-").lower()
    return t


def descargar(pagina: str, destino: Path) -> tuple[bool, int, str]:
    """Devuelve (ok, bytes, mensaje)."""
    url = BASE + quote(pagina.replace(" ", "_")) + "?action=raw"
    try:
        r = subprocess.run(
            ["curl", "-fsSL", "--connect-timeout", "20", "--max-time", "120",
             "-o", str(destino), url],
            capture_output=True, text=True, timeout=150,
        )
    except subprocess.TimeoutExpired:
        return False, 0, "timeout"
    if r.returncode != 0:
        return False, 0, f"curl rc={r.returncode} {r.stderr.strip()[:120]}"
    n = destino.stat().st_size if destino.exists() else 0
    if n == 0:
        return False, 0, "vacío"
    return True, n, "ok"


def contar_articulos(ruta: Path) -> int:
    t = ruta.read_text(encoding="utf-8", errors="replace")
    return len(re.findall(r"[Aa]rt[íi]culo\s+\d+", t))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lista", type=Path,
                    help="archivo TSV: año<TAB>título de página")
    ap.add_argument("--pagina", help="una sola página")
    ap.add_argument("--anio", type=int)
    ap.add_argument("--destino", type=Path, required=True)
    ap.add_argument("--pausa", type=float, default=1.0,
                    help="segundos entre descargas (cortesía con el servidor)")
    args = ap.parse_args()

    args.destino.mkdir(parents=True, exist_ok=True)

    objetivos: list[tuple[int, str]] = []
    if args.lista:
        for linea in args.lista.read_text(encoding="utf-8").splitlines():
            linea = linea.strip()
            if not linea or linea.startswith("#"):
                continue
            partes = linea.split("\t")
            if len(partes) < 2:
                print(f"AVISO: línea ignorada: {linea!r}", file=sys.stderr)
                continue
            objetivos.append((int(partes[0]), partes[1].strip()))
    elif args.pagina and args.anio:
        objetivos.append((args.anio, args.pagina))
    else:
        ap.error("hace falta --lista, o bien --pagina y --anio")

    manifiesto = []
    for i, (anio, pagina) in enumerate(sorted(objetivos)):
        archivo = args.destino / f"{anio}-{slug(pagina)}.wiki"
        ok, n, msg = descargar(pagina, archivo)
        arts = contar_articulos(archivo) if ok else 0
        estado = "OK" if ok and arts > 0 else ("SIN_ARTICULOS" if ok else "FALLO")
        print(f"{anio}  {estado:<14} {n:>8} bytes  {arts:>4} arts  {pagina}")
        manifiesto.append({
            "anio": anio, "pagina": pagina, "archivo": archivo.name,
            "bytes": n, "articulos": arts, "estado": estado, "mensaje": msg,
            "url": BASE + quote(pagina.replace(" ", "_")),
        })
        if i < len(objetivos) - 1:
            time.sleep(args.pausa)

    mf = args.destino / "manifiesto.json"
    mf.write_text(json.dumps(manifiesto, ensure_ascii=False, indent=1),
                  encoding="utf-8")

    ok = sum(1 for m in manifiesto if m["estado"] == "OK")
    print(f"\n{ok} de {len(manifiesto)} descargadas con artículos detectados")
    print(f"Manifiesto -> {mf}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
