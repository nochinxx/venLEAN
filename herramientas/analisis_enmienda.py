#!/usr/bin/env python3
"""
analisis_enmienda.py — la edición de 2009 medida con el ruido quitado, y el
aporte marginal por artículo corregido por longitud.

Dos correcciones sobre la primera pasada:

  1. El cuerpo de 1999 impreso en la G.O. 5.908 **lleva la nota al pie** que
     ordena el Art. 2 de la Enmienda: "(Ver Enmienda Nº 1 de fecha 15 de
     febrero de 2009)". Esa nota NO es texto de 1999 ni texto enmendado: es
     aparato editorial. Si no se quita, infla la distancia de edición. Además,
     el patrón de encabezado hace que el Art. 192 absorba el encabezado de la
     "Sección segunda". También se quita.

  2. El aporte marginal en bytes comprimidos crece con la longitud del
     artículo. Comparar densidades sin corregir premia a los artículos cortos.
     Aquí se regresa marginal ~ longitud y se mira el residuo.

Uso:
    conda run -n agent python herramientas/analisis_enmienda.py
"""

from __future__ import annotations

import difflib
import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).parent))
from analisis_estructura import (BASE, TOTAL, cuerpo_1999,  # noqa: E402
                                 extraer_con_estructura)

RAIZ = Path(__file__).resolve().parent.parent
ENMENDADOS = [160, 162, 174, 192, 230]

PAT_NOTA = re.compile(r"\s*\(Ver Enmienda N[º°o]?\s*1[^)]*\)", re.IGNORECASE)
PAT_SECCION = re.compile(r"\s*Secci[óo]n\s+\w+:.*$", re.IGNORECASE | re.DOTALL)


def limpiar(t: str) -> str:
    return PAT_SECCION.sub("", PAT_NOTA.sub("", t)).strip()


def main() -> int:
    filas = extraer_con_estructura(BASE)
    arts, transitorias = cuerpo_1999(filas)
    cuerpo = " ".join(arts[n]["texto"] for n in range(1, TOTAL + 1))

    aparic: dict[int, list[str]] = {}
    for f in filas:
        aparic.setdefault(f["num"], []).append(f["texto"])

    R: dict = {"enmienda": {}}
    tot_borr = tot_ins = 0
    for n in ENMENDADOS:
        a, c = limpiar(aparic[n][0]), limpiar(aparic[n][1])
        sm = difflib.SequenceMatcher(None, a, c, autojunk=False)
        borr, ins = 0, 0
        trozos = []
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            trozos.append({"op": op, "base": a[i1:i2], "enmendado": c[j1:j2]})
            if op in ("delete", "replace"):
                borr += i2 - i1
            if op in ("insert", "replace"):
                ins += j2 - j1
        tot_borr += borr
        tot_ins += ins
        R["enmienda"][n] = {
            "chars_1999": len(a), "chars_2009": len(c),
            "borrados": borr, "insertados": ins,
            "palabras_1999": len(a.split()), "palabras_2009": len(c.split()),
            "palabras_borradas": len(a.split()) - len(c.split()),
            "trozos": trozos,
        }

    doc = len(cuerpo) + len(transitorias)
    R["resumen"] = {
        "chars_documento": doc,
        "chars_cuerpo": len(cuerpo),
        "borrados_total": tot_borr, "insertados_total": tot_ins,
        "frac_chars_documento": tot_borr / doc,
        "frac_chars_cuerpo": tot_borr / len(cuerpo),
        "frac_articulos": len(ENMENDADOS) / TOTAL,
        "ppm_chars": 1e6 * tot_borr / doc,
    }

    # ----- aporte marginal corregido por longitud -----
    est = json.loads((RAIZ / "fuentes/go-5908-2009/analisis-estructura.json")
                     .read_text(encoding="utf-8"))
    det = est["marginal"]["detalle"]
    nums = sorted(int(k) for k in det)
    marg = np.array([det[str(n)][0] for n in nums], float)
    L = np.array([det[str(n)][1] for n in nums], float)
    reg = stats.linregress(L, marg)
    resid = marg - (reg.intercept + reg.slope * L)
    orden = np.argsort(resid)
    R["marginal"] = {
        "pendiente_bytes_por_char": float(reg.slope),
        "intercepto_bytes": float(reg.intercept),
        "r2": float(reg.rvalue ** 2),
        "mas_formulaicos": [(nums[i], int(marg[i]), int(L[i]), round(float(resid[i]), 1))
                            for i in orden[:8]],
        "menos_formulaicos": [(nums[i], int(marg[i]), int(L[i]), round(float(resid[i]), 1))
                              for i in orden[-8:][::-1]],
    }
    # Lo mismo restringido a artículos de longitud mediana o mayor.
    med = np.median(L)
    sel = L >= med
    reg2 = stats.linregress(L[sel], marg[sel])
    R["marginal"]["r2_largos"] = float(reg2.rvalue ** 2)
    R["marginal"]["pendiente_largos"] = float(reg2.slope)

    sal = RAIZ / "fuentes/go-5908-2009/analisis-enmienda.json"
    sal.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(R, ensure_ascii=False, indent=1))
    print(f"\nJSON -> {sal}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
