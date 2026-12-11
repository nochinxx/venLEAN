#!/usr/bin/env python3
"""
descargar_cidep.py — baja las 26 constituciones históricas desde CIDEP.

Fuente: Centro para la Integración y el Derecho Público — https://cidep.online
Patrón: https://cidep.online/files/constituciones/<AÑO>.pdf

## Procedencia declarada por la fuente

CIDEP indica que sus textos provienen de la *Recopilación de Leyes y Decretos
de Venezuela* (1821-1922) y de la *Gaceta Oficial*, transcritos
electrónicamente, pasados por OCR y revisados a mano. **La propia fuente los
declara no oficiales**, con "cambios menores de forma en pro de la uniformidad".

Eso los hace citables como **transcripción**, nunca como facsímil. Es el mismo
criterio que se aplicó al texto vigente: ver `fuentes/go-5908-2009/COTEJO.md`.

## Qué se versiona y qué no

Se versiona el **texto extraído** y un manifiesto con URL, tamaño y **SHA-256**
de cada PDF. Los PDF no se versionan: son ~26 MB y son reproducibles desde el
manifiesto. Quien quiera comprobar la extracción baja el PDF y compara el hash.

## Trampa conocida de extracción

Los PDF de CIDEP van a **dos columnas con guionado duro al final de línea**
(`Vene-\\nzuela`) y repiten cabecera y pie en cada página. Sin deshacer el
guionado, cualquier comparación de texto da discrepancias falsas — exactamente
el error que ya se cometió una vez en este proyecto con `cotejar.py`.

Uso:
    python3 descargar_cidep.py --destino fuentes/historico
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

URL = "https://cidep.online/files/constituciones/{anio}.pdf"

ANIOS = [1811, 1819, 1821, 1830, 1857, 1858, 1864, 1874, 1881, 1891, 1893,
         1901, 1904, 1909, 1914, 1922, 1925, 1928, 1929, 1931, 1936, 1945,
         1947, 1953, 1961, 1999]

# Contexto histórico mínimo, para que el manifiesto se lea solo.
CONTEXTO = {
    1811: "Primera constitución de Hispanoamérica",
    1819: "Congreso de Angostura (Bolívar)",
    1821: "Constitución de Cúcuta (Gran Colombia)",
    1830: "Separación de la Gran Colombia",
    1857: "José Tadeo Monagas",
    1858: "Convención de Valencia",
    1864: "Funda el federalismo",
    1874: "Guzmán Blanco",
    1881: "Guzmán Blanco, Consejo Federal",
    1891: "Andueza Palacio",
    1893: "Crespo, Revolución Legalista",
    1901: "Cipriano Castro",
    1904: "Castro",
    1909: "Inicio del gomecismo",
    1914: "Estatuto Constitucional Provisorio y Constitución de junio",
    1922: "Gómez",
    1925: "Gómez, centralización",
    1928: "Prohibición de propaganda comunista",
    1929: "Reforma gomecista",
    1931: "Última reforma de Gómez",
    1936: "López Contreras",
    1945: "Reforma de Medina Angarita",
    1947: "Primera con sufragio universal",
    1953: "Pérez Jiménez",
    1961: "Puntofijismo; vigente 38 años, la más longeva",
    1999: "CRBV, vigente",
}

UA = "venLEAN/0.1 (investigacion academica; https://github.com/nochinxx/venLEAN)"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for bloque in iter(lambda: f.read(1 << 16), b""):
            h.update(bloque)
    return h.hexdigest()


def desguionar(t: str) -> str:
    """Deshace el guionado duro de fin de línea: 'Vene-\\nzuela' -> 'Venezuela'."""
    return re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", t)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--destino", required=True, type=Path)
    ap.add_argument("--pausa", type=float, default=1.5)
    ap.add_argument("--solo", type=int, nargs="*", help="años concretos")
    args = ap.parse_args()

    pdfs = args.destino / "pdf"
    pdfs.mkdir(parents=True, exist_ok=True)

    anios = args.solo or ANIOS
    manifiesto = []

    for i, anio in enumerate(anios):
        url = URL.format(anio=anio)
        destino = pdfs / f"{anio}.pdf"
        r = subprocess.run(
            ["curl", "-fsSL", "-A", UA, "--connect-timeout", "20",
             "--max-time", "180", "-o", str(destino), url],
            capture_output=True, text=True,
        )
        if r.returncode != 0 or not destino.exists() or destino.stat().st_size == 0:
            print(f"{anio}  FALLO  {r.stderr.strip()[:80]}")
            manifiesto.append({"anio": anio, "estado": "FALLO", "url": url})
            continue

        n = destino.stat().st_size
        h = sha256(destino)
        print(f"{anio}  OK  {n:>9,} bytes  sha256:{h[:16]}…  {CONTEXTO.get(anio,'')}")
        manifiesto.append({
            "anio": anio, "estado": "OK", "url": url,
            "bytes": n, "sha256": h, "contexto": CONTEXTO.get(anio, ""),
        })
        if i < len(anios) - 1:
            time.sleep(args.pausa)

    mf = args.destino / "manifiesto.json"
    mf.write_text(json.dumps({
        "fuente": "CIDEP — Centro para la Integración y el Derecho Público",
        "url_base": "https://cidep.online/constituciones",
        "procedencia": ("Recopilación de Leyes y Decretos de Venezuela (1821-1922) "
                        "y Gaceta Oficial; transcripción electrónica con OCR y "
                        "revisión manual. La fuente los declara NO OFICIALES, con "
                        "cambios menores de forma."),
        "advertencia": ("Transcripción, no facsímil. No tiene el estatus del texto "
                        "vigente cotejado. Ver fuentes/go-5908-2009/COTEJO.md."),
        "documentos": manifiesto,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    ok = sum(1 for m in manifiesto if m["estado"] == "OK")
    print(f"\n{ok} de {len(anios)} descargadas")
    print(f"Manifiesto -> {mf}")
    return 0 if ok == len(anios) else 1


if __name__ == "__main__":
    sys.exit(main())
