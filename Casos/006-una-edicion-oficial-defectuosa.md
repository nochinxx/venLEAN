# Caso 006 — Una edición oficial de la Constitución a la que le falta texto

| Campo | Valor |
|---|---|
| **Etiqueta** | **Lectura** — comprobable por cualquiera, reproducible con los comandos de abajo |
| Documento | `cebm-reproduccion.pdf` — CRBV con Enmienda Nº 1, servida por `cebm.gob.ve` |
| Origen | [`Analisis/revision-adversarial.md`](../Analisis/revision-adversarial.md), crítica encargada contra el propio proyecto |
| Fecha | 10-12-2026 |

---

## El hallazgo

Una reproducción de la Constitución publicada en un dominio oficial `.gob.ve`
**pierde al menos 1.561 caracteres de texto constitucional**, repartidos en al
menos **10 sitios**. Casi todos caen en saltos de página.

No es un error de extracción. **El texto no está impreso en el documento.**

### Lo más grave: el Artículo 49

El Art. 49 es el **debido proceso**. En esta edición, su numeral 3 se corta a
mitad de frase:

| | |
|---|---|
| **p. 13 termina en** | *"…determinado legalmente por un tribunal competente, independiente"* |
| **p. 14 empieza en** | *"4. Toda persona tiene derecho a ser juzgada por sus jueces naturales…"* |

Lo que falta entre una página y otra incluye **el derecho a intérprete** para
quien no hable castellano.

### Y el Artículo 33

El Art. 33 es la **nacionalidad** — el artículo más citado del texto, según el
[Caso 002](002-referencias-cruzadas.md). La p. 9 termina en *"…con residencia"*
y la p. 10 empieza en *"El tiempo de residencia…"*: falta el plazo de **diez
años**.

### Los demás

| Art. | Caracteres perdidos | Materia |
|---|---|---|
| 33 | 109 | nacionalidad — plazo de residencia |
| 49 | 142 | debido proceso — derecho a intérprete |
| 89 | 149 | derechos laborales — transacción y convenimiento |
| 156 | 92 | competencias del Poder Nacional |
| 178 | 323 | competencias del Municipio — numerales 4 y 5 completos |
| 187 | 87 | atribuciones de la Asamblea Nacional |
| 270 | 137 | Comité de Postulaciones Judiciales |
| 293 | 108 | Poder Electoral |
| Transitorias | 429 + 120 | dos pérdidas más, dentro de las Disposiciones Transitorias |

**Es una cota inferior.** De los 122 saltos de página del documento, 30 no
pudieron evaluarse.

## Cómo comprobarlo

```sh
grep -c "Quien no hable castellano"     fuentes/go-5908-2009/cebm-texto.md   # 0
grep -c "Quien no hable castellano"     fuentes/go-5908-2009/tsj-texto.md    # 1
grep -c "diez años inmediatamente"      fuentes/go-5908-2009/cebm-texto.md   # 0
```

Y directamente sobre la capa de texto del PDF, sin pasar por ninguna herramienta
de este proyecto:

```python
import pymupdf
d = pymupdf.open("fuentes/go-5908-2009/cebm-reproduccion.pdf")
any("Quien no hable castellano" in p.get_text() for p in d)   # False
```

Tres comprobaciones independientes descartan que sea un fallo de extracción:

1. `get_text()` de PyMuPDF, sin intermediarios, no lo encuentra en ninguna de
   las 123 páginas.
2. Las páginas afectadas tienen **0 imágenes, 0 XObjects y 0 dibujos**: es texto
   plano, no hay dónde esconder glifos.
3. Renderizadas a 170 dpi y miradas: **las líneas no están**.

## Qué cambió en el proyecto

**El texto base dejó de ser esta edición.** Hasta hoy, `VenLEAN/Const/Corpus.lean`
se generaba desde la reproducción de la CEBM — es decir, **el repositorio
publicaba el Art. 49 sin el derecho a intérprete**. Ahora la base es la edición
del TSJ, que no pierde texto, y los fragmentos están de vuelta.

La jerarquía de fuentes estaba invertida y hubo que darle la vuelta.

## Lo que esto dice del método

**El cotejo funcionó.** `clasificar.py` marcó los ocho artículos como
`SUSTANTIVA`, una categoría que su propia documentación define como *"difieren
las palabras — NO se puede codificar"*.

**Falló la capa de presentación.** El generador reasignaba `SUSTANTIVA` a un
constructor llamado `sinResolver`, cuya documentación decía *"el cotejo
automático no concluye; NO significa que difieran"*. El cotejo **sí** había
concluido. La etiqueta de abajo tapó el veredicto de la de arriba, y el proyecto
siguió adelante publicando 350 artículos como si estuvieran bien.

En un repositorio cuya única defensa es *"nuestras etiquetas no son
intercambiables"*, ese es el peor fallo posible. Está corregido —
`difiereSustantiva`, `ausente` y `sinResolver` son ahora tres constructores
distintos — y queda escrito aquí en vez de borrarse.

## Por qué importa fuera de este repositorio

Una persona que descargue la Constitución desde ese dominio oficial y lea el
Art. 49 **no verá el derecho a intérprete**, y no tendrá ningún motivo para
sospechar que falta: el texto truncado se lee como texto correcto. El corte del
Art. 156 cae justo en un guion de separación silábica (*"recaudación y control
corres-"*), que es la forma más invisible de perder una línea.

Nadie lo nota leyendo. Se nota **contrastando dos copias**, que es precisamente
lo que este proyecto existe para hacer, y lo que casi nadie hace con un texto
constitucional.

## Lo que este caso NO afirma

- **No** que la Constitución diga algo distinto de lo que se cree. Dice lo que
  dice la edición del TSJ, que coincide con la CEBM en todo salvo lo que a la
  CEBM le falta.
- **No** que haya intención de nadie. La firma del defecto —pérdidas en saltos
  de página, una de ellas a mitad de página— es la de un fallo de composición o
  de conversión, no la de una supresión deliberada. Nada en los datos sugiere
  otra cosa, y este proyecto no especula sobre intenciones.
- **No** que las demás ediciones estén limpias. Solo se han cotejado dos.
