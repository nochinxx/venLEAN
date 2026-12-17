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
# Se comparan como RAICES con sufijo flexivo opcional. La version anterior
# usaba \b a ambos lados, asi que "corruptos", "mentiras" y "complices" pasaban
# limpiamente. Lo demostro la revision adversarial ejecutando el validador.
SUFIJOS = r"(?:s|es|as|os|a|o)?"

VALORATIVAS = {
    "corrupto", "corrupta", "mentiroso", "mentirosa", "miente", "mintio",
    "deshonesto", "deshonesta", "fraudulento", "fraudulenta", "culpable",
    "criminal", "ladron", "ladrona", "traidor", "traidora", "incompetente",
    "fracasado", "fracasada", "oportunista", "hipocrita", "cinico", "cinica",
    "demagogo", "demagoga", "populista", "titere", "vendido", "vendida",
    "complice", "encubrio", "saqueo", "robo", "mentira", "engano", "soborno",
    "desvio", "oculto", "falseo", "simulo", "beneficio indebido", "amiguismo",
    "nepotismo", "clientelar", "enriquecimiento ilicito",
    # inferencia de motivo
    "pretendia", "buscaba beneficiarse", "con la intencion de",
}

def etiqueta_esperada(tipo: str, relacion: str) -> str:
    """
    La etiqueta depende del tipo Y de quién produce la fuente.

    La primera versión era una tabla `tipo -> etiqueta`, y eso hacía que una
    cita de la propia web del sujeto saliera como `Documentado`. Lo detectó el
    primer ejemplo completo que se intentó construir con el esquema.
    """
    if tipo == "atribuido":
        return "Atribuido"
    if relacion and relacion != "independiente":
        return "Autodeclarado"
    return "Documentado"


TIPOS = {"dijo", "hizo", "atribuido"}

OBLIGATORIOS = ["id", "tipo", "sujeto", "texto", "cita_textual", "contexto",
                "fuente", "interes_publico", "diligencia", "aviso_previo"]

# Qué clase de fuente puede sostener qué clase de afirmación.
# Sin esta tabla, `hizo` + fuente del propio sujeto producía etiqueta
# "Documentado": el currículum de alguien se convertía en registro oficial.
# El riesgo de este método no es sólo atacar a una persona; es verificarle la
# publicidad, y ese abuso no lo denuncia nadie.
COMPATIBLES = {
    "dijo": {"documento-propio", "transcripcion-video", "prensa", "academico"},
    "hizo": {"gaceta-oficial", "registro-oficial"},
    "atribuido": {"prensa", "informe-ong", "academico"},
}

