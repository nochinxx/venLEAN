# Caso 007 — La otra edición oficial también falla: el Artículo 284 impreso como 384

| Campo | Valor |
|---|---|
| **Etiqueta** | **Lectura** — comprobable con los comandos de abajo |
| Documento | `tsj-edicion.pdf` — CRBV con Enmienda Nº 1, edición del Tribunal Supremo de Justicia |
| Origen | Hallazgo incidental del modelo nulo de [`Planes/smith-vfw/ANALISIS-ESTATUTO.md`](../Planes/smith-vfw/ANALISIS-ESTATUTO.md) |
| Fecha | 19-12-2026 |

---

## El hallazgo

En la edición del TSJ, el **Artículo 284** de la Constitución está impreso como
**«Artículo 384»**.

La página 154 del PDF muestra la secuencia:

> **Artículo 283.** La ley determinará lo relativo a la organización y
> funcionamiento de la Defensoría del Pueblo…
>
> *Sección tercera: del Ministerio Público*
>
> **Artículo 384.** El Ministerio Público estará bajo la dirección y
> responsabilidad del Fiscal o la Fiscal General de la República…
>
> **Artículo 285.** Son atribuciones del Ministerio Público…

**283 → 384 → 285.** El texto bajo el número equivocado es exactamente el del
Art. 284. La Constitución tiene 350 artículos: **el 384 no existe**.

## Cómo comprobarlo

```sh
grep -c "Artículo 384" fuentes/go-5908-2009/tsj-texto.md    # 1
grep -c "Artículo 384" fuentes/go-5908-2009/cebm-texto.md   # 0
grep -c "Artículo 284" fuentes/go-5908-2009/cebm-texto.md   # 1
```

Y sobre la capa de texto del PDF, sin pasar por ninguna herramienta de este
proyecto:

```python
import pymupdf
d = pymupdf.open("fuentes/go-5908-2009/tsj-edicion.pdf")
[p.number + 1 for p in d if "384" in p.get_text() and "Ministerio P" in p.get_text()]
# [154]
```

**Verificado visualmente** en la página 154. No es un artefacto de extracción:
está impreso así.

## Lo que explica

Desde la primera construcción del corpus, las estadísticas de este proyecto
arrastran un `AUSENTE = 1`, y el artículo ausente era siempre el **284**.

Se había registrado como un fallo de extracción —el patrón no encontraba el
encabezado— y como tal figuraba en `COTEJO.md` y en el constructor del corpus,
que toma ese artículo de la edición de respaldo.

**No era un fallo de extracción.** El encabezado no se encontraba porque **dice
otro número**. La herramienta funcionaba; el documento está mal.

## Lo que significa para el proyecto

**Ninguna de las dos ediciones oficiales cotejadas está limpia, y fallan de
formas distintas:**

| Edición | Defecto | Gravedad |
|---|---|---|
| **CEBM** | Pierde **≥1.561 caracteres** de texto constitucional en ≥10 saltos de página. El Art. 49 aparece sin el derecho a intérprete | Falta **contenido** |
| **TSJ** | Imprime el Art. 284 como «Artículo 384» | Falta un **número** |

El defecto de la CEBM es mucho más grave: perder el derecho a intérprete del
debido proceso no se nota leyendo. Un número equivocado entre dos correctos sí
se nota, y además no altera ni una palabra del texto normativo.

Pero la conclusión conjunta es la que importa: **el proyecto cotejó dos
ediciones oficiales de la Constitución y encontró un defecto en cada una.** No
hay ninguna razón para suponer que una tercera estaría limpia.

Y la edición del TSJ es, hoy, el **texto base de este repositorio** — se cambió
a ella precisamente porque la de la CEBM perdía texto (ver
[Caso 006](006-una-edicion-oficial-defectuosa.md)). Sigue siendo la mejor de las
dos: un número mal impreso es recuperable, un párrafo ausente no.

## De dónde salió

De un **modelo nulo**. El análisis del Estatuto propuesto en *Venezuela First
World* encontró dos artículos numerados 8, y para saber si eso era raro hubo que
correr el mismo detector sobre 27 textos constitucionales venezolanos de
control.

El control contestó la pregunta —**0 de 27 textos repiten un número de
artículo**— y de paso destapó este defecto en el texto vigente.

Es un argumento a favor del filtro 5 del método: **el documento de control no
sólo calibra el hallazgo, también se analiza solo.**

## Lo que este caso NO afirma

- **No** que el texto del Art. 284 sea incorrecto. Es correcto; lo que está mal
  es el número impreso encima.
- **No** que haya intención. Es un error de composición, la clase de cosa que
  ocurre al maquetar 350 artículos.
- **No** que las demás ediciones estén limpias ni que estén sucias. Sólo se han
  cotejado dos, y las dos tienen un defecto.
