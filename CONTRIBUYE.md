# Cómo contribuir

Este proyecto necesita revisión externa más que necesita código. La parte que
ningún computador puede verificar es precisamente la que más importa: si la
codificación formal de un artículo es **fiel** al texto oficial.

No hace falta saber Lean para hacer la contribución más valiosa.

---

## Las cinco formas de ayudar, en orden de utilidad

### 1. Cuestionar una codificación *(la más valiosa)*

Tome un artículo de [`VenLEAN/Const/Corpus.lean`](VenLEAN/Const/Corpus.lean),
abra el texto oficial correspondiente en `fuentes/`, y compare. Si el texto
codificado dice algo que el artículo no dice — o deja de decir algo que el
artículo sí dice — eso es un error real.

Los artículos marcados `Cotejo.sinResolver` son los más probables: el cotejo
automático no concluyó sobre ellos. Los marcados `Cotejo.identico` están
corroborados por dos ediciones, pero eso no los hace infalibles: las dos podrían
compartir el mismo error.

Abra un *issue* con la etiqueta `codificación` e incluya:

- el número de artículo
- la cita textual del texto oficial, con su *Gaceta Oficial*
- qué dice la codificación
- por qué no coinciden

### 2. Cuestionar una etiqueta

Cada hallazgo está marcado **Lean** o **Lectura**:

| Etiqueta | Qué significa |
|---|---|
| **Lean** | El núcleo lo verificó. Normalmente: ambas citas están en el texto vigente, dada la cadena de ediciones replicada. |
| **Lectura** | Un humano lo interpretó así. Las citas están verificadas por máquina; la interpretación jurídica no. |

**Si algo está marcado Lean y en realidad depende de una interpretación, es un
error grave.** Es el peor error posible en este proyecto, porque contamina la
credibilidad de todo lo demás. Repórtelo con la etiqueta `etiqueta-incorrecta` y
se tratará con prioridad.

### 3. Cuestionar o mejorar una fuente

Si una cita de *Gaceta Oficial* no corresponde, o si existe un facsímil mejor que
el que está en `fuentes/`, abra un *issue* con la etiqueta `fuentes`.

Un facsímil es mejor que otro cuando conserva el encabezado de la Gaceta (año,
número, fecha), tiene mejor resolución, o proviene de un servidor oficial.

### 4. Aportar facsímiles faltantes

Los pendientes están al final de [`FUENTES.md`](FUENTES.md). El más importante:

- **G.O. 36.680 del 30-12-1999** — la publicación original de la Constitución,
  antes de la reimpresión de 2000. Sin ella, el *diff* entre el texto original y
  el reimpreso se puede afirmar pero no verificar.

---

## Reglas que no se negocian

**El texto no es la práctica.** Este proyecto mide lo que el documento dice. No
dice nada sobre si algún artículo se cumple o se respeta. Los aportes que
difuminen esa frontera no se aceptan, por bien intencionados que sean.

**No se exagera una etiqueta.** Ante la duda entre **Lean** y **Lectura**, se usa
**Lectura**. Siempre.

**Toda afirmación sobre el texto vigente cita su Gaceta.** Número y fecha. Un
texto de origen poco claro contamina todo lo que se construya encima.

---

## Ambiente de desarrollo

```sh
curl https://elan.lean-lang.org/elan-init.sh -sSf | sh
source $HOME/.elan/env
lake build
```

`elan` es el gestor de versiones de Lean; lee el archivo `lean-toolchain` y usa
exactamente la versión fijada allí. No cambie esa versión en un *pull request*
salvo que el objetivo del *PR* sea justamente actualizarla: una verificación solo
es reproducible si se puede ejecutar el mismo núcleo.

**Sin dependencias, y en particular sin mathlib.** Codificar un texto
constitucional no necesita la biblioteca de matemáticas, y añadirla costaría
varios GB de descarga y compilación sin aportar nada. Si un *PR* agrega una
dependencia, tiene que justificar por qué el trabajo es imposible sin ella.

CI ejecuta `lake build` en cada *push* y cada *pull request*. Un *PR* que no
compila no se revisa hasta que compile.

---

## Idioma

El repositorio está en español porque su público es venezolano. Los *issues* y
*pull requests* en español son preferibles, pero no se rechaza nada por estar en
inglés.
