#!/usr/bin/env python3
"""
analisis_forma.py — segunda pasada: forma, fórmulas y la enmienda.

Complementa `analisis_estructura.py`. Mide cosas que la primera pasada dejó
fuera y que resultaron ser las más informativas:

  1. Mezcla de dos poblaciones: artículos en prosa vs. artículos-lista.
  2. Grafo nominal: el texto remite a instituciones por nombre, no por número.
  3. Fórmulas: n-gramas repetidos y cobertura del texto por fórmula.
  4. Dobletes de género ("Presidente o Presidenta") y su coste en caracteres.
  5. Orden: autocorrelación de la longitud frente a nulo de permutación.
  6. La enmienda de 2009, diff literal.

Uso:
    conda run -n agent python herramientas/analisis_forma.py
"""

from __future__ import annotations

import difflib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).parent))
from analisis_estructura import (BASE, TOTAL, cuerpo_1999,  # noqa: E402
                                 extraer_con_estructura, palabras)

RAIZ = Path(__file__).resolve().parent.parent
ENMENDADOS = [160, 162, 174, 192, 230]

# Un "artículo-lista" lleva enumeración ordinal interna: "1. ... 2. ... 3. ..."
PAT_ITEM = re.compile(r"(?:^|\s)(\d{1,2})\.\s")

INSTITUCIONES = {
    "Asamblea Nacional": r"Asamblea Nacional(?!\s+Constituyente)",
    "Presidente/a de la República": r"Presidenta?\s+o\s+Presidenta\s+de la Rep[úu]blica|Presidenta?\s+de la Rep[úu]blica",
    "Tribunal Supremo de Justicia": r"Tribunal Supremo de Justicia",
    "Consejo Nacional Electoral": r"Consejo Nacional Electoral",
    "Ministerio Público": r"Ministerio P[úu]blico",
    "Defensoría del Pueblo": r"Defensor[íi]a del Pueblo|Defensora?\s+o\s+Defensora del Pueblo|Defensora? del Pueblo",
    "Contraloría General": r"Contralor[íi]a General|Contralora?\s+o\s+Contralora General|Contralora? General",
    "Banco Central de Venezuela": r"Banco Central de Venezuela",
    "Fuerza Armada Nacional": r"Fuerza Armada Nacional",
    "Consejo Moral Republicano": r"Consejo Moral Republicano",
    "Poder Ciudadano": r"Poder Ciudadano",
    "Procuraduría General": r"Procuradur[íi]a General|Procuradora?\s+o\s+Procuradora General|Procuradora? General",
    "Consejo Federal de Gobierno": r"Consejo Federal de Gobierno",
    "Consejo de Estado": r"Consejo de Estado",
    "Vicepresidente/a Ejecutivo/a": r"Vicepresidenta?\s+Ejecutiva?|Vicepresidenta?\s+o\s+Vicepresidenta Ejecutiva",
    "Gobernador/a de Estado": r"Gobernadora?\s+o\s+Gobernadora|Gobernadora?\b",
    "Alcalde/sa": r"Alcaldesa?\s+o\s+Alcaldesa|Alcaldes?a?\b",
    "Consejo Legislativo": r"Consejo Legislativo",
    "Concejo Municipal": r"Concejo Municipal",
}


def es_lista(t: str) -> bool:
    """Lleva al menos los ítems 1., 2. y 3. en secuencia."""
    items = [int(m.group(1)) for m in PAT_ITEM.finditer(t)]
    return {1, 2, 3}.issubset(set(items))


def ngramas(toks, n):
    return Counter(tuple(toks[i:i + n]) for i in range(len(toks) - n + 1))


# Dobletes de género: X masculino seguido de "o" y su femenino.
# Se exige que el femenino se derive morfológicamente del masculino, para no
# capturar disyunciones ordinarias ("el juez o el fiscal").
def es_femenino_de(m: str, f: str) -> bool:
    m_, f_ = m.lower(), f.lower()
    if m_ == f_:
        return False
    return (
        f_ == m_ + "a"                                   # Presidente -> Presidenta
        or (m_.endswith("o") and f_ == m_[:-1] + "a")     # ciudadano -> ciudadana
        or (m_.endswith("or") and f_ == m_ + "a")         # Defensor -> Defensora
        or (m_.endswith("e") and f_ == m_[:-1] + "a")     # Presidente -> Presidenta
        or (m_.endswith("os") and f_ == m_[:-2] + "as")   # los -> las
        or (m_ == "el" and f_ == "la")
        or (m_.endswith("e") and f_ == m_ + "sa")         # alcalde -> alcaldesa
        or (m_.endswith("es") and f_ == m_[:-2] + "esas")
    )


