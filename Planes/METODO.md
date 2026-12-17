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

### ⚠ `Atribuido` se recoge pero **no se publica**

La primera versión de este método decía que `Atribuido` *"es la etiqueta que
evita la difamación"*. **Eso era falso**, y lo señaló la revisión adversarial
encargada antes de ejecutar nada.

Como higiene epistémica la distinción es correcta. Como protección no lo es:
**repetir una imputación es publicarla.** Decir "el medio X afirmó que Y" no
traslada la responsabilidad a X; crea una publicación nueva. Y este método
declara explícitamente que no entrevista ni pide la versión del sujeto — que es
la definición de falta de diligencia.

Por eso, decisión tomada: **las afirmaciones de tipo `atribuido` se registran y
no entran en el perfil publicado.** Las imputaciones de terceros ya están
publicadas por sus autores; republicarlas no añade verificación, añade alcance.

Si alguna vez se publicaran, el validador ya exige lo que haría falta:
`estado_procesal` —una denuncia, un sobreseimiento y una condena firme no son
lo mismo— y `respuesta_del_sujeto`, que admite "no solicitada" pero **imprime la
ausencia** en vez de omitirla.

Lo que **no tiene fuente no existe** para este método. No hay categoría para
"se dice que", "es sabido que" ni "todo el mundo recuerda".

---

## Las cinco etapas

### 1. Acopio

Reunir las fuentes. Cada una con URL, fecha de recuperación, tipo y **SHA-256**.
No se interpreta nada en esta etapa; sólo se guarda y se identifica.

Formatos aceptados: PDF, HTML, transcripción de vídeo. **Nunca audio ni vídeo
descargados** — ver *Disciplina de recursos*.

> ### ⚠ Desconocido no es lo mismo que vacío
>
> Un servidor caído, un 429 o un timeout **no son una ausencia de material**.
> Registrarlos como "no hay nada" fabrica un hallazgo negativo: el método
> concluiría que sobre alguien no consta nada cuando lo que ocurrió fue que el
> archivo estaba fuera de servicio.
>
> `acopiar.py` distingue `FALLO` de `INACCESIBLE`, y el segundo lleva anotado
> que no implica inexistencia. **El sesgo por omisión también se produce por
> accidente técnico**, no sólo por decisión editorial.
>
> Lo mismo con las **variantes del nombre**. En los archivos venezolanos un
> mismo nombre aparece con y sin guion, con uno o dos apellidos, invertido.
> Una consulta con una sola forma produce falsos negativos, y la forma de la
> consulta —no la profundidad del rastreo— determina el resultado. El protocolo
> de [`REGISTRO.md`](REGISTRO.md) exige declarar **todas** las variantes
> buscadas.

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

En 710 páginas **siempre** hay tensiones, y el número de "contradicciones" que
salga dependerá de lo agresivo que sea el detector, no de la calidad del plan.
Este proyecto ya vivió ese desastre: publicó *113 artículos con diferencias
sustantivas* que eran un fallo de expresión regular (ver
[`CORRECCIONES.md`](../CORRECCIONES.md)). Un PDF de 710 páginas es un entorno
**peor** que aquél.

Así que ninguna contradicción se publica sin pasar cinco filtros, declarados en
el propio hallazgo:

1. **Verificación visual** de las dos páginas en conflicto, abiertas como
   imagen. El hallazgo dice qué páginas se abrieron.
2. **Alcance** — ¿rigen al mismo actor, plazo y ámbito?
3. **Jerarquía** — ¿una es meta y la otra instrumento? Eso es un plan, no una
   contradicción.
4. **Prelación** — ¿el documento trae su propia regla de qué prevalece?
5. **Modelo nulo** — correr el mismo detector sobre un **documento de control**
   de extensión parecida y **publicar su tasa junto a la del objetivo**. Si el
   control da 40, encontrar 40 no es un hallazgo. Es lo más barato y lo más
   valioso de la lista.

**Nada de `Planes/` puede llevar nunca la etiqueta Lean.** Formalizar prosa de
política pública no es viable, y el esquema ya lo impide. El techo permanente
de esta etapa es **Lectura**.

**Nivel 2 — propuesta frente a registro.** ¿Lo que propone hoy difiere de lo que
dijo o hizo antes?

Un cambio de posición es un objeto derivado de dos afirmaciones y tiene **su
propio esquema** ([`esquema/cambio.json`](esquema/cambio.json)), porque es el
artefacto más peligroso que produce el método. Exige una `proposicion` única que
las dos citas afirmen o nieguen —si no se puede escribir, no hay cambio—, los
dos contextos completos, qué circunstancias cambiaron entre ambas fechas, y la
explicación del sujeto o la constancia de que no consta.

Y los cambios **nunca se publican solos**: van en una tabla junto a las
continuidades y con el denominador en la cabecera. Nueve filas sueltas son un
pliego de cargos; "de 140 posiciones contrastables, 118 se mantienen, 9
cambiaron, 13 no tienen registro comparable" es información. Cuesta lo mismo.

> ⚠ **Un cambio de posición no es una contradicción, y menos una falta.**
> Las personas cambian de opinión, y en política suele ser señal de aprendizaje.
> El método registra **cambio de posición documentado**, con las dos citas y sus
> fechas, y **se detiene ahí**. No concluye hipocresía, no infiere oportunismo,
> no puntúa a nadie.
>
> Publicar "dijo A en 2012 y propone no-A en 2026" es información. Añadir "luego
> miente" es difamación con pasos previos.

### 5. Síntesis — **se genera, no se redacta**

Hacerlo legible para quien no va a leer 710 páginas.

El validador protege un JSON; **el daño se produce en la prosa**. Si la síntesis
se escribe a mano, toda la contención del método se aplica al insumo de un
proceso cuyo producto nadie inspecciona: la selección, la yuxtaposición y el
orden hacen el trabajo que los adjetivos tenían prohibido.

Así que el perfil **lo emite un generador** a partir de los registros, igual que
`Corpus.lean` se genera y no se teclea:

- orden fijo y cronológico, secciones separadas por tipo;
- cada frase lleva visible el `id` del registro del que sale;
- una frase sin `id` no existe, porque el perfil no se escribe a mano;
- prosa a mano bajo `Planes/` sólo con cabecera `Ensayo` firmada.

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
> cierta.

Admitirlo no basta: un lector no puede descontar un sesgo cuya magnitud
desconoce. Tres medidas, todas baratas:

1. **Preinscripción** en [`REGISTRO.md`](REGISTRO.md): a quién se piensa
   analizar, con qué protocolo, y en qué estado va cada uno — **declarado antes
   de los resultados**. Si un sujeto se abandona, la línea sigue ahí.
2. **Esfuerzo simétrico y publicado.** El sesgo no se mide; la asimetría de
   esfuerzo sí. Si un sujeto tiene 140 afirmaciones y otro 12, eso se imprime.
3. **Denominadores en todo.** "De los N compromisos contrastables, M difieren,
   K coinciden, P no tienen registro comparable." `K` y `P` salen de la misma
   pasada y son lo que impide que el perfil se lea como un pliego de cargos.

> **Y si sólo se corre una vez, el título no lleva el nombre de la persona.**
> Se publica como *"Demostración del método sobre un caso"*, con el sujeto en el
> subtítulo y el registro de cobertura a la vista. El generador estampa él mismo
> la advertencia: si es 1 de 4, lo dice en la primera línea.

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
