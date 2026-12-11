# Caso 003 — El cuerpo completo, con su procedencia incorporada

| Campo | Valor |
|---|---|
| **Etiqueta** | **Lean** (propiedades de los datos) + **Lectura** (que los datos sean el texto) |
| Alcance | Los 350 artículos del cuerpo de 1999 |
| Código | [`VenLEAN/Const/Corpus.lean`](../VenLEAN/Const/Corpus.lean) — **archivo generado** |
| Generador | [`herramientas/generar_corpus.py`](../herramientas/generar_corpus.py) |
| Fecha | 10-12-2026 |

---

## Qué hay

Los **350 artículos** del cuerpo de 1999, cada uno con su texto y con el
**veredicto de su cotejo** contra la segunda edición oficial:

```lean
structure Articulo where
  numero : Nat
  texto : String
  cotejo : Cotejo    -- identico | tipografia | mayusculas | tildes
                     -- | puntuacion | sinResolver
```

El dato carga su propia procedencia. Quien lea el corpus ve de inmediato qué
artículos están corroborados y cuáles no, sin tener que consultar otro archivo.

| Veredicto | Artículos |
|---|---|
| **`identico`** — corroborado por las dos ediciones | **260** |
| `mayusculas` — solo difiere el uso de mayúsculas | 38 |
| `tipografia` — solo signos (`º`/`°`) | 4 |
| `tildes` | 1 |
| `sinResolver` — el cotejo automático no concluye | 47 |

## Qué verificó el núcleo — grado **Lean**

```lean
theorem hay_350_articulos      : corpus.length = 350
theorem numeracion_completa    : numeros = List.range' 1 350
theorem corroborados_son_260   : corroborados.length = 260
```

**`numeracion_completa` es el que vale.** Dice que los números de artículo son
exactamente 1, 2, 3, …, 350 en orden: **sin huecos, sin repeticiones, sin
saltos**. Para un texto extraído de un PDF por medios automáticos, eso no era
obvio — un artículo perdido o duplicado en la extracción habría pasado
desapercibido en una revisión humana.

**Base axiomática: ninguna.** Los tres informan *"does not depend on any
axioms"*. Y compila en 320 ms.

## Qué NO verificó el núcleo — grado **Lectura**

Que estos textos sean los de la Constitución. El núcleo verifica propiedades de
**los datos que se le dieron**. Que esos datos correspondan al documento lo
estableció la cadena extracción → cotejo, que es falible y está documentada en
[`COTEJO.md`](../fuentes/go-5908-2009/COTEJO.md).

## Una comprobación que no se pudo hacer en Lean

"Ningún artículo tiene texto vacío" **no** está demostrado por el núcleo.
`decide` sobre 350 cadenas agota su presupuesto: se probó con `maxHeartbeats` a
2.000.000 y seguía sin terminar en 72 segundos.

La comprobación se hace en el generador, en Python. **Es por tanto Lectura, no
Lean**, y se deja constancia en el propio archivo en vez de disimularlo. Un
límite real de la herramienta no deja de existir por no escribirlo.

## Dos cifras distintas, y por qué

| Documento | Corroborados | Base de comparación |
|---|---|---|
| [`COTEJO.md`](../fuentes/go-5908-2009/COTEJO.md) | **259** | La **peor** de todas las apariciones de cada artículo, incluido el anexo de 2009 |
| `Corpus.lean` | **260** | Solo la **primera** aparición: el cuerpo de 1999 |

No es una contradicción: son dos preguntas distintas. El corpus codifica el
cuerpo de 1999, así que compara el cuerpo de 1999. `COTEJO.md` responde "¿hay
alguna discrepancia en algún sitio?", e incluye el anexo, donde está la
discrepancia de mayúsculas del [issue #5](https://github.com/nochinxx/venLEAN/issues/5).

Se explicita porque dos números parecidos sin base declarada es exactamente la
clase de detalle que destruye la confianza en un proyecto como este.

## Por qué el corpus se genera y no se escribe

`Corpus.lean` lo produce un script a partir del texto extraído. Nadie teclea
350 artículos a mano: la transcripción manual es justo el error que este
proyecto intenta detectar, y Wikisource ya demostró cómo se ve cuando sale mal
(omitió *"o reelegida"* en el Art. 230).

Regenerarlo es un comando, y el `diff` del resultado es revisable.
