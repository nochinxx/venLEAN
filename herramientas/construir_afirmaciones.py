#!/usr/bin/env python3
"""Genera Planes/smith-vfw/afirmaciones-propias.json.

Las citas NO se teclean: se recortan del archivo cacheado por numero de linea y
marcadores, de modo que la exactitud literal esta garantizada por construccion.
"""
import hashlib
import json
from pathlib import Path

RAIZ = Path("/Users/marios-agent/code/venlean")
CACHE = "Planes/smith-vfw/fuentes/vfw-texto.md"
RUTA = RAIZ / CACHE
LINEAS = RUTA.read_text(encoding="utf-8").split("\n")
SHA = hashlib.sha256(RUTA.read_bytes()).hexdigest()

URL = "https://venezuelafirstworld.com/VenezuelaFirstWorld.pdf"
WEB = ("http://web.archive.org/web/20260510052855/"
       "https://venezuelafirstworld.com/VenezuelaFirstWorld.pdf")
SITIO = "https://venezuelafirstworld.com/"
RECUPERADO = "2026-12-19"
FECHA = "2026-05-01"
SUJETO = "Roberto Smith Perera"

NO_CONF_BIO = (
    "Los cargos, empresas y títulos citados son declaración del propio sujeto. "
    "La segunda copia (su sitio web, versión en español) también es suya, así "
    "que no es corroboración independiente: no se han cotejado contra Gaceta "
    "Oficial ni contra registros de las universidades mencionadas.")
NO_CONF_PLAN = (
    "La copia local es una extracción a texto del PDF original; la segunda "
    "copia es el mismo PDF en archive.org, no una fuente independiente. No se "
    "ha cotejado página por página contra el facsímil.")

NOTA_BIO = ("La sección «ABOUT THE AUTHOR» del propio documento está redactada "
            "en tercera persona, pero es texto publicado por el sujeto.")
NOTA_MD = (" Los marcadores «_» y «**» que aparecen dentro de la cita "
           "proceden de la extracción automática del PDF a texto y no figuran "
           "en el documento original: allí el pasaje va en cursiva y negrita.")


def recorta(linea, ini, fin):
    t = LINEAS[linea - 1]
    a = t.index(ini)
    b = t.index(fin, a) + len(fin)
    return t[a:b]


def bloque(a, b):
    return "\n".join(x.strip() for x in LINEAS[a - 1:b] if x.strip())