PAT_DOBLETE = re.compile(r"\b([A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,})\s+o\s+([A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,})\b")


def dobletes(texto: str):
    """[(masc, fem, span)] de cada doblete de género."""
    out = []
    for m in PAT_DOBLETE.finditer(texto):
        a, b = m.group(1), m.group(2)
        if es_femenino_de(a, b):
            out.append((a, b, m.span()))
    return out


def main() -> int:
    filas = extraer_con_estructura(BASE)
    arts, transitorias = cuerpo_1999(filas)
    cuerpo = " ".join(arts[n]["texto"] for n in range(1, TOTAL + 1))
    L = np.array([len(arts[n]["texto"]) for n in range(1, TOTAL + 1)], float)

    R: dict = {}

    # ---------------- 1. Dos poblaciones ----------------
    listas = [n for n in range(1, TOTAL + 1) if es_lista(arts[n]["texto"])]
    prosa = [n for n in range(1, TOTAL + 1) if n not in set(listas)]
    Ll = np.array([len(arts[n]["texto"]) for n in listas], float)
    Lp = np.array([len(arts[n]["texto"]) for n in prosa], float)
    R["poblaciones"] = {
        "listas_n": len(listas), "prosa_n": len(prosa),
        "listas_chars": int(Ll.sum()), "prosa_chars": int(Lp.sum()),
        "listas_frac_texto": float(Ll.sum() / L.sum()),
        "listas_mediana": float(np.median(Ll)), "prosa_mediana": float(np.median(Lp)),
        "listas_max": int(Ll.max()), "prosa_max": int(Lp.max()),
        "mw_p": float(stats.mannwhitneyu(Ll, Lp).pvalue),
        "shapiro_log_prosa_p": float(stats.shapiro(np.log(Lp)).pvalue),
        "shapiro_log_listas_p": float(stats.shapiro(np.log(Ll)).pvalue),
        "asimetria_prosa": float(stats.skew(Lp)),
        "asimetria_listas": float(stats.skew(Ll)),
        "top10_largos_son_lista": sum(
            1 for n in sorted(range(1, TOTAL + 1), key=lambda k: -L[k - 1])[:10]
            if n in set(listas)),
        "listas": listas,
    }
    # Items totales enumerados.
    tot_items = sum(len(PAT_ITEM.findall(arts[n]["texto"])) for n in listas)
    R["poblaciones"]["items_enumerados"] = tot_items

    # ---------------- 2. Grafo nominal ----------------
    nom = {}
    for nombre, pat in INSTITUCIONES.items():
        p = re.compile(pat)
        ocur = len(p.findall(cuerpo))
        cubre = sorted(n for n in range(1, TOTAL + 1) if p.search(arts[n]["texto"]))
        nom[nombre] = {"ocurrencias": ocur, "articulos": len(cubre)}
    R["nominal"] = nom
    R["nominal_total_ocurrencias"] = sum(v["ocurrencias"] for v in nom.values())
    # Artículos que mencionan al menos una institución nombrada.
    patodas = re.compile("|".join(INSTITUCIONES.values()))
    R["nominal_articulos_con_alguna"] = sum(
        1 for n in range(1, TOTAL + 1) if patodas.search(arts[n]["texto"]))
    # Aristas del grafo bipartito artículo -> institución.
    R["nominal_aristas"] = sum(v["articulos"] for v in nom.values())

    # ---------------- 3. Fórmulas ----------------
    toks = palabras(cuerpo)
    R["formulas"] = {}
    for n in (3, 4, 5, 6, 8):
        g = ngramas(toks, n)
        rep = {k: v for k, v in g.items() if v >= 2}
        cubiertos = set()
        for k, v in rep.items():
            pass
        # Cobertura: posiciones de token dentro de algún n-grama repetido.
        pos = set()
        for i in range(len(toks) - n + 1):
            if g[tuple(toks[i:i + n])] >= 2:
                pos.update(range(i, i + n))
        R["formulas"][f"n={n}"] = {
            "ngramas_distintos": len(g),
            "repetidos": len(rep),
            "cobertura_tokens": len(pos) / len(toks),
            "top5": [(" ".join(k), v) for k, v in
                     sorted(rep.items(), key=lambda kv: -kv[1])[:5]],
        }

    # ---------------- 4. Dobletes de género ----------------
    db = dobletes(cuerpo)
    chars_fem = sum(len(f) for _, f, _ in db)
    chars_doblete = sum(len(m) + 3 + len(f) for m, f, _ in db)  # "M o F"
    cnt = Counter(f"{m} o {f}" for m, f, _ in db)
    arts_con = sorted(n for n in range(1, TOTAL + 1) if dobletes(arts[n]["texto"]))
    R["dobletes"] = {
        "total": len(db),
        "distintos": len(cnt),
        "articulos_con_doblete": len(arts_con),
        "chars_femenino": chars_fem,
        "chars_femenino_mas_o": chars_fem + 3 * len(db),
        "frac_documento": (chars_fem + 3 * len(db)) / len(cuerpo),
        "chars_total_dobletes": chars_doblete,
        "top15": cnt.most_common(15),
    }
    # ¿Cuánto de la redundancia de frase explica el doblete?
    sin_fem = re.sub(PAT_DOBLETE, lambda m: m.group(1) if es_femenino_de(
        m.group(1), m.group(2)) else m.group(0), cuerpo)
    import lzma

    def comp(b):
        return len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME))
    c0 = comp(cuerpo.encode()); c1 = comp(sin_fem.encode())
    R["dobletes"]["lzma_con"] = c0
    R["dobletes"]["lzma_sin"] = c1
    R["dobletes"]["chars_ahorrados"] = len(cuerpo) - len(sin_fem)
    R["dobletes"]["lzma_ahorrados"] = c0 - c1
    R["dobletes"]["coste_comprimido_por_char"] = (c0 - c1) / max(1, len(cuerpo) - len(sin_fem))

    # ---------------- 5. Orden ----------------
    x = np.log(L)
    x = x - x.mean()
    ac1 = float((x[:-1] * x[1:]).sum() / (x * x).sum())
    rng = np.random.default_rng(7)
    nulo = []
    for _ in range(20000):
        y = rng.permutation(x)
        nulo.append((y[:-1] * y[1:]).sum() / (y * y).sum())
    nulo = np.array(nulo)
    R["orden"] = {
        "autocorr_lag1_log": ac1,
        "nulo_media": float(nulo.mean()), "nulo_sd": float(nulo.std()),
        "p_una_cola": float((nulo >= ac1).mean()),
        "spearman_num_vs_long": float(stats.spearmanr(
            np.arange(1, TOTAL + 1), L).statistic),
        "spearman_p": float(stats.spearmanr(np.arange(1, TOTAL + 1), L).pvalue),
    }

    # ---------------- 6. La enmienda ----------------
    aparic: dict[int, list[str]] = {}
    for f in filas:
        aparic.setdefault(f["num"], []).append(f["texto"])
    enm = {}
    for n in ENMENDADOS:
        a, c = aparic[n][0], aparic[n][1]
        sm = difflib.SequenceMatcher(None, a.split(), c.split(), autojunk=False)
        borr, ins = [], []
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op in ("delete", "replace"):
                borr.append(" ".join(a.split()[i1:i2]))
            if op in ("insert", "replace"):
                ins.append(" ".join(c.split()[j1:j2]))
        enm[n] = {"borrado": borr, "insertado": ins,
                  "palabras_1999": len(a.split()), "palabras_2009": len(c.split())}
    R["enmienda_diff"] = enm

    sal = RAIZ / "fuentes/go-5908-2009/analisis-forma.json"
    sal.write_text(json.dumps(R, ensure_ascii=False, indent=1, default=str),
                   encoding="utf-8")
    pr = {k: v for k, v in R.items()}
    pr["poblaciones"] = {k: v for k, v in R["poblaciones"].items() if k != "listas"}
    print(json.dumps(pr, ensure_ascii=False, indent=1, default=str))
    print(f"\nJSON -> {sal}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
