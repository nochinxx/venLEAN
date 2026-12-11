#!/usr/bin/env python3
"""
linaje.py — rastrea qué cláusulas sobreviven de una constitución a otra.

La pregunta del corpus histórico no es "¿está verificado?" — ninguno de estos
textos está vigente, no hay nada que verificar. La pregunta es **linaje**:

    ¿Qué heredó cada constitución y qué inventó?
    ¿Qué frases llevan dos siglos sin cambiar?
    ¿Qué se dijo una sola vez y no se repitió nunca?

Método: se trocea cada texto en unidades comparables (artículos cuando se
pueden detectar, si no párrafos), se normaliza con el mismo criterio que
`cotejar.py`, y se buscan coincidencias entre textos de años distintos.

Dos modos de coincidencia:

  EXACTA      la unidad normalizada es idéntica en ambos textos
  APROXIMADA  similitud >= umbral (por defecto 0.85) — captura la cláusula
              heredada con retoques, que es el caso interesante

⚠ **Advertencia de procedencia.** Las fuentes del corpus histórico son
transcripciones (Wikisource y similares), no facsímiles. Ya se comprobó en este
proyecto que Wikisource contiene errores reales. Los resultados de esta
herramienta son **Ensayo**, no **Lean** ni **Lectura**: sirven para orientar la
mirada, no para afirmar que una frase está o no en un texto histórico.

Uso:
    python3 linaje.py --corpus fuentes/historico --salida Historico/linaje.json
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

MIN_LONGITUD = 60       # ignorar fragmentos muy cortos: generan ruido
UMBRAL = 0.85


def limpiar_wikitexto(t: str) -> str:
    """Quita marcado de MediaWiki dejando el texto."""
    t = re.sub(r"<ref[^>]*>.*?</ref>", " ", t, flags=re.DOTALL)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\{\{[^{}]*\}\}", " ", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"^[=]{2,}.*$", " ", t, flags=re.MULTILINE)
    t = t.replace("'''", "").replace("''", "")
    return t


def normalizar(t: str) -> str:
    t = unicodedata.normalize("NFC", t)
    for a, b in {"“": '"', "”": '"', "‘": "'", "’": "'",
                 "–": "-", "—": "-", "º": "o", "°": "o"}.items():
        t = t.replace(a, b)
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def sin_tildes_min(t: str) -> str:
    d = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in d if unicodedata.category(c) != "Mn")


def trocear(texto: str) -> list[str]:
    """Trocea por artículo si se detectan; si no, por párrafo."""
    limpio = limpiar_wikitexto(texto)
    partes = re.split(r"(?=[Aa]rt[íi]culo\s+\d+)", limpio)
    if len(partes) < 5:                       # no parece articulado
        partes = re.split(r"\n\s*\n", limpio)
    unidades = []
    for p in partes:
        n = normalizar(p)
        if len(n) >= MIN_LONGITUD:
            unidades.append(n)
    return unidades


def shingles(t: str, n: int = 5) -> set[tuple]:
    """n-gramas de palabra, normalizados. Base de la similitud de Jaccard."""
    pal = sin_tildes_min(t).split()
    if len(pal) < n:
        return {tuple(pal)} if pal else set()
    return {tuple(pal[i:i + n]) for i in range(len(pal) - n + 1)}


def cargar(corpus: Path) -> dict[int, list[str]]:
    textos: dict[int, list[str]] = {}
    for f in sorted(corpus.glob("*.wiki")) + sorted(corpus.glob("*.txt")):
        m = re.match(r"(\d{4})", f.name)
        if not m:
            continue
        anio = int(m.group(1))
        unidades = trocear(f.read_text(encoding="utf-8", errors="replace"))
        if unidades:
            textos.setdefault(anio, []).extend(unidades)
    return textos


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus", required=True, type=Path)
    ap.add_argument("--salida", type=Path)
    ap.add_argument("--umbral", type=float, default=0.6)
    args = ap.parse_args()

    textos = cargar(args.corpus)
    if not textos:
        print(f"ERROR: no se cargó ningún texto de {args.corpus}", file=sys.stderr)
        return 2

    anios = sorted(textos)
    print("=" * 72)
    print("LINAJE CONSTITUCIONAL")
    print("=" * 72)
    print(f"\n{len(anios)} textos: {', '.join(map(str, anios))}\n")
    print(f"{'Año':<6}{'unidades':>10}")
    for a in anios:
        print(f"{a:<6}{len(textos[a]):>10}")

    # Índice de coincidencia exacta por clave normalizada agresiva.
    indice: dict[str, set[int]] = {}
    for a in anios:
        for u in textos[a]:
            indice.setdefault(sin_tildes_min(u), set()).add(a)

    supervivientes = sorted(
        ((sorted(v), k) for k, v in indice.items() if len(v) > 1),
        key=lambda kv: (-len(kv[0]), kv[0][0]),
    )

    print(f"\n{'='*72}\nCLÁUSULAS IDÉNTICAS EN 2 O MÁS TEXTOS: {len(supervivientes)}\n{'='*72}")
    for aa, clave in supervivientes[:25]:
        tramo = aa[-1] - aa[0]
        print(f"\n  {aa[0]}–{aa[-1]} ({len(aa)} textos, {tramo} años)")
        print(f"    {clave[:150]}")

    # Pares consecutivos: continuidad aproximada.
    #
    # Comparar cada unidad nueva contra TODAS las viejas con SequenceMatcher es
    # O(n²) sobre cadenas largas y no termina en tiempo razonable con 26 textos.
    # Se usa similitud de Jaccard sobre 5-gramas de palabras, con índice
    # invertido: solo se comparan unidades que comparten al menos un n-grama.
    print(f"\n{'='*72}\nCONTINUIDAD ENTRE TEXTOS CONSECUTIVOS\n{'='*72}")
    print(f"\n{'Par':<14}{'heredadas':>11}{'% del nuevo':>13}")
    pares = []
    for x, y in zip(anios, anios[1:]):
        viejas = [shingles(u) for u in textos[x]]
        indice_sh: dict[tuple, list[int]] = {}
        for i, sh in enumerate(viejas):
            for g in sh:
                indice_sh.setdefault(g, []).append(i)
        heredadas = 0
        for u in textos[y]:
            sh = shingles(u)
            if not sh:
                continue
            candidatos: dict[int, int] = {}
            for g in sh:
                for i in indice_sh.get(g, ()):
                    candidatos[i] = candidatos.get(i, 0) + 1
            mejor = 0.0
            for i, comunes in candidatos.items():
                union = len(sh) + len(viejas[i]) - comunes
                if union:
                    mejor = max(mejor, comunes / union)
            if mejor >= args.umbral:
                heredadas += 1
        pct = 100.0 * heredadas / max(1, len(textos[y]))
        pares.append({"de": x, "a": y, "heredadas": heredadas,
                      "total_nuevo": len(textos[y]), "pct": round(pct, 1)})
        print(f"{x}→{y:<9}{heredadas:>11}{pct:>12.1f}%")

    if args.salida:
        args.salida.parent.mkdir(parents=True, exist_ok=True)
        args.salida.write_text(json.dumps({
            "anios": anios,
            "unidades_por_anio": {a: len(textos[a]) for a in anios},
            "supervivientes": [{"anios": aa, "texto": k[:400]}
                               for aa, k in supervivientes],
            "continuidad": pares,
        }, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\nJSON -> {args.salida}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