# (id, linea, ini, fin, ctx(a,b), texto, relevancia, localizador, notas, bio?)
D = [
    (1, 75, "Roberto Smith Perera is Venezuelan", "private sector.", (74, 75),
     "En la sección de autoría de su propio plan se describe como empresario "
     "venezolano y estratega de políticas públicas con más de 35 años de "
     "experiencia en el gobierno y el sector privado.",
     "La trayectoria que alguien se atribuye condiciona cómo debe leerse el "
     "plan de gobierno que firma.",
     "p. 5/710, sección ABOUT THE AUTHOR", NOTA_BIO, True),

    (2, 75, "He was the author of Venezuela", "El Gran Viraje", (74, 75),
     "Declara haber sido el autor del Octavo Plan de Desarrollo de la Nación, "
     "El Gran Viraje.",
     "La autoría de un plan nacional anterior es el antecedente más directo "
     "para contrastar con el plan que propone ahora.",
     "p. 5/710, sección ABOUT THE AUTHOR", NOTA_BIO, True),

    (3, 75, "He served as Minister of Transport", "history.", (74, 75),
     "Declara haberse desempeñado como Ministro de Transporte y "
     "Comunicaciones, con 120.000 personas y 12 empresas de infraestructura y "
     "servicios a su cargo, y haber dirigido el que describe como el mayor "
     "programa de privatización de la historia de Venezuela.",
     "Haber ejercido un ministerio y dirigido un programa de privatización es "
     "registro de gestión pública contrastable con lo que el plan propone.",
     "p. 5/710, sección ABOUT THE AUTHOR", NOTA_BIO, True),

    (4, 75, "He also served as Ambassador", "Luxembourg.", (74, 75),
     "Declara haberse desempeñado como Embajador ante la Unión Europea, "
     "Bélgica y Luxemburgo.",
     "El ejercicio de una representación diplomática es un cargo público "
     "verificable en el registro oficial.",
     "p. 5/710, sección ABOUT THE AUTHOR", NOTA_BIO, True),

    (5, 77, "In the private sector", "McKinsey & Company.", (76, 77),
     "Declara ser fundador y antiguo director ejecutivo de DIGITEL Venezuela y "
     "DIGICEL El Salvador, y antiguo consultor de McKinsey & Company.",
     "El plan asigna el papel principal al capital privado, y la experiencia "
     "empresarial que su autor se atribuye es parte de su fundamento.",
     "p. 5/710, sección ABOUT THE AUTHOR", NOTA_BIO, True),

    (6, 77, "His intellectual work", "o Caos", (76, 77),
     "Declara que su trabajo intelectual se ha centrado en reforma económica, "
     "estrategia energética y desarrollo liderado por el sector privado, y que "
     "es autor de Venezuela Visión o Caos.",
     "Una obra previa del mismo autor es material comparable con el plan "
     "actual y permite contrastar continuidades.",
     "p. 5/710, sección ABOUT THE AUTHOR", NOTA_BIO, True),

    (7, 79, "He holds a B.S.", "Harvard University.", (78, 79),
     "Declara tener una licenciatura en Matemáticas de la Universidad Simón "
     "Bolívar y un doctorado en Políticas Públicas de la Universidad de "
     "Harvard.",
     "Las credenciales académicas que alguien se atribuye al firmar un plan "
     "técnico son parte de lo que el lector pondera.",
     "p. 5/710, sección ABOUT THE AUTHOR", NOTA_BIO, True),

    (8, 31, "For decades, I have studied", "resource-rich countries.", (29, 31),
     "Escribe que durante décadas ha estudiado y experimentado "
     "profesionalmente la relación entre desempeño institucional, mercados de "
     "capitales y desarrollo nacional en países ricos en recursos.",
     "Es la base de experiencia que el autor invoca en primera persona para "
     "sostener el diagnóstico del plan.",
     "p. 3/710, sección WHY THIS BLUEPRINT", None, True),

    (9, 37, "This Blueprint is not a political document.", "external actor.",
     (37, 37),
     "Afirma que el plan no es un documento político y que no defiende a "
     "ningún partido, facción ni actor externo.",
     "El propio documento declara su naturaleza, y esa declaración delimita "
     "con qué criterio pide ser leído.",
     "p. 3/710, sección WHY THIS BLUEPRINT", None, False),

    (10, 203, "Venezuela will execute", "21st century.", (201, 203),
     "El plan anuncia un programa soberano de reconstrucción e inversión de 6 "
     "billones de dólares a diez años, basado principalmente en inversión "
     "privada.",
     "Es la cifra y el plazo que encabezan todo el plan y de los que dependen "
     "las demás cifras sectoriales.",
     "p. 8/710, sección THE $6 TRILLION OPPORTUNITY", None, False),

    (11, 209, "It is_ **_self-financed", "first-class global economy by 2036",
     (209, 209),
     "El plan afirma que el programa se autofinancia con las reservas probadas "
     "de petróleo y gas y que está diseñado para entregar una economía global "
     "de primera clase en 2036.",
     "El autofinanciamiento y la fecha de 2036 son los dos supuestos que "
     "sostienen la viabilidad declarada del programa.",
     "p. 8/710, sección THE $6 TRILLION OPPORTUNITY", None, False),

    (12, 237, "At a production level", "sovereign wealth fund.", (235, 237),
     "El plan fija una producción de 10 millones de barriles diarios con "
     "ingresos petroleros superiores a 300.000 millones de dólares anuales "
     "como fuente de financiamiento del programa.",
     "La meta de producción petrolera es la variable de la que depende el "
     "financiamiento declarado de todo el programa.",
     "p. 9/710, THE SELF-FINANCING FOUNDATION", None, False),

    (13, 259, "Measured on a per capita basis", "United Arab Emirates.",
     (257, 259),
     "El plan cifra la intensidad de inversión del programa en más de 160.000 "
     "dólares por venezolano a lo largo de diez años.",
     "La cifra por habitante es la forma en que el propio plan pide que se "
     "compare su escala con la de otras transformaciones nacionales.",
     "p. 10/710, THE SCALE OF THE OPPORTUNITY", None, False),

    (14, 1057, "By 2036, Venezuela operates", "democratic legitimacy.",
     (1054, 1057),
     "El plan define el éxito de la Visión 2036 como el logro simultáneo de "
     "diez resultados medibles en diez ámbitos.",
     "Es el criterio de exito que el propio plan se fija y contra el cual "
     "dice evaluar cada inversion sectorial.",
     "p. 57/710, cap. 7 Vision 2036", None, False),

    (15, 9894, "The Consejo de", "governance can function.", (9892, 9894),
     "El plan atribuye al Consejo de Reconstrucción Nacional la función de "
     "concentrar la autoridad ejecutiva durante un periodo constitucionalmente "
     "limitado, antes de que opere un gobierno democrático pleno.",
     "El plan propone que la autoridad ejecutiva se concentre en un órgano no "
     "electo antes de las elecciones, lo que afecta el ejercicio de derechos "
     "políticos.",
     "p. 521/710, cap. 30.1", None, False),

    (16, 9904, "mandate is explicitly narrow", "that it cannot override.",
     (9894, 9904),
     "El plan describe el mandato del Consejo de Reconstrucción Nacional como "
     "limitado a la reconstrucción y la transición y con una duración de 36 "
     "meses.",
     "La duración y el alcance del órgano de transición determinan cuánto "
     "tiempo se ejerce el poder sin elección.",
     "p. 521/710, cap. 30.1",
     "La cita empieza a mitad de frase porque el salto de página del PDF "
     "original parte la oración: el sujeto gramatical, «The NRC's», queda al "
     "final de la página 520 y el contexto recogido abarca ambas páginas.",
     False),

    (17, 10004, "The 36-month transition period", "ratification referendum.",
     (10002, 10004),
     "El plan establece que al término de 36 meses el Consejo de "
     "Reconstrucción Nacional debe convocar elecciones generales y someter el "
     "Estatuto a referendo de ratificación.",
     "El plazo para convocar elecciones y el referendo de ratificación son el "
     "límite temporal del gobierno de transición que el plan propone.",
     "p. 527/710, cap. 30.5", None, False),

    (18, 9709, "The CSRR enacts the constitutional dollar standard",
     "banking supervision.", (9709, 9709),
     "El plan establece que el dólar estadounidense pasa a ser la única moneda "
     "de curso legal desde el primer día de vigencia del Estatuto y que el "
     "bolívar se retira.",
     "La sustitución de la moneda de curso legal afecta a los ahorros, los "
     "contratos y los salarios de toda la población.",
     "p. 492/710, cap. 29", None, False),

    (19, None, None, None, (9449, 9457),
     "El plan propone un sistema tributario de tres tasas del 10 %: renta "
     "personal, impuesto al valor agregado sobre el consumo interno y banda "
     "arancelaria externa general.",
     "Las tasas de los impuestos principales determinan la carga fiscal de "
     "cada contribuyente y los ingresos del Estado propuesto.",
     "p. 497/710, cap. 28.2",
     "Los marcadores «**» y «######» proceden de la extracción automática del "
     "PDF a texto y no figuran en el documento original: allí las tres tasas "
     "aparecen como tres líneas destacadas.",
     False),

    (20, 9479, "Under the VFW model", "oil and gas production.", (9477, 9479),
     "El plan destina el 35 % del ingreso bruto de petróleo y gas a cuentas "
     "individuales de los ciudadanos en el FPAP, en sustitución de cualquier "
     "otro gravamen estatal sobre esa producción.",
     "El porcentaje de la renta petrolera que se transfiere a los ciudadanos y "
     "la eliminación del resto de gravámenes definen el régimen fiscal de "
     "hidrocarburos propuesto.",
     "p. 498/710, cap. 28.3", None, False),

    (21, 12927, "The Venezuelan Nation, recognizing",
     "United States of Venezuela.", (12925, 12927),
     "El preámbulo del estatuto constitucional propuesto lo adopta como ley "
     "fundamental de los Estados Unidos de Venezuela.",
     "El plan propone sustituir la Constitución vigente por un estatuto que "
     "cambia incluso la denominación oficial del Estado.",
     "p. 611/710, apéndice, PREAMBLE", None, False),

    (22, 12949, "The territory of Venezuela corresponds", "historical titles.",
     (12947, 12949),
     "El artículo 2 del estatuto propuesto define el territorio por referencia "
     "a la Capitanía General de Venezuela de 1810 e incluye el territorio "
     "Esequibo.",
     "La delimitación territorial propuesta incluye un territorio en "
     "controversia internacional ante la Corte Internacional de Justicia.",
     "p. 612/710, apéndice, art. 2", None, False),
]

