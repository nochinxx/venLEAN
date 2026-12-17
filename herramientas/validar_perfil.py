#!/usr/bin/env python3
"""
validar_perfil.py — impide publicar una afirmación sin fuente.

La regla del método (`Planes/METODO.md`) es que ninguna afirmación sobre una
persona se publica sin cita textual, URL y fecha. Una regla escrita en un README
se incumple el día que alguien tiene prisa. Esta herramienta la vuelve
**mecánica**: corre en CI y falla el build.

Es el mismo patrón que `comprobar_fuente_lean.py` aplica al código Lean, y por
el mismo motivo: en un proyecto cuya única defensa es la contención, la
contención tiene que ser comprobable.

## Qué rechaza

1. Afirmación sin `cita_textual`, sin `fuente.url` o sin `fuente.recuperado`.
2. `tipo: atribuido` sin `fuente.medio` — si un tercero lo afirma, hay que poder
   decir **quién**.
3. Etiqueta incoherente con el tipo (`atribuido` etiquetado `Documentado`).
4. **Lenguaje valorativo** en el campo `texto`. El perfil registra hechos
   citables; calificar es otra actividad y va en `Analisis/` con etiqueta
   `Ensayo`.
5. Cita textual que no aparece en el documento cacheado, cuando hay copia local.
6. `id` duplicado.

## Qué NO puede comprobar

Que la fuente sea fiable, que la cita no esté sacada de contexto, o que el
conjunto de afirmaciones sea representativo. **El sesgo por omisión no es
detectable por un validador** y sigue siendo el riesgo principal del método.

Uso:
    python3 herramientas/validar_perfil.py Planes/
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# Palabras que no pueden aparecer en el campo `texto` de una afirmación.
# No son "palabras feas": son palabras que afirman algo que una cita no puede
# sostener — motivo, carácter o veredicto.
VALORATIVAS = {
    "corrupto", "corrupta", "mentiroso", "mentirosa", "miente", "mintio",
    "deshonesto", "deshonesta", "fraudulento", "fraudulenta", "culpable",
    "criminal", "ladron", "ladrona", "traidor", "traidora", "incompetente",
    "fracasado", "fracasada", "oportunista", "hipocrita", "cinico", "cinica",
    "demagogo", "demagoga", "populista", "titere", "vendido", "vendida",
    "complice", "encubrio", "saqueo", "robo",
    # inferencia de motivo
    "pretendia", "buscaba beneficiarse", "con la intencion de",
}

TIPO_A_ETIQUETA = {
    "dijo": "Documentado",
    "hizo": "Documentado",
    "atribuido": "Atribuido",
}

OBLIGATORIOS = ["id", "tipo", "sujeto", "texto", "cita_textual", "fuente"]


def sin_tildes(t: str) -> str:
    d = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in d if unicodedata.category(c) != "Mn")


def validar(af: dict, origen: str, vistos: set[str]) -> list[str]:
    fallos = []
    ident = af.get("id", "<sin id>")
    pre = f"{origen}:{ident}"

    for campo in OBLIGATORIOS:
        if not af.get(campo):
            fallos.append(f"{pre}: falta el campo obligatorio «{campo}»")
    if fallos:
        return fallos

    if ident in vistos:
        fallos.append(f"{pre}: id duplicado")
    vistos.add(ident)

    f = af["fuente"]
    if not f.get("url", "").startswith(("http://", "https://")):
        fallos.append(f"{pre}: fuente.url ausente o no es una URL")
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", f.get("recuperado", "")):
        fallos.append(f"{pre}: fuente.recuperado ausente o mal formada")

    tipo = af["tipo"]
    if tipo not in TIPO_A_ETIQUETA:
        fallos.append(f"{pre}: tipo «{tipo}» desconocido")
    else:
        esperada = TIPO_A_ETIQUETA[tipo]
        if af.get("etiqueta") and af["etiqueta"] != esperada:
            fallos.append(
                f"{pre}: tipo «{tipo}» exige etiqueta «{esperada}», "
                f"no «{af['etiqueta']}»")

    # La regla antidifamación: si lo afirma un tercero, hay que nombrarlo.
    if tipo == "atribuido" and not f.get("medio"):
        fallos.append(
            f"{pre}: tipo «atribuido» sin fuente.medio — hay que poder decir "
            f"QUIÉN lo afirma; si no, se estaría afirmando como hecho propio")

    if len(af["cita_textual"]) < 15:
        fallos.append(f"{pre}: cita_textual demasiado corta para ser verificable")

    texto_norm = sin_tildes(af["texto"])
    for palabra in VALORATIVAS:
        if re.search(rf"\b{re.escape(sin_tildes(palabra))}\b", texto_norm):
            fallos.append(
                f"{pre}: lenguaje valorativo en «texto»: «{palabra}». "
                f"El perfil registra hechos citables; valorar va en Analisis/ "
                f"con etiqueta Ensayo")

    # Si hay copia local, la cita debe estar en ella.
    loc = f.get("cache_local")
    if loc:
        p = RAIZ / loc
        if not p.exists():
            fallos.append(f"{pre}: cache_local «{loc}» no existe")
        else:
            cuerpo = p.read_text(encoding="utf-8", errors="replace")
            aguja = re.sub(r"\s+", " ", af["cita_textual"]).strip()
            pajar = re.sub(r"\s+", " ", cuerpo)
            if aguja not in pajar:
                fallos.append(
                    f"{pre}: la cita_textual NO aparece en {loc} — "
                    f"o la cita es inexacta o la fuente no es la que dice ser")

    return fallos


def main(argv: list[str]) -> int:
    objetivos = [RAIZ / a for a in argv[1:]] or [RAIZ / "Planes"]
    archivos: list[Path] = []
    for o in objetivos:
        if o.is_file() and o.suffix == ".json":
            archivos.append(o)
        elif o.is_dir():
            archivos += sorted(o.rglob("afirmaciones*.json"))

    if not archivos:
        print("ok: no hay archivos de afirmaciones todavía (nada que validar)")
        return 0

    fallos: list[str] = []
    vistos: set[str] = set()
    total = 0
    por_tipo: dict[str, int] = {}

    for a in archivos:
        try:
            datos = json.loads(a.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            fallos.append(f"{a.name}: JSON inválido — {e}")
            continue
        lista = datos if isinstance(datos, list) else datos.get("afirmaciones", [])
        for af in lista:
            total += 1
            por_tipo[af.get("tipo", "?")] = por_tipo.get(af.get("tipo", "?"), 0) + 1
            fallos += validar(af, a.name, vistos)

    if fallos:
        print("FALLO — hay afirmaciones que no se pueden publicar:\n")
        for x in fallos:
            print("  " + x)
        print(f"\n{len(fallos)} problema(s) sobre {total} afirmación(es).")
        print("\nLa regla del método es que ninguna afirmación sobre una persona")
        print("se publica sin cita textual, URL y fecha. Sin eso, esto deja de")
        print("ser un registro verificable.")
        return 1

    reparto = ", ".join(f"{k}={v}" for k, v in sorted(por_tipo.items()))
    print(f"ok: {total} afirmaciones en {len(archivos)} archivo(s) — {reparto}; "
          f"todas con cita, URL y fecha")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
