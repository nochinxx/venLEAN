#!/usr/bin/env python3
"""
cotejar.py — contrasta el texto de artículos entre copias independientes.

Propósito: detectar errores de extracción/transcripción. El riesgo central del
proyecto es que un byte equivocado en el texto base produzca una demostración
correcta de algo falso. Esta herramienta existe para que ese contraste sea
**mecánico** y no dependa de que alguien lea y vuelva a escribir el texto.

Uso:
    python3 cotejar.py --base <archivo.md> --contra a.md b.md [...] \\
                       --articulos 160 162 174 192 230

Normalizaciones aplicadas antes de comparar (y registradas en el informe):
    - Unicode a forma NFC
    - marcadores de énfasis de Markdown (**, __, _, *) eliminados
    - espacios en blanco colapsados a un solo espacio
    - comillas tipográficas -> comillas rectas
    - guiones tipográficos (– —) -> guion simple
    - se ignoran los números de página sueltos

NO se normaliza: letras, tildes, ñ, puntuación sustantiva, orden de palabras.
Cualquier diferencia en esos planos es un hallazgo real.
"""

from __future__ import annotations

import argparse
import difflib
import re
import sys
import unicodedata
from pathlib import Path

# Encabezado de artículo.
#
# EXIGE negrita (`**`). Sin esa exigencia, las referencias cruzadas en prosa
# corrida ("...del artículo 1º del Estatuto...") se tomaban por encabezados y se
# tragaban decenas de miles de caracteres hasta el siguiente encabezado real.
# Eso inflaba las discrepancias de forma masiva: la primera pasada dio 113
# artículos "con diferencias sustantivas", casi todas falsas.
#
# NO se ancla a principio de línea: la extracción a dos columnas del TSJ pega
# los encabezados del anexo en medio de la línea. La negrita basta para
# distinguirlos, porque las referencias en prosa nunca van en negrita.
PATRON_ARTICULO = re.compile(
    r"\*\*[_*\s]*Art[ÍIíi]culo\s+(\d+)[.\s_*]*\*\*[ \t]*\.?",
    re.IGNORECASE,
)

COMILLAS = {
    "“": '"', "”": '"', "„": '"', "‟": '"',
    "‘": "'", "’": "'", "‚": "'", "‛": "'",
    "«": '"', "»": '"',
}
GUIONES = {"–": "-", "—": "-", "‒": "-", "―": "-", "−": "-"}


def normalizar(texto: str) -> str:
    """Normalización conservadora. Ver docstring del módulo."""
    t = unicodedata.normalize("NFC", texto)
    # EL ORDEN DE ESTOS TRES PASOS IMPORTA. Se aprendió por las malas.
    #
    # 1) Líneas que son solo un número de página. Van PRIMERO porque el PDF del
    #    TSJ va a dos páginas por hoja y mete DOS folios entre las mitades de
    #    una palabra partida: "memo- \n\n283 \n\n282 \n\nria".
    t = re.sub(r"^[ \t]*\d{1,4}[ \t]*$", "", t, flags=re.MULTILINE)
    # 2) Guionado duro de fin de línea: "requie-\nre" -> "requiere".
    #    El lado derecho exige una LETRA, no `\w`. Con `\w` el patrón se comía
    #    el folio y producía "memo283 ria" — una palabra que no existe en el
    #    documento y que fabricaba esta misma función.
    #    Y debe ir antes de colapsar espacios: si no, el salto de línea se
    #    vuelve un espacio y queda "requie- re".
    t = re.sub(r"(\w)-[ \t]*\n\s*([a-záéíóúüñA-ZÁÉÍÓÚÜÑ])", r"\1\2", t)
    for malo, bueno in {**COMILLAS, **GUIONES}.items():
        t = t.replace(malo, bueno)
    # Marcadores de énfasis de Markdown.
    t = re.sub(r"(\*\*|__|\*|_)", "", t)
    # Imágenes/enlaces de Markdown que mete el extractor.
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", t)
    # Viñetas de lista que `pymupdf4llm` emite de forma distinta según el PDF.
    # No son texto del documento. Causaban 29 de los 47 "sin resolver".
    t = re.sub(r"^[ \t]*[-*+][ \t]+", " ", t, flags=re.MULTILINE)
    # Marcadores de encabezado de Markdown (#, ##, ...) que el extractor
    # intercala según el tamaño de letra del PDF. No son texto del documento.
    t = re.sub(r"(?:^|\s)#{1,6}(?=\s|$)", " ", t, flags=re.MULTILINE)
    # Espacios.
    t = re.sub(r"\s+", " ", t)
    return t.strip()


# Un artículo termina donde empieza el siguiente encabezado de artículo — pero
# entre medias puede haber un TÍTULO, Capítulo, Sección o DISPOSICIÓN, que NO
# son parte del artículo anterior. Sin recortarlos, 57 de los 350 artículos
# arrastraban un encabezado ajeno, y 33 de los 38 veredictos "sólo difieren
# mayúsculas" eran artefactos de comparar `Capítulo II` contra `capítulo II`.
CORTE_ESTRUCTURA = re.compile(
    r"(?:T[ÍI]TULO\s+[IVXLC]+|Cap[íi]tulo\s+[IVXLC]+|Secci[óo]n\s+\w+"
    r"|DISPOSICI[ÓO]N(?:ES)?\s+(?:DEROGATORIA|TRANSITORIAS|FINAL))",
    re.IGNORECASE)


