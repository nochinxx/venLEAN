#!/usr/bin/env python3
"""
extraer_historico.py — extrae texto de los PDF históricos de CIDEP.

Dos problemas conocidos de esos PDF, que hay que resolver **antes** de comparar
nada, o producen discrepancias falsas:

  1. **Guionado duro de fin de línea.** Van a dos columnas estrechas, así que
     parten palabras: `Vene-\\nzuela`. Sin deshacerlo, "Venezuela" no coincide
     consigo misma entre dos textos.
  2. **Cabecera y pie repetidos en cada página.** Entran en el cuerpo y se
     cuelan dentro de los artículos.

Este proyecto ya se equivocó una vez por no limpiar antes de comparar
(`cotejar.py` daba 113 discrepancias falsas). La lección se aplica aquí.

Uso:
    python3 extraer_historico.py --corpus fuentes/historico
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

PDF2MD = Path.home() / "agent/bin/pdf-to-md.py"


def desguionar(t: str) -> str:
    """'Vene-\\nzuela' -> 'Venezuela'. Conserva guiones legítimos de palabra."""
    return re.sub(r"(\w)-[ \t]*\n[ \t]*(\w)", r"\1\2", t)


def quitar_repetidos(t: str, umbral: float = 0.25) -> tuple[str, list[str]]:
    """
    Elimina líneas que se repiten en una fracción alta del documento:
    son cabecera y pie, no texto.
    """
    lineas = t.split("\n")
    cands = [l.strip() for l in lineas if 3 < len(l.strip()) < 90]
    if not cands:
        return t, []
    cuenta = Counter(cands)
    # Una línea de cuerpo real casi nunca se repite decenas de veces.
    n_paginas = max(1, t.count("\f") or len(lineas) // 45)
    corte = max(3, int(n_paginas * umbral))
    basura = {l for l, c in cuenta.items() if c >= corte}
    if not basura:
        return t, []
    salida = [l for l in lineas if l.strip() not in basura]
    return "\n".join(salida), sorted(basura)


def limpiar_numeros_pagina(t: str) -> str:
    return re.sub(r"^\s*\d{1,4}\s*$", "", t, flags=re.MULTILINE)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus", required=True, type=Path)
    args = ap.parse_args()

    pdfs = sorted((args.corpus / "pdf").glob("*.pdf"))
    if not pdfs:
        print(f"ERROR: no hay PDF en {args.corpus/'pdf'}", file=sys.stderr)
        return 2

    destino = args.corpus / "texto"
    destino.mkdir(parents=True, exist_ok=True)
    crudo = args.corpus / ".crudo"
    crudo.mkdir(parents=True, exist_ok=True)

    informe = []
    for pdf in pdfs:
        anio = pdf.stem
        md_crudo = crudo / f"{anio}.md"
        r = subprocess.run(
            ["conda", "run", "-n", "agent", "python", str(PDF2MD),
             str(pdf), str(md_crudo), "--no-images"],
            capture_output=True, text=True,
        )
        if not md_crudo.exists():
            # Reintento sin --no-images por si la opción no existe.
            r = subprocess.run(
                ["conda", "run", "-n", "agent", "python", str(PDF2MD),
                 str(pdf), str(md_crudo)],
                capture_output=True, text=True,
            )
        if not md_crudo.exists():
            print(f"{anio}  FALLO extracción: {r.stderr.strip()[:120]}")
            informe.append({"anio": anio, "estado": "FALLO"})
            continue

        t = md_crudo.read_text(encoding="utf-8", errors="replace")
        n0 = len(t)
        t = desguionar(t)
        t, basura = quitar_repetidos(t)
        t = limpiar_numeros_pagina(t)
        t = re.sub(r"\n{3,}", "\n\n", t)

        salida = destino / f"{anio}.txt"
        salida.write_text(t, encoding="utf-8")

        arts = len(re.findall(r"[Aa]rt[íi]culo\s+\d+", t))
        print(f"{anio}  {len(t):>8,} car. ({n0:>8,} crudo)  {arts:>4} arts  "
              f"{len(basura)} líneas repetidas eliminadas")
        informe.append({"anio": anio, "caracteres": len(t), "crudo": n0,
                        "articulos": arts, "lineas_eliminadas": basura[:10],
                        "estado": "OK"})

    (args.corpus / "extraccion.json").write_text(
        json.dumps(informe, ensure_ascii=False, indent=1), encoding="utf-8")
    ok = sum(1 for i in informe if i["estado"] == "OK")
    print(f"\n{ok} de {len(pdfs)} extraídas -> {destino}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