# Lo que precede a una cita y puede invertir su sentido.
#
# NO se ancla al final. La primera versión exigía la negación pegada a la cita,
# y "No se permitirá el financiamiento de…" la burlaba: la negación estaba tres
# palabras antes. Se busca en toda la ventana previa.
INVERSORES = re.compile(
    r"\b(?:no|ni|nunca|jamas|tampoco|niega|nego|rechaza|rechazo|desmiente|"
    r"desmintio|segun|acusa|acuso|denuncia|denuncio|supuestamente|"
    r"presuntamente|es falso que|sostiene que|afirma que|asegura que)\b")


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
    if tipo not in TIPOS:
        fallos.append(f"{pre}: tipo «{tipo}» desconocido")
    else:
        esperada = etiqueta_esperada(tipo, f.get("relacion_con_el_sujeto", ""))
        if af.get("etiqueta") and af["etiqueta"] != esperada:
            fallos.append(
                f"{pre}: con tipo «{tipo}» y fuente "
                f"«{f.get('relacion_con_el_sujeto')}» la etiqueta es "
                f"«{esperada}», no «{af['etiqueta']}»")

    # La regla antidifamación: si lo afirma un tercero, hay que nombrarlo.
    if tipo == "atribuido" and not f.get("medio"):
        fallos.append(
            f"{pre}: tipo «atribuido» sin fuente.medio — hay que poder decir "
            f"QUIÉN lo afirma; si no, se estaría afirmando como hecho propio")

    if len(af["cita_textual"]) < 60:
        fallos.append(
            f"{pre}: cita_textual de {len(af['cita_textual'])} caracteres; "
            f"el mínimo es 60. Tres palabras no son una cita, son un recorte")

    # La fecha que exige el método es la del HECHO, no la de la descarga.
    # Todo el contraste cronológico depende de ella.
    if tipo in ("dijo", "hizo") and not af.get("fecha_hecho"):
        fallos.append(
            f"{pre}: tipo «{tipo}» sin fecha_hecho. «recuperado» es cuándo se "
            f"descargó la página, no cuándo se dijo o se hizo")

    # Compatibilidad tipo × fuente.tipo.
    ftipo = f.get("tipo", "")
    if tipo in COMPATIBLES and ftipo and ftipo not in COMPATIBLES[tipo]:
        fallos.append(
            f"{pre}: una fuente «{ftipo}» no puede sostener una afirmación "
            f"«{tipo}» (admitidas: {', '.join(sorted(COMPATIBLES[tipo]))})")

    # Fuente no independiente -> Autodeclarado, nunca Documentado.
    rel = f.get("relacion_con_el_sujeto")
    if not rel:
        fallos.append(f"{pre}: falta fuente.relacion_con_el_sujeto")


    # --- Defensa del Art. 443.1 CP / Álvarez Ramos §113 ---
    #
    # En Venezuela la verdad NO es defensa por defecto: el Art. 443 del Código
    # Penal prohíbe probarla salvo en tres casos tasados. El único utilizable
    # aquí es que el ofendido sea funcionario público y el hecho se relacione
    # con su cargo. Si eso no consta, no hay defensa que construir.
    ip = af.get("interes_publico") or {}
    for c in ("sujeto_era_funcionario", "hecho_en_ejercicio"):
        if c not in ip:
            fallos.append(f"{pre}: falta interes_publico.{c}")
    if not (ip.get("relevancia_publica") or "").strip():
        fallos.append(f"{pre}: falta interes_publico.relevancia_publica")
    elif len(ip["relevancia_publica"]) < 20:
        fallos.append(f"{pre}: relevancia_publica demasiado genérica")
    if ip.get("sujeto_era_funcionario") is False and tipo != "dijo":
        fallos.append(
            f"{pre}: el sujeto NO era funcionario y el tipo es «{tipo}». "
            f"Fuera del Art. 443.1 CP no hay prueba de la verdad admisible: "
            f"esta afirmación no es defendible y no se publica")

    # Rastro de diligencia: la SC 1013/2001 valora el contraste PREVIO.
    dil = af.get("diligencia") or {}
    if "segunda_fuente" not in dil or "no_confirmado" not in dil:
        fallos.append(f"{pre}: falta el rastro de diligencia (segunda_fuente / no_confirmado)")
    elif not dil.get("segunda_fuente") and not dil.get("no_confirmado"):
        fallos.append(
            f"{pre}: sin segunda fuente y sin declarar qué no se pudo confirmar. "
            f"Para una persona viva, publicar sin segunda copia no es admisible")

    # Aviso previo al sujeto.
    av = af.get("aviso_previo") or {}
    if "enviado" not in av:
        fallos.append(f"{pre}: falta aviso_previo.enviado")
    elif av.get("enviado") and not av.get("fecha"):
        fallos.append(f"{pre}: aviso_previo enviado sin fecha")
    elif not av.get("enviado") and tipo != "dijo":
        fallos.append(
            f"{pre}: tipo «{tipo}» sin aviso previo al sujeto. Sólo las citas "
            f"de lo que la propia persona dijo públicamente se eximen")

    # Terceros nombrados en la cita.
    if af.get("terceros_anonimizados") is False:
        fallos.append(
            f"{pre}: hay terceros nombrados sin anonimizar. Quien no es el "
            f"sujeto no tiene condición de figura pública ni el escudo del "
            f"Art. 443.1")

    # Atribuido: estado procesal y respuesta del sujeto, o se imprime la ausencia.
    if tipo == "atribuido":
        fallos.append(
            f"{pre}: las afirmaciones «atribuido» se registran pero NO se "
            f"publican (METODO.md). Repetir una imputación es publicarla: "
            f"nombrar al tercero no traslada la responsabilidad "
            f"(Art. 57 CRBV, TSJ/SC 1013-2001)")
        if not af.get("estado_procesal"):
            fallos.append(
                f"{pre}: imputación sin «estado_procesal». Una denuncia, un "
                f"sobreseimiento y una condena firme no son lo mismo")
        if not af.get("respuesta_del_sujeto"):
            fallos.append(
                f"{pre}: imputación sin «respuesta_del_sujeto». Admite «no "
                f"solicitada», pero la ausencia se imprime, no se omite")

    campos_prosa = {"texto": af["texto"]}
    if af.get("notas"):
        # `notas` era el desague: el unico campo donde se podia escribir
        # cualquier cosa sin fuente. Ahora rige igual que `texto`.
        campos_prosa["notas"] = af["notas"]
    for campo, valor in campos_prosa.items():
      texto_norm = sin_tildes(valor)
      for palabra in VALORATIVAS:
        if re.search(rf"\b{re.escape(sin_tildes(palabra))}{SUFIJOS}\b", texto_norm):
            fallos.append(
                f"{pre}: lenguaje valorativo en «{campo}»: «{palabra}». "
                f"El perfil registra hechos citables; valorar va en Analisis/ "
                f"con etiqueta Ensayo")

    # La cita debe estar en la copia local, Y su contexto debe contenerla.
    #
    # La versión anterior sólo comprobaba «la cita aparece». Eso licencia el
    # recorte: quitando una negación se obtiene una cita LITERALMENTE EXACTA,
    # verificada por máquina, que afirma lo contrario del documento. La revisión
    # adversarial lo demostró sobre el propio corpus de este repositorio.
    loc = f.get("cache_local")
    aguja = re.sub(r"\s+", " ", af["cita_textual"]).strip()
    ctx = re.sub(r"\s+", " ", af.get("contexto", "")).strip()

    if not loc:
        fallos.append(f"{pre}: falta fuente.cache_local — sin copia local la "
                      f"cita no es comprobable por máquina")
    else:
        p = RAIZ / loc
        if not p.exists():
            fallos.append(f"{pre}: cache_local «{loc}» no existe")
        else:
            pajar = re.sub(r"\s+", " ", p.read_text(encoding="utf-8", errors="replace"))
            if aguja not in pajar:
                fallos.append(
                    f"{pre}: la cita_textual NO aparece en {loc} — "
                    f"o la cita es inexacta o la fuente no es la que dice ser")
            else:
                # El contexto publicado también tiene que ser real.
                if ctx and ctx not in pajar:
                    fallos.append(f"{pre}: el «contexto» no aparece en {loc}")
                # Recorte a mitad de palabra.
                i = pajar.find(aguja)
                antes = pajar[max(0, i - 90):i]
                despues = pajar[i + len(aguja): i + len(aguja) + 1]
                if antes[-1:].isalnum():
                    fallos.append(f"{pre}: la cita empieza a mitad de palabra")
                if despues.isalnum():
                    fallos.append(f"{pre}: la cita termina a mitad de palabra")
                # Negación o verbo de atribución justo antes.
                inv = INVERSORES.search(sin_tildes(antes))
                if inv and not af.get("notas"):
                    fallos.append(
                        f"{pre}: «{inv.group(0)}» aparece en las 90 caracteres "
                        f"anteriores a la cita y puede invertir su sentido. "
                        f"O se amplía la cita para incluirlo, o se explica en "
                        f"«notas» por qué no cambia lo que se afirma")

    if ctx and aguja not in ctx:
        fallos.append(f"{pre}: el «contexto» no contiene la cita_textual")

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
