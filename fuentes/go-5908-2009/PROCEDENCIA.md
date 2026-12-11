# G.O. 5.908 Extraordinario — 19 de febrero de 2009

Constitución de la República Bolivariana de Venezuela, con la Enmienda Nº 1.

> ## ⚠ No se posee un facsímil de esta Gaceta
>
> Lo que hay aquí son **dos reproducciones tipográficas** del texto, publicadas
> por organismos oficiales. **Ninguna es un escaneo de la Gaceta impresa.** Ambas
> son documentos compuestos digitalmente que reproducen el contenido — una de
> ellas incluso pega el cabezote de la *Gaceta Oficial* como **imagen de mapa de
> bits** sobre una página de texto digital.
>
> Esto se verificó abriendo las páginas, no confiando en la extracción de texto.
>
> **Las dos reproducciones no coinciden entre sí.** Ver [`COTEJO.md`](COTEJO.md).
>
> Una versión anterior de este archivo llamaba "facsímil" a `cebm-reproduccion.pdf`.
> **Era un error de este proyecto**, corregido el 10-12-2026. Un documento
> compuesto no es un facsímil, y la diferencia importa exactamente aquí.

## Identificación del instrumento

| Campo | Valor |
|---|---|
| *Gaceta Oficial* | **5.908 Extraordinario** |
| Fecha de publicación | 19-02-2009 |
| Cabezote reproducido | `AÑO CXXXVI—MES V  Caracas, jueves 19 de febrero de 2009  N°5.908 Extraordinario` |
| Órgano | Asamblea Nacional |
| Sancionada | 14-01-2009 |
| Aprobada en referendo | 15-02-2009 |
| Promulgada | 19-02-2009 |
| Artículos modificados | 160, 162, 174, 192, 230 |

## Archivos

> ## ⚠ La edición de la CEBM está defectuosa — no usarla como base
>
> Le **falta texto constitucional**: al menos 1.561 caracteres en 10 sitios,
> casi todos en saltos de página. El Art. 49 aparece **sin el derecho a
> intérprete**. Ver [`../../Casos/006-una-edicion-oficial-defectuosa.md`](../../Casos/006-una-edicion-oficial-defectuosa.md).
>
> **El texto base del proyecto es la edición del TSJ**, que no pierde texto.
> Hasta el 10-12-2026 era al revés, y el repositorio publicaba el Art. 49
> truncado.

| Archivo | Qué es | MD5 |
|---|---|---|
| `tsj-edicion.pdf` | **TEXTO BASE.** Edición en libro del TSJ, serif a dos páginas por hoja. 201 pp., 2,4 MB. No pierde texto. | `2061c4e5f79816b1c0ed96fe44c04ff0` |
| `cebm-reproduccion.pdf` | ⚠ **Defectuosa.** Reproducción tipográfica con el cabezote como imagen. 108 pp. De `cebm.gob.ve`. Se conserva como segunda copia y como evidencia del Caso 006. | `bb3651edcaae36e47087138de91a3921` |
| `tsj-texto.md` | Extracción del texto base. 4.390 líneas. | — |
| `cebm-texto.md` | Extracción de la edición defectuosa. 2.668 líneas. | — |
| `cotejo-informe.txt` | Salida literal de `herramientas/cotejar.py`. | — |

El PDF de `sapi.gob.ve` **no se incluye**: es byte a byte el mismo archivo que
`tsj-edicion.pdf` (mismo MD5). Dos "espejos oficiales" distintos sirven el mismo
artefacto, así que cotejarlos entre sí no aporta ninguna evidencia.

## Obtención

Descargados el 10-12-2026 de:

- <https://www.cebm.gob.ve/wp-content/uploads/2025/07/1.-CONSTITUCION-DE-VENEZUELA-2009.pdf>
- <https://enm.tsj.gob.ve/pluginfile.php/687/mod_folder/content/0/CONSTITUCI%C3%93N%20DE%20LA%20REP%C3%9ABLICA%20BOLIVARIANA%20DE%20VENEZUELA.pdf>

Extraídos con `pdf-to-md.py` (`pymupdf4llm`). Las figuras extraídas no se
versionan: son sellos, escudos y firmas, reproducibles desde los PDF.

## Estructura del documento — importante

Ninguna de las dos reproducciones incorpora la enmienda al cuerpo del texto. El
Artículo 2 de la propia Enmienda ordena lo contrario:

> **_Artículo 2._** Imprímase íntegramente la Constitución de la República
> Bolivariana de Venezuela, y publíquese a continuación de esta Constitución la
> Enmienda sancionada y anótese al pie de los artículos 160, 162, 174, 192 y 230
> del texto constitucional la referencia de número y fecha de esta Enmienda.

En consecuencia, cada artículo modificado aparece **dos veces**, y las dos
reproducciones **sí cumplen** la instrucción de la nota al pie: tras el texto de
1999 de cada artículo enmendado aparece literalmente
`(Ver Enmienda N° 1 de fecha 15 de febrero de 2009)`.

Ubicación en `cebm-texto.md`:

| Artículo | Cuerpo de 1999 | Anexo de 2009 |
|---|---|---|
| 160 | línea 807 | línea 2323 |
| 162 | línea 819 | línea 2327 |
| 174 | línea 923 | línea 2339 |
| 192 | línea 1113 | línea 2341 |
| 230 | línea 1277 | línea 2343 |

En el cuerpo aparecen como `**_Artículo N._**`; en el anexo, como
`**Artículo N.**`. La enmienda comienza en la línea 2319.

**Al codificar: el anexo rige sobre el cuerpo.** Eso es una **Lectura** del
Artículo 2, no un hecho verificado por máquina — aunque el Artículo 2 sea
explícito al respecto.
