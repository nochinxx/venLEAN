# Método — planes para el país y quienes los proponen

Rama del proyecto que analiza **propuestas públicas de gobierno** y el
**registro documentado** de quienes las firman.

> ## ⚠ La regla que decide si esto es periodismo o difamación
>
> **Ninguna afirmación sobre una persona se publica sin cita textual, URL
> recuperable y fecha.** No es una aspiración: lo impone
> [`herramientas/validar_perfil.py`](../herramientas/validar_perfil.py), que
> falla el build si encuentra una afirmación sin fuente.
>
> Y una segunda regla, igual de dura: **este método no infiere motivos, ni
> carácter, ni honestidad.** Registra qué dijo alguien, qué hizo según el
> registro oficial, y qué dice su propuesta. Lo demás no es comprobable y no se
> publica.

---

## Las cuatro etiquetas

Heredadas del resto del proyecto, con una añadida que aquí hace falta.

| Etiqueta | Qué es | Qué exige |
|---|---|---|
| **Documentado** | La persona dijo esto, o el registro oficial dice que hizo esto | Cita textual + URL + fecha + hash del documento |
| **Atribuido** | **Un tercero** afirma esto sobre la persona | Cita textual de **quien lo afirma** + su fuente. Se publica como afirmación de ese tercero, **nunca como hecho** |
| **Lectura** | Una lectura de lo que un documento dice | Las citas verificadas; la interpretación no |
| **Ensayo** | Análisis, comparación, opinión | Decir desde qué supuesto se habla |

**`Atribuido` es la etiqueta que evita la difamación.** Que un medio publique
que alguien hizo algo no lo convierte en hecho. Se registra que *ese medio lo
publicó*, con su cita y su fecha, y ahí termina la afirmación del proyecto.

Lo que **no tiene fuente no existe** para este método. No hay categoría para
"se dice que", "es sabido que" ni "todo el mundo recuerda".

---

## Las cinco etapas

### 1. Acopio

Reunir las fuentes. Cada una con URL, fecha de recuperación, tipo y **SHA-256**.
No se interpreta nada en esta etapa; sólo se guarda y se identifica.

Formatos aceptados: PDF, HTML, transcripción de vídeo. **Nunca audio ni vídeo
descargados** — ver *Disciplina de recursos*.

### 2. Perfil documentado

Extraer afirmaciones sobre la persona. Cada afirmación es un registro con
esquema fijo ([`esquema/afirmacion.json`](esquema/afirmacion.json)), y de uno
de **tres tipos**, que no se mezclan:

| Tipo | Significa | Ejemplo de fuente válida |
|---|---|---|
| `dijo` | La persona dijo estas palabras | transcripción de entrevista, columna firmada |
| `hizo` | El registro oficial recoge este acto | Gaceta Oficial, memoria y cuenta, acta |
| `atribuido` | Un tercero afirma algo sobre la persona | nota de prensa, informe de ONG |

Separarlos importa: *decir* y *hacer* son cosas distintas, y *que alguien lo
cuente* es una tercera cosa.

### 3. Estructura de la propuesta

Descomponer el plan en unidades comparables: compromisos, cifras, plazos,
supuestos. Cada una con la página de donde sale.

Un compromiso es una frase que afirma que algo **ocurrirá** o que **se hará**.
Un supuesto es una condición de la que depende. La diferencia decide qué se
puede contrastar.

### 4. Contraste

Dos niveles, y **la distinción entre ellos no es negociable**.

**Nivel 1 — coherencia interna.** ¿La propuesta se contradice a sí misma?
Dos compromisos incompatibles, cifras que no suman, un plazo que depende de algo
programado después. Esto es lógica sobre un solo documento, y es lo más
defendible que produce el método.

**Nivel 2 — propuesta frente a registro.** ¿Lo que propone hoy difiere de lo que
dijo o hizo antes?

> ⚠ **Un cambio de posición no es una contradicción, y menos una falta.**
> Las personas cambian de opinión, y en política suele ser señal de aprendizaje.
> El método registra **cambio de posición documentado**, con las dos citas y sus
> fechas, y **se detiene ahí**. No concluye hipocresía, no infiere oportunismo,
> no puntúa a nadie.
>
> Publicar "dijo A en 2012 y propone no-A en 2026" es información. Añadir "luego
> miente" es difamación con pasos previos.

### 5. Síntesis

Hacerlo legible para quien no va a leer 710 páginas. La síntesis **no puede
introducir afirmaciones nuevas**: cada frase remite a un registro de las etapas
anteriores, o no entra.

---

## Disciplina de recursos

Esta máquina tiene **20 GB libres de disco (90 % ocupado)** y ha tenido
problemas de memoria. El método está diseñado alrededor de eso.

| Regla | Motivo |
|---|---|
| **Transcripciones, nunca audio ni vídeo** | Una hora de vídeo son ~500 MB; su transcripción, ~50 KB. Factor 10.000. |
| **Tope por fuente y tope total**, declarados | Que un PDF enorme no llene el disco sin avisar |
| **Caché y reanudable** | No volver a bajar lo ya bajado |
| **Sin modelos locales** | Un modelo de 12B ocupa 10 GB. Ya tiró la memoria de esta máquina una vez. |
| **Sólo texto en el repositorio** | Los binarios se identifican por hash y URL, no se versionan |
| **Comprobar disco antes de cada etapa** | Parar antes de romper, no después |

---

## Por qué una plantilla y no un informe

El objetivo no es un documento sobre una persona: es un **procedimiento
repetible** para cualquier plan de gobierno y cualquier firmante.

Eso impone tres cosas:

1. **Nada específico del sujeto en el código.** El caso vive en datos, no en la
   herramienta.
2. **El mismo esquema para todos.** Si un sujeto recibe un trato distinto, la
   comparación entre planes deja de valer, y la sospecha de sesgo es razonable.
3. **Coste acotado y declarado.** Si analizar a una persona cuesta una semana,
   no se harán las demás, y un único análisis publicado es un ataque, no una
   comparación.

> **El sesgo por omisión es el riesgo principal.** Analizar un plan con rigor y
> no analizar los demás produce un resultado injusto aunque cada afirmación sea
> cierta. Por eso el primer entregable es la plantilla, y por eso el coste
> importa tanto como la calidad.

## Derecho de réplica

Todo perfil publicado lleva, de forma visible, cómo señalar un error y cómo
pedir rectificación. Una corrección aceptada se registra en
[`CORRECCIONES.md`](../CORRECCIONES.md) como cualquier otra cifra del proyecto,
con su valor anterior.

## Lo que este método NO hace

- **No puntúa personas.** No hay nota, ranking ni semáforo sobre nadie.
- **No predice.** Que un plan sea internamente coherente no dice nada sobre si
  funcionaría.
- **No evalúa intenciones.** Fuera de alcance, por imposible.
- **No sustituye al periodismo.** Produce material verificable para que otros
  trabajen; no investiga, no entrevista, no confronta.
