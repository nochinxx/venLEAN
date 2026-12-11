#!/usr/bin/env python3
"""
analisis_lexico.py — controles léxicos y censo de la fórmula de reelección.

Las curvas de Zipf y de Heaps no se pueden interpretar sin control: el
exponente de Heaps depende del tamaño de la muestra, así que un β medido sobre
33.000 tokens no es comparable con uno de literatura medido sobre millones.
Aquí se mide esa dependencia explícitamente y se hace la única comparación
limpia disponible **dentro** del texto: artículos-lista frente a artículos en
prosa, con el número de tokens igualado por remuestreo.

Además: censo de todos los artículos que mencionan reelección, para comprobar
si la Enmienda de 2009 es exhaustiva respecto de esa fórmula.

Uso:
    conda run -n agent python herramientas/analisis_lexico.py
"""

from __future__ import annotations

import json
import lzma
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).parent))
from analisis_estructura import (BASE, TOTAL, cuerpo_1999,  # noqa: E402
                                 extraer_con_estructura, heaps, palabras)
from analisis_forma import es_lista  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
ENMENDADOS = {160, 162, 174, 192, 230}
PAT_REELEC = re.compile(r"reele(?:cci|gi|ct)", re.IGNORECASE)


def main() -> int:
    filas = extraer_con_estructura(BASE)
    arts, transitorias = cuerpo_1999(filas)
    cuerpo = " ".join(arts[n]["texto"] for n in range(1, TOTAL + 1))
    toks = palabras(cuerpo)
    R: dict = {}

    # ---- 1. Dependencia del exponente de Heaps con el tamaño ----
    curva = {}
    rng = np.random.default_rng(11)
    for N in (2000, 5000, 10000, 20000, len(toks)):
        beta, K, r2, _ = heaps(toks[:N])
        curva[N] = {"beta": round(beta, 4), "K": round(K, 3), "r2": round(r2, 5),
                    "tipos": len(set(toks[:N]))}
    R["heaps_por_tamano"] = curva

    # ---- 2. Listas vs prosa, con N igualado ----
    listas = [n for n in range(1, TOTAL + 1) if es_lista(arts[n]["texto"])]
    sl = set(listas)
    tl = palabras(" ".join(arts[n]["texto"] for n in listas))
    tp = palabras(" ".join(arts[n]["texto"] for n in range(1, TOTAL + 1) if n not in sl))
    # El remuestreo CON reemplazo desde pozos de tamaño distinto es un
    # artefacto: el pozo pequeño ofrece menos tipos y baja la TTR sola. Se
    # igualan los pozos y se muestrea SIN reemplazo. Y se añade un diseño más
    # conservador: bloques de artículos enteros hasta completar N tokens.
    P = min(len(tl), len(tp))
    Nm = P // 2
    B = 400

    def sinrep(t):
        ttr, hap = [], []
        for _ in range(B):
            pool = [t[i] for i in rng.permutation(len(t))[:P]]
            s = [pool[i] for i in rng.permutation(P)[:Nm]]
            c = Counter(s)
            ttr.append(len(c) / Nm)
            hap.append(sum(1 for v in c.values() if v == 1) / len(c))
        return np.array(ttr), np.array(hap)

    def bloques(nums, N=3000, B2=500):
        tk = {n: palabras(arts[n]["texto"]) for n in nums}
        ttr, hap = [], []
        for _ in range(B2):
            acc = []
            for n in rng.permutation(nums):
                acc += tk[int(n)]
                if len(acc) >= N:
                    break
            if len(acc) < N:
                continue
            acc = acc[:N]
            c = Counter(acc)
            ttr.append(len(c) / N)
            hap.append(sum(1 for v in c.values() if v == 1) / len(c))
        return np.array(ttr), np.array(hap)

    al, hal = sinrep(tl)
    ap, hap_ = sinrep(tp)
    bl, hbl = bloques(listas)
    bp, hbp = bloques([n for n in range(1, TOTAL + 1) if n not in sl])

    def d(x, y):
        return float((x.mean() - y.mean()) / np.sqrt((x.var() + y.var()) / 2))

    R["listas_vs_prosa"] = {
        "tokens_listas": len(tl), "tokens_prosa": len(tp),
        "a_pozo_igualado": {
            "P": P, "N": Nm, "remuestreos": B,
            "ttr_listas": [round(float(al.mean()), 4), round(float(al.std()), 4)],
            "ttr_prosa": [round(float(ap.mean()), 4), round(float(ap.std()), 4)],
            "hapax_listas": round(float(hal.mean()), 4),
            "hapax_prosa": round(float(hap_.mean()), 4),
            "cohen_d": round(d(al, ap), 2),
        },
        "b_bloques_de_articulos": {
            "N": 3000, "remuestreos": len(bl),
            "ttr_listas": [round(float(bl.mean()), 4), round(float(bl.std()), 4)],
            "ttr_prosa": [round(float(bp.mean()), 4), round(float(bp.std()), 4)],
            "hapax_listas": round(float(hbl.mean()), 4),
            "hapax_prosa": round(float(hbp.mean()), 4),
            "cohen_d": round(d(bl, bp), 2),
            "mw_p": float(stats.mannwhitneyu(bl, bp).pvalue),
        },
        "long_palabra_listas": round(float(np.mean([len(w) for w in tl])), 3),
        "long_palabra_prosa": round(float(np.mean([len(w) for w in tp])), 3),
    }

    # ---- 3. Curva de bits por carácter según el tamaño ----
    bits = {}
    for frac in (0.05, 0.1, 0.25, 0.5, 1.0):
        s = cuerpo[: int(len(cuerpo) * frac)]
        c = len(lzma.compress(s.encode(), preset=9 | lzma.PRESET_EXTREME))
        bits[round(frac, 2)] = {"chars": len(s), "bits_por_char": round(8 * c / len(s), 4)}
    R["bits_por_char"] = bits
    # Nulos: permutar palabras destruye la fórmula pero conserva el histograma
    # de palabras; permutar caracteres conserva solo el histograma de letras.
    def bpc(t):
        return 8 * len(lzma.compress(t.encode(), preset=9 | lzma.PRESET_EXTREME)) / len(t)
    pw = list(palabras(cuerpo)); rng.shuffle(pw)
    pc = list(cuerpo); rng.shuffle(pc)
    R["nulos_bits_por_char"] = {
        "texto": round(bpc(cuerpo), 4),
        "palabras_permutadas": round(bpc(" ".join(pw)), 4),
        "caracteres_permutados": round(bpc("".join(pc)), 4),
    }

    # ---- 4. Censo de la fórmula de reelección ----
    cens = []
    for n in range(1, TOTAL + 1):
        t = arts[n]["texto"]
        if PAT_REELEC.search(t):
            frases = [m.group(0) for m in re.finditer(
                r"[^.]*reele(?:cci|gi|ct)[^.]*\.", t, re.IGNORECASE)]
            cens.append({"art": n, "enmendado_2009": n in ENMENDADOS,
                         "frases": [f.strip()[:200] for f in frases]})
    R["reeleccion"] = {
        "articulos": [c["art"] for c in cens],
        "n": len(cens),
        "enmendados": sorted(ENMENDADOS),
        "no_enmendados": [c["art"] for c in cens if not c["enmendado_2009"]],
        "detalle": cens,
    }
    # Fórmula de prohibición ("no podrán ser reelegid*", "no es reelegible").
    prohib = [n for n in range(1, TOTAL + 1)
              if re.search(r"no (?:podr[áa]n? ser reelegid|ser[áa]n? reelegib|es reelegib)",
                           arts[n]["texto"], re.IGNORECASE)]
    R["reeleccion"]["prohibicion_expresa"] = prohib
    # Dispositivo alterno: "un único período de N años" (cargos designados).
    R["reeleccion"]["unico_periodo"] = [
        n for n in range(1, TOTAL + 1)
        if re.search(r"[úu]nico per[íi]odo", arts[n]["texto"], re.IGNORECASE)]

    sal = RAIZ / "fuentes/go-5908-2009/analisis-lexico.json"
    sal.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(R, ensure_ascii=False, indent=1))
    print(f"\nJSON -> {sal}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
