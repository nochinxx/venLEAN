# Correcciones

Toda cifra publicada por este proyecto que haya cambiado, con su valor anterior,
su valor nuevo y el motivo.

Existe porque un proyecto cuyo argumento es la procedencia **no puede borrar sus
propios errores de procedencia**. Si las cifras cambian en silencio, el lector no
tiene forma de saber cuántas veces han cambiado ni por qué, y entonces la cifra
de hoy no vale más que la de ayer.

Idea tomada de `degrootruben/lean-dutch-law` (`CORRECTIONS.md`).

> **Las correcciones no se aplican retroactivamente a los documentos fechados.**
> Los ensayos de [`Analisis/`](Analisis/) y la revisión adversarial conservan las
> cifras que tenían cuando se escribieron. Reescribirlos haría parecer que el
> proyecto nunca se equivocó.

---

## 2026-12-10 — "facsímil" era falso

| | |
|---|---|
| **Decía** | "Se obtuvo un PDF escaneado que conserva el encabezado textual" |
| **Dice** | Dos **reproducciones tipográficas** oficiales. **No se posee ningún facsímil.** |
| **Motivo** | Al abrir la página 1 se ve que el cabezote de la *Gaceta Oficial* es una **imagen de mapa de bits pegada** sobre una página de texto digital compuesto. |
| **Cómo se detectó** | Abriendo las páginas en vez de confiar en la extracción de texto. |
| **Afectó a** | `FUENTES.md`, `PROCEDENCIA.md`, `README.md` |

El error más grave de los primeros días: afirmaba una cadena de custodia que no
existía. Un documento compuesto no es un facsímil, y la diferencia importa
exactamente aquí.

## 2026-12-10 — "cinco palabras" eran once

| | |
|---|---|
| **Decía** | La Enmienda de 2009 suprimió **"cinco palabras"** del Art. 230 |
| **Dice** | **11 palabras, 56 caracteres** |
| **Motivo** | La cifra se inventó al principio y se repitió sin comprobarla. |
| **Cómo se detectó** | El análisis matemático midió la distancia de edición: `, de inmediato y por una sola vez, para un nuevo período` |
| **Afectó a** | `README.md`, `FUENTES.md`, `Casos/001` **incluido su título**, `Articulo230.lean`, `Analisis/README.md` |

Se propagó a seis archivos porque era prosa: nadie la comprobaba al escribirla.
**Ahora el recuento es un teorema** (`longitud_de_lo_suprimido`), de modo que si
la cadena cambia, la compilación rompe.

## 2026-12-10 — el texto base estaba truncado, y era la peor de las dos ediciones

| | |
|---|---|
| **Decía** | Texto base: `cebm-reproduccion.pdf` |
| **Dice** | Texto base: `tsj-edicion.pdf` |
| **Motivo** | A la edición de la CEBM **le falta texto constitucional**: ≥1.561 caracteres en ≥10 sitios. El Art. 49 aparecía **sin el derecho a intérprete**. |
| **Cómo se detectó** | Una revisión adversarial encargada contra el propio proyecto. |
| **Afectó a** | `Corpus.lean` entero, `PROCEDENCIA.md`, `FUENTES.md`, `README.md` |

Hasta esa fecha **este repositorio publicaba el Art. 49 truncado**. Ver
[`Casos/006`](Casos/006-una-edicion-oficial-defectuosa.md) y el issue #6.

## 2026-12-10 — artículos corroborados: cuatro cambios en un día

| Cifra | Motivo del cambio |
|---|---|
| **260** | primera medición |
| **296** | se recortaron los encabezados de TÍTULO/Capítulo que se pegaban al final del artículo anterior — **33 de 38 veredictos "sólo mayúsculas" eran artefactos** |
| **301** | se aplicó el corte del pie de documento y se sacó la nota editorial `(Ver Enmienda…)` del campo `texto` |
| **310** | se deshizo el guionado de fin de línea **que la propia normalización fabricaba** |

Las cuatro subidas vinieron de **arreglar la herramienta, no el texto**. Es el
argumento más fuerte a favor de cotejar y el más incómodo sobre fiarse de una
sola extracción.

## 2026-12-10 — "113 artículos con diferencias sustantivas" era falso

| | |
|---|---|
| **Decía** | 113 artículos difieren sustantivamente entre las dos ediciones |
| **Dice** | 33 sin resolver, y las revisadas a mano resultaron artefactos |
| **Motivo** | El patrón de encabezado no exigía negrita, así que `...del artículo 1º del Estatuto de Funcionamiento...` —prosa corrida— pasaba por encabezado y **se tragaba 42.751 caracteres** hasta el siguiente. |

Nunca se publicó fuera del repositorio. Queda registrado porque es el riesgo del
proyecto hecho visible: **una expresión regular mal escrita produce cifras con
aspecto de hallazgo.** Si esas 113 se hubieran publicado como "las ediciones
oficiales difieren en un tercio del texto", habría sido una acusación grave
construida sobre un error propio.

## 2026-12-10 — `Cotejo.sinResolver` tapaba el veredicto de la herramienta

| | |
|---|---|
| **Decía** | Un solo constructor `sinResolver` para `SUSTANTIVA`, `AUSENTE` y `SIN_BASE`, documentado como *"el cotejo automático no concluye; NO significa que difieran"* |
| **Dice** | Tres constructores: `difiereSustantiva`, `ausente`, `sinResolver` |
| **Motivo** | El cotejo **sí** había concluido. La etiqueta de abajo tapaba el veredicto de la de arriba, y así se publicaron ocho artículos truncados como si estuvieran bien. |

En un proyecto cuya única defensa es que sus etiquetas no son intercambiables,
este fue el peor fallo posible.

## 2026-12-10 — dos teoremas sin poder refutatorio, borrados

| | |
|---|---|
| **Decía** | `hay_350_articulos : corpus.length = 350` y `corroborados_son_260 : corroborados.length = 260`, presentados como grado **Lean** |
| **Dice** | Borrados. Los recuentos se publican como **medidas**, no como teoremas. |
| **Motivo** | Los generaba el propio script **a partir del dato que verificaban**. Si la extracción hubiera dado 341 artículos, habría escrito `corpus.length = 341` y habría compilado igual. |

Eran tautologías con nombre variable. Sobrevive `numeracion_completa`, que sí
rompe si la extracción se salta o duplica un artículo.

## 2026-12-10 — "cobertura 17 de 17" era circular

| | |
|---|---|
| **Decía** | "El texto contiene 17 referencias. La herramienta encontró las 17. No se escapó ninguna." |
| **Dice** | Hay al menos **dos referencias más** que el patrón no puede ver |
| **Motivo** | Contar las ocurrencias del patrón X con el patrón X mide la coherencia de una expresión regular consigo misma. |

Las que faltaban: **Art. 205 → "el artículo anterior"**, posicional, la única
referencia del texto que una renumeración rompería en silencio; y "artículo uno",
escrito en palabras, en la Transitoria Decimoséptima.

---

## Cifras que **no** han cambiado

Para que la lista de arriba se lea con su contrapeso:

- **350 artículos**, numerados 1 a 350 sin huecos. Verificado por el núcleo desde
  el principio y en cada regeneración.
- **El texto del Art. 230**, cuerpo y anexo, idéntico en las dos ediciones en
  todas las mediciones, antes y después de cada arreglo de herramienta.
- **Cinco artículos enmendados** por la Enmienda Nº 1: 160, 162, 174, 192, 230.
- **SAPI y TSJ sirven el mismo archivo** (MD5 `2061c4e5…`), comprobado dos veces.