salida = []
for (n, linea, ini, fin, ctx, texto, relev, loc, notas, bio) in D:
    if linea is None:
        cita = bloque(*ctx[0:2]) if False else None
    if linea is None:
        cita = "\n".join(x.strip() for x in LINEAS[9450:9457] if x.strip())
    else:
        cita = recorta(linea, ini, fin)
    contexto = bloque(ctx[0], ctx[1])
    assert len(cita) >= 60, (n, len(cita), cita)
    nota = notas
    if n != 19 and ("**" in cita or "_" in cita):
        nota = (nota + NOTA_MD) if nota else NOTA_MD.strip()
    af = {
        "id": f"smith-{n:04d}",
        "tipo": "dijo",
        "sujeto": SUJETO,
        "fecha_hecho": FECHA,
        "texto": texto,
        "cita_textual": cita,
        "contexto": contexto,
        "etiqueta": "Autodeclarado",
        "terceros_anonimizados": True,
        "estado": "vigente",
        "interes_publico": {
            "sujeto_era_funcionario": False,
            "hecho_en_ejercicio": False,
            "relevancia_publica": relev,
        },
        "diligencia": {
            "segunda_fuente": SITIO if bio else WEB,
            "no_confirmado": NO_CONF_BIO if bio else NO_CONF_PLAN,
        },
        "aviso_previo": {
            "enviado": False,
            "fecha": None,
            "via": None,
            "respuesta": None,
        },
        "fuente": {
            "url": URL,
            "tipo": "documento-propio",
            "medio": "Venezuela First World — publicación del propio autor",
            "recuperado": RECUPERADO,
            "localizador": loc,
            "cache_local": CACHE,
            "relacion_con_el_sujeto": "del_sujeto",
            "sha256": SHA,
            "archivo_web": WEB,
        },
    }
    if nota:
        af["notas"] = nota
    salida.append(af)

dest = RAIZ / "Planes/smith-vfw/afirmaciones-propias.json"
dest.write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n",
                encoding="utf-8")
print(f"escritas {len(salida)} afirmaciones en {dest}")
print("sha256 vfw-texto.md:", SHA)
