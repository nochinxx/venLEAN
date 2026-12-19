# venLEAN — la Constitución de Venezuela como programa en Lean 4

[![Lean Action CI](https://github.com/nochinxx/venLEAN/actions/workflows/lean_action_ci.yml/badge.svg)](https://github.com/nochinxx/venLEAN/actions/workflows/lean_action_ci.yml)

Este repositorio codifica la **Constitución de la República Bolivariana de
Venezuela** y la cadena de cambios que ha sufrido, de forma que un computador
pueda replicarla edición por edición y verificar que las codificaciones no se
contradigan entre sí.

Inspirado en [`maria-rcks/chiLEAN`](https://github.com/maria-rcks/chiLEAN)
(Chile, 1980–2026).

> **Estado actual:** en construcción.
>
> - ⚠ **Hallazgo del 10-12-2026:** a una de las dos ediciones oficiales cotejadas
>   **le falta texto constitucional** — el Art. 49 sin el derecho a intérprete.
>   Ver [`Casos/006`](Casos/006-una-edicion-oficial-defectuosa.md). El texto base
>   del proyecto se cambió por ello.
>
> - Las fuentes de la Vía A están establecidas y citadas (ver [`FUENTES.md`](FUENTES.md)),
>   y cotejadas contra copias independientes (ver [`COTEJO.md`](fuentes/go-5908-2009/COTEJO.md)).
> - La cadena de herramientas compila: Lean **4.36.0**, `lake build` en verde.
> - **Primer artículo formalizado:** el **230**, con cuatro enunciados
>   verificados por el núcleo. Ver [`Casos/001-reeleccion-indefinida.md`](Casos/001-reeleccion-indefinida.md).
> - **Cuerpo completo codificado:** los 350 artículos, cada uno con el veredicto
>   de su cotejo. Verificado por el núcleo que la numeración va de 1 a 350 **sin
>   huecos ni repeticiones**.
> - **Cero referencias cruzadas rotas** entre las 17 numéricas — pero el texto
>   casi no usa referencias numéricas, así que la comprobación dice menos de lo
>   que parece. Ver [`Casos/002`](Casos/002-referencias-cruzadas.md).
> - **La Enmienda de 2009 fue exhaustiva:** agotó los cinco artículos del texto
>   de 1999 que imponían un límite de reelección. Verificado por el núcleo.
> - **Réplica real del Art. 230**: el núcleo recibe el texto de 1999, ejecuta la
>   supresión y comprueba que el resultado es el texto vigente. No es un teorema
>   de existencia. Ver [`VenLEAN/Reformas/Enmienda2009.lean`](VenLEAN/Reformas/Enmienda2009.lean).
> - ⚠ **Y tiene un tope medido:** sólo los artículos cortos. Con los cinco, el
>   núcleo pasó de 10 minutos y 7,3 GB. El límite está escrito, no disimulado.
> - Los otros cuatro artículos enmendados (160, 162, 174, 192) **no** se
>   codifican todavía: las ediciones oficiales disponibles discrepan entre sí y
>   no hay facsímil que dirima ([issue #5](https://github.com/nochinxx/venLEAN/issues/5)).

---

## ⚠ Lo único que hay que entender antes de leer cualquier cifra

**Lean no entiende de derecho. No demuestra nada sobre el significado de la ley.**

Un artículo se codifica **a mano** como un enunciado formal — por ejemplo,
`periodoPresidencial = 6`. Esa codificación es un **juicio humano**. Lo que Lean
hace después es comprobar que las codificaciones sean mutuamente consistentes.
Lean **nunca** comprueba que la codificación sea fiel al artículo.

Por eso cada hallazgo lleva una etiqueta, y **las etiquetas no son
intercambiables**:

| Etiqueta | Qué significa | Quién responde |
|---|---|---|
| **Lean** | El núcleo (*kernel*) lo verificó. | La máquina |
| **Lectura** | Un humano interpretó el documento así. Las citas están verificadas por máquina; la interpretación **no**. | Un humano, sobre el texto |
| **Ensayo** | Interpretación, opinión o análisis. **No es un hallazgo.** Puede ser discutible, provocador o equivocado. | Un humano, sobre el mundo |

La tercera etiqueta existe porque el corpus histórico invita a interpretar — qué
valores perduran, qué dice de un país tener 26 constituciones — y esa clase de
afirmación es valiosa pero **no es del mismo tipo** que "el núcleo verificó que
la numeración no tiene huecos". Mezclarlas destruiría las dos.

Un texto etiquetado **Ensayo** no cita Gaceta ni compila. Se le pide otra cosa:
que diga desde qué supuesto habla.

chiLEAN marca apenas **2 de 15** contradicciones como **Lean**. Esa contención es
la razón por la que se le toma en serio. **Exagerar aquí destruye el proyecto
completo**: en el momento en que una supuesta "demostración" resulte ser una
opinión, todas las demás cifras quedan bajo sospecha.

### Segunda frontera: el texto no es la práctica

Esto mide **lo que el documento dice**. No dice nada sobre si algún artículo se
cumple, se respeta o se aplica. Para Venezuela esa distinción es la diferencia
entre un aporte y un panfleto. No se difumina — ni siquiera en un titular.

---

## De dónde viene esto y en qué se convirtió

Empezó con una pregunta estrecha: **¿se puede escribir la Constitución vigente
como un programa y comprobar que su lógica cierra?**

Esa parte funciona y es el corazón del proyecto. El núcleo de Lean ya verifica
que la numeración del articulado va de 1 a 350 sin huecos, que ninguna
referencia cruzada apunta a un artículo inexistente, y que el texto vigente del
Artículo 230 se **deriva** del de 1999 aplicándole la Enmienda de 2009 — no se
afirma, se reproduce.

Pero al construirlo apareció algo que no estaba en la pregunta original: **el
material es más interesante que el método**. Venezuela ha tenido unas 26
constituciones desde 1811, más que casi cualquier país del mundo. Esa pila de
textos es un registro de doscientos años de discusiones sobre el poder, y casi
nadie la ha leído como un conjunto.

Así que el proyecto tiene dos partes que se alimentan entre sí:

### La verificación — el texto vigente como programa

La Constitución **en vigor**: 350 artículos, las disposiciones transitorias, y
cada cambio posterior reproducido con su fundamento legal.

- **Enmienda Nº 1 (2009)** — Arts. 160, 162, 174, 192 y 230
- **Reforma de 2007** — *rechazada en referendo*: aparece en la cadena como una
  **no-edición**, porque lo que se propuso y se rechazó también es procedencia
- **Constituyente de 2017** — emitió decretos; **enumeración pendiente**

Aquí Lean gana su sitio: hay un texto en vigor, y "qué dice exactamente, y por
qué cadena de ediciones" es una pregunta disputada en Venezuela. Una
reproducción byte a byte donde cada paso cita su Gaceta vale precisamente porque
la cadena está en disputa.

### El corpus histórico — 26 constituciones como datos

Las 26 constituciones anteriores no están vigentes, así que no hay nada que
"verificar" en ellas en el sentido del núcleo. Lo que sí hay es **linaje**:

- ¿Qué cláusulas sobreviven textualmente de un texto a otro, y cuáles mueren?
- ¿Qué heredó y qué inventó cada constitución?
- ¿Cuánto duró cada una, y qué tienen en común las que duraron?
- ¿Cuáles son los valores que **nunca** cambian, a través de dictaduras y
  repúblicas?

Eso es trabajo de *diff* y de datos. Usa las mismas herramientas de cotejo que
la otra parte —`herramientas/cotejar.py` no sabe qué año está comparando— y
produce hallazgos de otra naturaleza: no "esto está verificado", sino "esto es
lo que el país ha dicho de sí mismo durante dos siglos".

**Las 26 ya están descargadas, extraídas y medidas**, con SHA-256 de cada PDF.
Ver [`Historico/`](Historico/).

Y el primer resultado contradice el titular que lo motivaba: **"26
constituciones" cuenta documentos, no rupturas.** Varios de esos textos
reproducen entre el 55 % y el 78 % del anterior —la mayoría, en el período
gomecista— mientras que 1947, 1953, 1961 y 1999 son reescrituras reales, por
debajo del 1,5 % de continuidad literal. El número mezcla dos cosas distintas.

### Por qué ahora

Venezuela está reconstruyendo instituciones. Cuando un país rehace su Tribunal
Supremo y discute reglas, la pregunta "¿qué dice exactamente el texto, y desde
cuándo?" deja de ser académica.

Una herramienta que reproduzca el texto vigente con su procedencia, y que sepa
qué se intentó antes y cómo terminó, es infraestructura para verificar lo que se
afirma en público. **Este repositorio no opina sobre política. Comprueba
afirmaciones sobre documentos**, que es una cosa mucho más pequeña y mucho más
útil.

## El hallazgo que justifica el proyecto

**El texto vigente no es un documento continuo, y la propia Gaceta lo ordena así.**

El Artículo 2 de la Enmienda Nº 1 prescribe su propio formato de publicación:

> *Imprímase íntegramente la Constitución de la República Bolivariana de
> Venezuela, y publíquese a continuación de esta Constitución la Enmienda
> sancionada y anótese al pie de los artículos 160, 162, 174, 192 y 230 del texto
> constitucional la referencia de número y fecha de esta Enmienda.*

Es decir: se imprime el cuerpo de 1999 **sin modificar**, se anexa la enmienda
después, y se agrega una nota al pie en los cinco artículos afectados. La reforma
**no se incorpora al texto**.

Resultado: en el documento conviven **dos Artículos 230**, y solo la nota al pie
— `(Ver Enmienda N° 1 de fecha 15 de febrero de 2009)`, impresa tras el texto de
1999 — indica cuál rige:

| | Cuerpo (texto de 1999) | Anexo (enmienda de 2009) |
|---|---|---|
| **Art. 230** | "El período presidencial es de seis años. El Presidente o Presidenta de la República puede ser reelegido o reelegida, **de inmediato y por una sola vez, para un nuevo período**." | "El período presidencial es de seis años. El Presidente o Presidenta de la República **puede ser reelegido o reelegida**." |

La reelección presidencial indefinida es la supresión de esas **11 palabras (56
caracteres)**:
*de inmediato y por una sola vez, para un nuevo período*.

Quien lee el documento oficial tiene que resolver ese reemplazo por su cuenta.
Eso es mecánico, comprobable, y es exactamente para lo que sirve un motor de
réplica.

**Etiqueta: Lectura.** Que ambas cadenas estén en el documento es comprobable por
máquina, y ya se comprobó en **dos ediciones oficiales distintas**
(ver [`COTEJO.md`](fuentes/go-5908-2009/COTEJO.md)). Pasará a ser **Lean** cuando
se codifique. Que el anexo *derogue* el cuerpo es una interpretación del
Artículo 2 — segura, porque el Artículo 2 es explícito, pero interpretación.

> ⚠ **Lo que todavía no se puede afirmar.** No se posee ningún **facsímil** de la
> Gaceta: solo reproducciones tipográficas oficiales. Y las dos reproducciones de
> 2009 **no coinciden en el uso de mayúsculas** dentro del anexo (`Gobernador`
> frente a `gobernador`). El Art. 230 sí coincide exactamente en ambas; los otros
> cuatro artículos enmendados quedan sin dirimir. La sustancia del hallazgo no
> está en duda; la forma exacta del texto vigente, todavía sí.

---

## Estructura

```
Casos/        hallazgos en prosa, cada uno etiquetado Lean o Lectura
herramientas/ utilidades de cotejo y verificación
VenLEAN/
  Const/      el texto como datos
    Corpus.lean       los 350 artículos (generado)
    Articulo230.lean  el artículo enmendado, en detalle
    Referencias.lean  las referencias cruzadas
  Reformas/
    Cadena.lean       la cadena de ediciones, con la no-edición de 2007
fuentes/      reproducciones oficiales, texto extraído y cotejos

VenLEAN.lean  raíz de la biblioteca
lakefile.toml configuración de Lake
lean-toolchain versión exacta de Lean (no cambiar a la ligera)
```

---

## Cómo revisar este repositorio

Este proyecto **depende de la revisión externa**. No hay forma de que una sola
persona garantice que 350 artículos están codificados fielmente.

Lo más útil que puede hacer alguien que lo revise:

1. **Cuestionar una codificación.** Tomar un artículo de `VenLEAN/Const/`, leer el texto
   oficial en `fuentes/`, y decir si la traducción formal es infiel. Esto es lo
   más valioso, porque es justo lo que Lean no puede comprobar.
2. **Cuestionar una etiqueta.** Si algo está marcado **Lean** y en realidad
   depende de una interpretación, es un error grave. Repórtelo.
3. **Cuestionar una fuente.** Si una cita de *Gaceta Oficial* no corresponde, o
   existe un facsímil mejor, abra un *issue*.
4. **Aportar facsímiles faltantes.** Ver los pendientes al final de
   [`FUENTES.md`](FUENTES.md) — falta sobre todo la **G.O. 36.680** del
   30-12-1999.

Las discrepancias se reportan como *issues*. No hace falta saber Lean para
revisar lo más importante: la fidelidad entre el texto oficial y su codificación.

---

## Reproducibilidad

Lean fija la versión exacta del compilador en el archivo `lean-toolchain`. Para
reproducir las verificaciones hace falta `elan`, el gestor de versiones de Lean:

```sh
curl https://elan.lean-lang.org/elan-init.sh -sSf | sh
source $HOME/.elan/env
git clone https://github.com/nochinxx/venLEAN && cd venLEAN
lake build
```

`elan` lee [`lean-toolchain`](lean-toolchain) y cambia automáticamente a la
versión fijada allí — hoy `leanprover/lean4:v4.36.0`. Esto no es un detalle
administrativo: una afirmación de "el núcleo lo verificó" solo es reproducible si
otra persona puede ejecutar el mismo núcleo.

El proyecto **no depende de mathlib** ni de ninguna otra biblioteca. Codificar un
texto constitucional no la necesita, y añadirla costaría varios GB sin aportar
nada. Cualquier dependencia nueva debe justificarse en su *pull request*.

Cada *push* y cada *pull request* ejecuta `lake build` en CI, así que el estado de
la verificación es público y no depende de la máquina de nadie.

---

## Cómo sabemos que aquí no hay trampas

```sh
python3 herramientas/comprobar_fuente_lean.py
```

Corre en CI **antes** de compilar, sin necesitar Lean, y falla si aparece
`sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `partial` u `opaque`.

Eso convierte en **propiedad mecánica** lo que antes era una promesa escrita:
que ninguna demostración está admitida sin probar y que la comprobación nunca se
delega al compilador. Idea tomada de
[`degrootruben/lean-dutch-law`](https://github.com/degrootruben/lean-dutch-law).

Y toda cifra publicada que haya cambiado está en
[`CORRECCIONES.md`](CORRECCIONES.md), con su valor anterior y el motivo —
incluidas las veces que este proyecto se equivocó solo.

---

## Hallazgos hasta ahora

| Caso | Hallazgo | Etiqueta |
|---|---|---|
| [001](Casos/001-reeleccion-indefinida.md) | La reelección presidencial indefinida es la supresión de 11 palabras del Art. 230 | **Lean** + Lectura |
| [002](Casos/002-referencias-cruzadas.md) | El texto casi no se cita a sí mismo: 17 referencias numéricas, **ninguna rota** | **Lean** + Lectura |
| [003](Casos/003-corpus-completo.md) | Los 350 artículos codificados, numeración completa sin huecos, 260 corroborados por dos ediciones | **Lean** + Lectura |
| [004](Casos/004-la-no-edicion.md) | El texto vigente se **deriva** de la cadena de ediciones; la reforma rechazada de 2007 ocupa un lugar en ella | **Lean** + Lectura |
| [005](Casos/005-la-enmienda-fue-exhaustiva.md) | La Enmienda de 2009 **agotó** los cinco límites de reelección del texto; el sexto artículo ya no tenía ninguno | **Lean** + Lectura |
| [006](Casos/006-una-edicion-oficial-defectuosa.md) | A una edición oficial en `.gob.ve` **le falta texto**: el Art. 49 sin el derecho a intérprete, el Art. 33 sin el plazo de residencia | **Lectura** |
| [007](Casos/007-la-otra-edicion-tambien-falla.md) | La **otra** edición oficial imprime el Art. 284 como «384». Cotejadas dos, un defecto en cada una | **Lectura** |

Y una crítica encargada contra el propio proyecto:
[`Analisis/revision-adversarial.md`](Analisis/revision-adversarial.md) — encontró
ocho artículos a los que les faltaba texto, un recuento equivocado repetido en
seis archivos, y dos teoremas sin poder refutatorio. Publicada sin editar.

---

## Licencia

Código y codificaciones: MIT (ver [`LICENSE`](LICENSE)).

Los textos constitucionales reproducidos en `fuentes/` son documentos oficiales
de la República Bolivariana de Venezuela publicados en *Gaceta Oficial*, y se
incluyen con su cita de origen con fines de verificación.
