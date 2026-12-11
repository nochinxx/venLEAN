#!/usr/bin/env python3
"""
analisis_estructura.py — medidas cuantitativas del texto constitucional.

No formaliza nada. Mide. Todo lo que imprime es reproducible a partir de
`fuentes/go-5908-2009/cebm-texto.md` y de las herramientas de extracción ya
existentes (`cotejar.py`).

Secciones:
  1. Estructura (títulos / capítulos / longitudes de artículo)
  2. Grafo de referencias y frases de remisión
  3. Léxico: TTR, Heaps, Zipf, hapax
  4. Redundancia: compresión y aporte marginal por artículo
  5. La enmienda de 2009 como edición

Uso:
    conda run -n agent python herramientas/analisis_estructura.py
"""

from __future__ import annotations

import json
import lzma
import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).parent))
from cotejar import PATRON_ARTICULO, normalizar  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
BASE = RAIZ / "fuentes/go-5908-2009/cebm-texto.md"
TOTAL = 350
ENMENDADOS = [160, 162, 174, 192, 230]

CORTE_FINAL = re.compile(
    r"DISPOSICI[ÓO]N(?:ES)?\s+(?:DEROGATORIA|TRANSITORIAS|FINAL)", re.IGNORECASE)

# Sin IGNORECASE y con \\b final: con IGNORECASE y sin \\b, "[IVXLC]+" casaba
# dentro de palabras en prosa ("título civil" -> "C"), y eso reasignaba
# artículos a títulos que no son los suyos.
ROMANO = r"(I{1,3}|IV|VI{0,3}|IX|XI{0,2})"
PAT_TITULO = re.compile(r"T[ÍI]TULO\s+" + ROMANO + r"\b")
PAT_CAPITULO = re.compile(r"Cap[íi]tulo\s+" + ROMANO + r"\b")


# --------------------------------------------------------------------------
# 1. Extracción con estructura (título / capítulo de cada artículo)
# --------------------------------------------------------------------------

def extraer_con_estructura(ruta: Path):
    """[{num, texto, titulo, capitulo, aparicion}] en orden de aparición."""
    crudo = ruta.read_text(encoding="utf-8", errors="replace")
    ms = list(PATRON_ARTICULO.finditer(crudo))
    filas = []
    vistos = Counter()
    for i, m in enumerate(ms):
        num = int(m.group(1))
        if not 1 <= num <= TOTAL:
            continue
        fin = ms[i + 1].start() if i + 1 < len(ms) else len(crudo)
        cuerpo = normalizar(crudo[m.end():fin]).lstrip(". ").strip()
        if not cuerpo:
            continue
        # Encabezados estructurales que preceden a este artículo.
        previo = crudo[:m.start()]
        tt = PAT_TITULO.findall(previo)
        cc = PAT_CAPITULO.findall(previo)
        vistos[num] += 1
        filas.append({
            "num": num,
            "texto": cuerpo,
            "titulo": tt[-1].upper() if tt else None,
            "capitulo": cc[-1].upper() if cc else None,
            "aparicion": vistos[num],
        })
    return filas


def cuerpo_1999(filas):
    """Primera aparición de cada artículo; el 350 recortado antes de las
    disposiciones (el patrón de encabezado hace que el último artículo absorba
    todo lo que sigue)."""
    out = {}
    transitorias = ""
    ultimo = max(f["num"] for f in filas)
    for f in filas:
        if f["aparicion"] != 1:
            continue
        t = f["texto"]
        if f["num"] == ultimo:
            c = CORTE_FINAL.search(t)
            if c:
                transitorias = t[c.start():]
                t = t[:c.start()].strip()
        out[f["num"]] = dict(f, texto=t)
    return out, transitorias


# --------------------------------------------------------------------------
# 2. Léxico
# --------------------------------------------------------------------------

PAT_PALABRA = re.compile(r"[a-záéíóúüñ]+", re.IGNORECASE)


def palabras(t: str):
    return [w.lower() for w in PAT_PALABRA.findall(t)]


def heaps(tokens):
    """Ajuste de V = K N^beta por mínimos cuadrados en log-log."""
    V, vistos = [], set()
    for i, w in enumerate(tokens, 1):
        vistos.add(w)
        V.append(len(vistos))
    idx = np.unique(np.geomspace(100, len(tokens), 400).astype(int))
    x = np.log(idx)
    y = np.log(np.array(V)[idx - 1])
    res = stats.linregress(x, y)
    return res.slope, math.exp(res.intercept), res.rvalue ** 2, V


