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
> - Las fuentes de la Vía A están establecidas y citadas (ver [`FUENTES.md`](FUENTES.md)),
>   y cotejadas contra copias independientes (ver [`COTEJO.md`](fuentes/go-5908-2009/COTEJO.md)).
> - La cadena de herramientas compila: Lean **4.36.0**, `lake build` en verde.
> - **Primer artículo formalizado:** el **230**, con cuatro enunciados
>   verificados por el núcleo. Ver [`Casos/001-reeleccion-indefinida.md`](Casos/001-reeleccion-indefinida.md).
> - **Cuerpo completo codificado:** los 350 artículos, cada uno con el veredicto
>   de su cotejo. Verificado por el núcleo que la numeración va de 1 a 350 **sin
>   huecos ni repeticiones**.
> - **Cero referencias cruzadas rotas** en todo el texto.
> - **La cadena de ediciones reproduce el Art. 230**: el texto vigente se deriva
>   del de 1999 aplicando la Enmienda, no se afirma por separado.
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

| Etiqueta | Qué significa |
|---|---|
| **Lean** | El núcleo (*kernel*) lo verificó. Normalmente: ambas citas están efectivamente en el texto vigente, dada la cadena de ediciones replicada. |
| **Lectura** | Un humano lo interpretó así. Las citas están verificadas por máquina; la interpretación jurídica **no**. |

chiLEAN marca apenas **2 de 15** contradicciones como **Lean**. Esa contención es
la razón por la que se le toma en serio. **Exagerar aquí destruye el proyecto
completo**: en el momento en que una supuesta "demostración" resulte ser una
opinión, todas las demás cifras quedan bajo sospecha.

### Segunda frontera: el texto no es la práctica

Esto mide **lo que el documento dice**. No dice nada sobre si algún artículo se
cumple, se respeta o se aplica. Para Venezuela esa distinción es la diferencia
entre un aporte y un panfleto. No se difumina — ni siquiera en un titular.

---

## Dos vías. Son dos proyectos distintos.

### Vía A — CRBV 1999 y lo que vino después *(la vía principal)*

La Constitución **vigente**: 350 artículos más las disposiciones transitorias, y
después cada cambio posterior replicado con su fundamento legal:

- **Enmienda Nº 1 (2009)** — Arts. 160, 162, 174, 192 y 230 (reelección indefinida)
- **Reforma de 2007** — *rechazada en referendo*; debe aparecer en la historia
  como una **no-edición**, porque "lo que se propuso y se rechazó" forma parte de
  la procedencia
- **Constituyente de 2017** — emitió decretos constituyentes; no se promulgó
  ninguna constitución nueva

**Por qué Venezuela es un mejor caso de estudio que Chile:** el hallazgo chileno
es desorden acumulado. El venezolano es **procedencia**. "¿Cuál es el texto
vigente hoy, y por cuál cadena de ediciones?" es una pregunta genuinamente
disputada aquí, y una réplica byte por byte donde cada edición cita su fundamento
vale precisamente porque la cadena está en disputa.

### Vía B — el corpus histórico *(un proyecto de datos, no de demostración)*

Venezuela ha tenido más constituciones que casi cualquier otro país. Ese es el
dato más interesante del caso — y **Lean aporta casi nada**, porque ninguno de
esos textos está vigente, así que no hay nada que verificar.

Lo que ese corpus pide es **linaje**: qué cláusulas sobreviven textualmente de una
constitución a otra, qué heredó y qué inventó cada texto, cuánto duró cada uno.
Eso es trabajo de *diff* y de datos, no de demostración.

Las dos vías se mantienen separadas. Mezclarlas debilita ambas: la Vía A pierde su
rigor, y la Vía B queda sepultada bajo una maquinaria que no necesita.

---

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

La reelección presidencial indefinida es la supresión de esas cinco palabras:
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

## Hallazgos hasta ahora

| Caso | Hallazgo | Etiqueta |
|---|---|---|
| [001](Casos/001-reeleccion-indefinida.md) | La reelección presidencial indefinida es la supresión de cinco palabras del Art. 230 | **Lean** + Lectura |
| [002](Casos/002-referencias-cruzadas.md) | El texto casi no se cita a sí mismo: 17 referencias numéricas, **ninguna rota** | **Lean** + Lectura |
| [003](Casos/003-corpus-completo.md) | Los 350 artículos codificados, numeración completa sin huecos, 260 corroborados por dos ediciones | **Lean** + Lectura |
| [004](Casos/004-la-no-edicion.md) | El texto vigente se **deriva** de la cadena de ediciones; la reforma rechazada de 2007 ocupa un lugar en ella | **Lean** + Lectura |

---

## Licencia

Código y codificaciones: MIT (ver [`LICENSE`](LICENSE)).

Los textos constitucionales reproducidos en `fuentes/` son documentos oficiales
de la República Bolivariana de Venezuela publicados en *Gaceta Oficial*, y se
incluyen con su cita de origen con fines de verificación.