def recortar_estructura(cuerpo: str) -> str:
    """Corta el cuerpo del artículo donde empieza un encabezado estructural."""
    m = CORTE_ESTRUCTURA.search(cuerpo)
    return cuerpo[:m.start()].strip() if m else cuerpo


def extraer_articulos(ruta: Path, numeros: set[int]) -> dict[int, list[str]]:
    """
    Devuelve {numero: [texto_de_cada_aparicion, ...]}.

    Una aparición va desde su encabezado hasta el siguiente encabezado de
    artículo. Varias apariciones del mismo número NO son un error: la Gaceta
    5.908 imprime el cuerpo de 1999 y anexa la enmienda, así que los artículos
    enmendados salen dos veces a propósito.
    """
    texto = ruta.read_text(encoding="utf-8", errors="replace")
    coincidencias = list(PATRON_ARTICULO.finditer(texto))
    resultado: dict[int, list[str]] = {n: [] for n in numeros}

    for i, m in enumerate(coincidencias):
        num = int(m.group(1))
        if num not in numeros:
            continue
        fin = coincidencias[i + 1].start() if i + 1 < len(coincidencias) else len(texto)
        cuerpo = normalizar(texto[m.end():fin])
        # Algunos documentos separan el punto del encabezado: "**_Artículo 1_** ."
        cuerpo = cuerpo.lstrip(". ").strip()
        cuerpo = recortar_estructura(cuerpo)
        if cuerpo:
            resultado[num].append(cuerpo)

    return resultado


def comparar(base: str, otro: str) -> tuple[bool, str]:
    """(iguales, informe_de_diferencias)."""
    if base == otro:
        return True, ""
    sm = difflib.SequenceMatcher(None, base, otro, autojunk=False)
    piezas = []
    for etiqueta, i1, i2, j1, j2 in sm.get_opcodes():
        if etiqueta == "equal":
            continue
        ctx_ini = max(0, i1 - 40)
        piezas.append(
            f"    [{etiqueta}] pos {i1}\n"
            f"      contexto: ...{base[ctx_ini:i1]}<<<\n"
            f"      base     : {base[i1:i2]!r}\n"
            f"      contra   : {otro[j1:j2]!r}"
        )
    razon = round(sm.ratio() * 100, 2)
    return False, f"    similitud: {razon}%\n" + "\n".join(piezas[:12])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True, type=Path)
    ap.add_argument("--contra", required=True, nargs="+", type=Path)
    ap.add_argument("--articulos", required=True, nargs="+", type=int)
    args = ap.parse_args()

    numeros = set(args.articulos)

    if not args.base.exists():
        print(f"ERROR: no existe el texto base: {args.base}", file=sys.stderr)
        return 2

    base_arts = extraer_articulos(args.base, numeros)

    print("=" * 78)
    print(f"COTEJO  —  base: {args.base.name}")
    print("=" * 78)
    print("\nApariciones encontradas en el texto base:")
    for n in sorted(numeros):
        print(f"  Art. {n}: {len(base_arts[n])} aparición(es)")

    total_iguales = total_distintos = total_ausentes = 0

    for ruta in args.contra:
        print("\n" + "-" * 78)
        print(f"CONTRA: {ruta.name}")
        print("-" * 78)

        if not ruta.exists():
            print(f"  AUSENTE: el archivo no existe — {ruta}")
            total_ausentes += len(numeros)
            continue

        otro_arts = extraer_articulos(ruta, numeros)

        for n in sorted(numeros):
            apar_base = base_arts[n]
            apar_otro = otro_arts[n]
            print(f"\n  Art. {n}  (base: {len(apar_base)}, contra: {len(apar_otro)})")

            if not apar_base:
                print("    SIN BASE: el artículo no se encontró en el texto base.")
                total_ausentes += 1
                continue
            if not apar_otro:
                print("    AUSENTE: no se encontró en esta copia.")
                total_ausentes += 1
                continue

            # Cada aparición de la base se contrasta con su mejor par en la otra
            # copia: así un documento que solo trae la versión enmendada no
            # cuenta como discrepancia del cuerpo.
            for idx, texto_base in enumerate(apar_base):
                etiqueta = ("cuerpo" if idx == 0 and len(apar_base) > 1
                            else "anexo" if len(apar_base) > 1 else "única")
                mejor = max(
                    apar_otro,
                    key=lambda o: difflib.SequenceMatcher(
                        None, texto_base, o, autojunk=False).ratio(),
                )
                iguales, informe = comparar(texto_base, mejor)
                if iguales:
                    print(f"    [{etiqueta}] IDÉNTICO ({len(texto_base)} car.)")
                    total_iguales += 1
                else:
                    print(f"    [{etiqueta}] DIFIERE")
                    print(informe)
                    total_distintos += 1

    print("\n" + "=" * 78)
    print(f"RESUMEN: {total_iguales} idénticos, {total_distintos} con diferencias, "
          f"{total_ausentes} ausentes")
    print("=" * 78)
    print("\nRecordatorio: 'IDÉNTICO' significa idéntico TRAS normalizar espacios,")
    print("énfasis de Markdown, comillas y guiones. No significa idéntico byte a")
    print("byte en el PDF original. Toda diferencia de letras, tildes o puntuación")
    print("sustantiva aparece arriba como DIFIERE.")

    return 1 if total_distintos else 0


if __name__ == "__main__":
    sys.exit(main())