def zipf(frec, rmax=1000):
    """Pendiente del ajuste rango-frecuencia en log-log y MLE de Hill."""
    fs = np.array(sorted(frec.values(), reverse=True), dtype=float)
    n = min(rmax, len(fs))
    r = np.arange(1, n + 1)
    res = stats.linregress(np.log(r), np.log(fs[:n]))
    # MLE de Hill para la cola (frecuencias >= xmin).
    xmin = 5
    cola = fs[fs >= xmin]
    alpha = 1 + len(cola) / np.sum(np.log(cola / (xmin - 0.5)))
    return res.slope, res.rvalue ** 2, alpha, len(cola)


# --------------------------------------------------------------------------
# 3. Compresión
# --------------------------------------------------------------------------

def comp(b: bytes) -> int:
    return len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME))


def main() -> int:
    filas = extraer_con_estructura(BASE)
    arts, transitorias = cuerpo_1999(filas)
    assert sorted(arts) == list(range(1, TOTAL + 1)), "numeración incompleta"

    R: dict = {}

    # ---------------- 1. Longitudes ----------------
    L = np.array([len(arts[n]["texto"]) for n in range(1, TOTAL + 1)], float)
    W = np.array([len(palabras(arts[n]["texto"])) for n in range(1, TOTAL + 1)], float)
    logL = np.log(L)

    R["longitud"] = {
        "chars_total_cuerpo": int(L.sum()),
        "chars_transitorias": len(transitorias),
        "media": float(L.mean()), "mediana": float(np.median(L)),
        "sd": float(L.std(ddof=1)),
        "min": int(L.min()), "max": int(L.max()),
        "p90_p50": float(np.percentile(L, 90) / np.median(L)),
        "p99": float(np.percentile(L, 99)),
        "gini": float(gini(L)),
        "asimetria": float(stats.skew(L)), "curtosis": float(stats.kurtosis(L)),
        "asimetria_log": float(stats.skew(logL)),
        "curtosis_log": float(stats.kurtosis(logL)),
        "palabras_total": int(W.sum()), "palabras_media": float(W.mean()),
    }

    # Normalidad del logaritmo (log-normal) frente a normalidad directa.
    sw_log = stats.shapiro(logL)
    sw_raw = stats.shapiro(L)
    ad_log = stats.anderson(logL, "norm")
    R["longitud"]["shapiro_log_W"] = float(sw_log.statistic)
    R["longitud"]["shapiro_log_p"] = float(sw_log.pvalue)
    R["longitud"]["shapiro_crudo_W"] = float(sw_raw.statistic)
    R["longitud"]["shapiro_crudo_p"] = float(sw_raw.pvalue)
    R["longitud"]["anderson_log_A2"] = float(ad_log.statistic)
    R["longitud"]["anderson_log_crit5"] = float(ad_log.critical_values[2])
    R["longitud"]["mu_log"] = float(logL.mean())
    R["longitud"]["sigma_log"] = float(logL.std(ddof=1))

    # Comparación de ajustes por log-verosimilitud / AIC.
    ajustes = {}
    for nombre, dist in [("lognorm", stats.lognorm), ("expon", stats.expon),
                         ("gamma", stats.gamma), ("weibull_min", stats.weibull_min),
                         ("pareto", stats.pareto), ("norm", stats.norm)]:
        par = dist.fit(L)
        ll = float(np.sum(dist.logpdf(L, *par)))
        k = len(par)
        ajustes[nombre] = {"loglik": ll, "k": k, "aic": 2 * k - 2 * ll,
                           "ks_p": float(stats.kstest(L, dist.name, par).pvalue)}
    R["ajustes"] = ajustes

    extremos = sorted(range(1, TOTAL + 1), key=lambda n: len(arts[n]["texto"]))
    R["extremos"] = {
        "cortos": [(n, len(arts[n]["texto"]), arts[n]["texto"][:90]) for n in extremos[:6]],
        "largos": [(n, len(arts[n]["texto"]), arts[n]["texto"][:90]) for n in extremos[-6:]],
    }

    # Por título.
    por_titulo: dict = {}
    for n in range(1, TOTAL + 1):
        t = arts[n]["titulo"] or "?"
        por_titulo.setdefault(t, []).append(len(arts[n]["texto"]))
    rangos_t = {}
    for n in range(1, TOTAL + 1):
        t = arts[n]["titulo"] or "?"
        rangos_t.setdefault(t, []).append(n)
    R["por_titulo"] = {t: {"n": len(v), "mediana": float(np.median(v)),
                           "media": float(np.mean(v)), "max": int(max(v)),
                           "chars": int(sum(v)),
                           "frac_chars": float(sum(v) / L.sum()),
                           "rango": [min(rangos_t[t]), max(rangos_t[t])]}
                       for t, v in por_titulo.items()}
    # ANOVA de Kruskal-Wallis entre títulos con >= 5 artículos.
    grupos = [v for v in por_titulo.values() if len(v) >= 5]
    kw = stats.kruskal(*grupos)
    R["kruskal_titulos"] = {"H": float(kw.statistic), "p": float(kw.pvalue),
                            "grupos": len(grupos)}

    # ---------------- 2. Referencias y remisiones ----------------
    REF = re.compile(r"art[íi]culos?\s+((?:\d+\s*(?:,|y|e)?\s*)+)", re.IGNORECASE)
    NUM = re.compile(r"\d+")

    aristas = []
    for n in range(1, TOTAL + 1):
        for m in REF.finditer(arts[n]["texto"]):
            for x in NUM.findall(m.group(1)):
                aristas.append((n, int(x)))
    refs_trans = [int(x) for m in REF.finditer(transitorias)
                  for x in NUM.findall(m.group(1))]

    REMISIONES = {
        "la ley": re.compile(r"\bla ley\b", re.IGNORECASE),
        "las leyes": re.compile(r"\blas leyes\b", re.IGNORECASE),
        "ley organica": re.compile(r"\bley\s+org[áa]nica\b", re.IGNORECASE),
        "esta Constitucion": re.compile(r"\besta Constituci[óo]n\b", re.IGNORECASE),
        "la Constitucion": re.compile(r"\bla Constituci[óo]n\b", re.IGNORECASE),
        "conforme a la ley": re.compile(r"conforme a (?:la|las) ley(?:es)?", re.IGNORECASE),
        "de acuerdo con la ley": re.compile(r"de acuerdo con (?:la|las) ley(?:es)?", re.IGNORECASE),
        "que establezca la ley": re.compile(r"que (?:establezca|determine|disponga|se.ale|fije)\s+la ley", re.IGNORECASE),
        "en los terminos": re.compile(r"en los t[ée]rminos", re.IGNORECASE),
        "ley/leyes": re.compile(r"\bley(?:es)?\b", re.IGNORECASE),
        "reglamento": re.compile(r"\breglamentos?\b", re.IGNORECASE),
        "tratados": re.compile(r"\btratados?\b", re.IGNORECASE),
    }
    cuerpo_todo = " ".join(arts[n]["texto"] for n in range(1, TOTAL + 1))
    R["remisiones"] = {}
    for k, pat in REMISIONES.items():
        ocur = len(pat.findall(cuerpo_todo))
        cubre = sum(1 for n in range(1, TOTAL + 1) if pat.search(arts[n]["texto"]))
        R["remisiones"][k] = {"ocurrencias": ocur, "articulos": cubre}

    # Artículos autocontenidos: ni número de artículo, ni "ley", ni "Constitución".
    pat_abierto = re.compile(r"\bley(?:es)?\b|\bConstituci[óo]n\b|art[íi]culos?\s+\d+|\breglamento",
                             re.IGNORECASE)
    autocont = [n for n in range(1, TOTAL + 1) if not pat_abierto.search(arts[n]["texto"])]

    N = TOTAL
    R["grafo"] = {
        "aristas_cuerpo": aristas,
        "refs_transitorias": refs_trans,
        "total_refs": len(aristas) + len(refs_trans),
        "densidad_cuerpo": len(aristas) / (N * (N - 1)),
        "grado_medio": len(aristas) / N,
        "articulos_con_ref": len({a for a, _ in aristas}),
        "autocontenidos": len(autocont),
        "autocontenidos_lista": autocont,
    }
    # Probabilidad de que un grafo aleatorio G(350, m=3) sea tan acíclico/disperso:
    # longitud esperada de componente, etc. Se reporta solo la densidad.

    # Razón remisión/referencia.
    R["grafo"]["razon_ley_sobre_numero"] = (
        R["remisiones"]["ley/leyes"]["ocurrencias"] / max(1, len(aristas)))

    # ---------------- 3. Léxico ----------------
    toks = palabras(cuerpo_todo)
    frec = Counter(toks)
    beta, K, r2h, Vcurva = heaps(toks)
    s, r2z, alpha, ncola = zipf(frec)
    hapax = sum(1 for v in frec.values() if v == 1)

    # Entropía de unigrama de palabra y de carácter.
    pw = np.array(list(frec.values()), float); pw /= pw.sum()
    Hw = float(-(pw * np.log2(pw)).sum())
    cf = Counter(cuerpo_todo.lower())
    pc = np.array(list(cf.values()), float); pc /= pc.sum()
    Hc = float(-(pc * np.log2(pc)).sum())

    R["lexico"] = {
        "tokens": len(toks), "tipos": len(frec),
        "ttr": len(frec) / len(toks),
        "ttr_10k": len(set(toks[:10000])) / 10000,
        "hapax": hapax, "hapax_frac": hapax / len(frec),
        "heaps_beta": beta, "heaps_K": K, "heaps_r2": r2h,
        "zipf_s": -s, "zipf_r2": r2z, "hill_alpha": float(alpha), "hill_n": int(ncola),
        "H_palabra_bits": Hw, "H_caracter_bits": Hc,
        "top20": frec.most_common(20),
    }

    # ---------------- 4. Compresión / redundancia ----------------
    b = cuerpo_todo.encode("utf-8")
    c_todo = comp(b)
    R["compresion"] = {
        "bytes": len(b), "lzma_bytes": c_todo,
        "razon": c_todo / len(b),
        "bits_por_caracter": 8 * c_todo / len(cuerpo_todo),
    }
    # Baseline: mismo texto con las palabras permutadas (destruye sintaxis,
    # conserva el histograma de palabras).
    rng = np.random.default_rng(0)
    perm = toks.copy(); rng.shuffle(perm)
    bperm = " ".join(perm).encode("utf-8")
    R["compresion"]["lzma_permutado"] = comp(bperm)
    R["compresion"]["bytes_permutado"] = len(bperm)
    R["compresion"]["razon_permutado"] = comp(bperm) / len(bperm)

    # Aporte marginal de cada artículo: C(corpus) - C(corpus sin el artículo).
    # Mide cuánta información del artículo NO es predecible desde el resto.
    marg = {}
    for n in range(1, TOTAL + 1):
        resto = " ".join(arts[k]["texto"] for k in range(1, TOTAL + 1) if k != n)
        marg[n] = c_todo - comp(resto.encode("utf-8"))
    ml = np.array([marg[n] for n in range(1, TOTAL + 1)], float)
    dens = ml / L  # bytes comprimidos aportados por carácter
    R["marginal"] = {
        "suma": float(ml.sum()), "c_todo": c_todo,
        "suma_sobre_c_todo": float(ml.sum() / c_todo),
        "densidad_media": float(dens.mean()),
        "menos_densos": sorted(range(1, TOTAL + 1), key=lambda n: dens[n - 1])[:8],
        "mas_densos": sorted(range(1, TOTAL + 1), key=lambda n: -dens[n - 1])[:8],
        "detalle": {str(n): [int(marg[n]), int(L[n - 1]), float(dens[n - 1])]
                    for n in range(1, TOTAL + 1)},
    }

    # ---------------- 5. La enmienda de 2009 ----------------
    aparic: dict[int, list[str]] = {}
    for f in filas:
        aparic.setdefault(f["num"], []).append(f["texto"])

    import difflib
    enm = {}
    total_ed = 0
    for n in ENMENDADOS:
        a, c = aparic[n][0], aparic[n][1]
        sm = difflib.SequenceMatcher(None, a, c, autojunk=False)
        borr = ins = 0
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op in ("delete", "replace"):
                borr += i2 - i1
            if op in ("insert", "replace"):
                ins += j2 - j1
        ed = borr + ins
        total_ed += ed
        enm[n] = {"len_1999": len(a), "len_2009": len(c),
                  "borrados": borr, "insertados": ins, "edicion": ed,
                  "similitud": sm.ratio()}
    doc = len(cuerpo_todo) + len(transitorias)
    R["enmienda"] = {
        "detalle": enm, "edicion_total": total_ed,
        "chars_documento_1999": doc,
        "fraccion": total_ed / doc,
        "articulos_tocados_frac": len(ENMENDADOS) / TOTAL,
    }
    # Longitud de descripción del parche: diff unificado comprimido.
    parche = "\n".join(
        "\n".join(difflib.unified_diff(aparic[n][0].split(), aparic[n][1].split(),
                                       lineterm="", n=0))
        for n in ENMENDADOS)
    R["enmienda"]["parche_bytes"] = len(parche.encode("utf-8"))
    R["enmienda"]["parche_lzma"] = comp(parche.encode("utf-8"))
    R["enmienda"]["bits_parche_sobre_bits_doc"] = (
        comp(parche.encode("utf-8")) / c_todo)

    # ---------------- salida ----------------
    sal = RAIZ / "fuentes/go-5908-2009/analisis-estructura.json"
    sal.write_text(json.dumps(R, ensure_ascii=False, indent=1, default=str),
                   encoding="utf-8")
    print(json.dumps({k: v for k, v in R.items()
                      if k not in ("marginal", "grafo")},
                     ensure_ascii=False, indent=1, default=str))
    print("\n--- grafo ---")
    print(json.dumps({k: v for k, v in R["grafo"].items()
                      if k != "autocontenidos_lista"},
                     ensure_ascii=False, indent=1, default=str))
    print("\n--- marginal ---")
    print(json.dumps({k: v for k, v in R["marginal"].items() if k != "detalle"},
                     ensure_ascii=False, indent=1, default=str))
    print(f"\nJSON -> {sal}")
    return 0


def gini(x):
    x = np.sort(np.asarray(x, float))
    n = len(x)
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum()))


if __name__ == "__main__":
    sys.exit(main())
