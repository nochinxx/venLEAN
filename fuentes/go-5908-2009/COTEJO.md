# Cotejo del texto de 2009 contra copias independientes

Ejecutado el 10-12-2026. Responde al issue #2.

Herramienta: [`herramientas/cotejar.py`](../../herramientas/cotejar.py).
Salida literal: [`cotejo-informe.txt`](cotejo-informe.txt).

Artículos contrastados: **160, 162, 174, 192 y 230**, en sus **dos apariciones**
(cuerpo de 1999 y anexo de 2009).

---

## Resumen

| Pregunta | Respuesta |
|---|---|
| ¿El texto base está corroborado? | **En sustancia sí, byte a byte no.** |
| ¿Se puede codificar el Art. 230? | **Sí**, su texto operativo coincide en las dos reproducciones. |
| ¿Se puede afirmar un texto vigente byte a byte? | **No todavía.** Las reproducciones difieren en mayúsculas. |
| ¿Existe un facsímil de la Gaceta? | **No.** Ni de la 5.908 ni de la 36.680. |

---

## Fuentes cotejadas y su valor real

| Fuente | Veredicto |
|---|---|
| `cebm-reproduccion.pdf` | Texto base. Reproducción tipográfica, no facsímil. |
| `tsj-edicion.pdf` | **Útil.** Edición distinta, composición distinta, MD5 distinto. |
| `sapi.gob.ve` | **Inútil.** Byte a byte idéntico al del TSJ (MD5 `2061c4e5…`). |
| FAOLEX `ven127787.pdf` | **Inútil.** OCR degradado. |
| Wikisource (1999) | **Útil como tercera señal**, no como autoridad. Tiene errores. |

### Por qué FAOLEX quedó descartada

Su capa de texto es OCR de mala calidad. Errores observados: `rn`→`m`,
`ñ`→`ft`, `co`→`CQ`, `od`→`OO`, `1`→`I`. Además pierde tildes de forma masiva
(`Articulo` 220 veces frente a `Artículo` 50). No sirve como evidencia de nada.

### Por qué dos "espejos oficiales" son uno solo

Los PDF de `sapi.gob.ve` y de `enm.tsj.gob.ve` tienen el **mismo MD5**. Es el
mismo archivo servido desde dos dominios oficiales. Contarlos como dos fuentes
independientes habría inflado la confianza sin ninguna base. En
[`FUENTES.md`](../../FUENTES.md) la lista de "espejos oficiales" ya no implica
independencia.

---

## Hallazgo 1 — El Art. 230 queda corroborado ✅

Las dos reproducciones coinciden **exactamente** (tras normalizar espacios y
énfasis) en ambas apariciones:

| | Texto |
|---|---|
| **Cuerpo (1999)** | El período presidencial es de seis años. El Presidente o Presidenta de la República puede ser reelegido o reelegida, de inmediato y por una sola vez, para un nuevo período. |
| **Anexo (2009)** | El período presidencial es de seis años. El Presidente o Presidenta de la República puede ser reelegido o reelegida. |

116 caracteres en el anexo, en ambas. La supresión de *de inmediato y por una
sola vez, para un nuevo período* está confirmada por dos ediciones distintas.

**Etiqueta: Lectura**, por ahora. Pasará a **Lean** cuando se codifique y el
núcleo verifique la relación entre ambas cadenas.

## Hallazgo 2 — La nota al pie del Artículo 2 existe y se cumple ✅

Tras el texto de 1999 de cada artículo enmendado, ambas reproducciones imprimen
literalmente `(Ver Enmienda N° 1 de fecha 15 de febrero de 2009)`.

Esto confirma mecánicamente que el documento **ejecuta** la instrucción del
Artículo 2 de la Enmienda. El hallazgo estructural del proyecto deja de apoyarse
solo en leer el Artículo 2: ahora se observa su efecto en el documento.

## Hallazgo 3 — Las dos reproducciones NO coinciden en mayúsculas ⚠

En el **anexo** (texto de la enmienda), las ediciones difieren de forma
sistemática:

| | cebm | TSJ | Wikisource |
|---|---|---|---|
| Art. 160 | cada **E**stado, un **G**obernador o **G**obernadora | cada **e**stado, un **g**obernador o **g**obernadora | un **g**obernador o **g**obernadora |
| Art. 162 | los **M**unicipios | los **m**unicipios | — |
| Art. 174 | del **M**unicipio, al **A**lcalde | del **m**unicipio, al **a**lcalde | — |

**En el cuerpo de 1999 las tres coinciden en mayúscula** (`Estado`,
`Gobernador`). La divergencia aparece **solo en el anexo**.

Verificado **visualmente** abriendo las páginas de ambos PDF, no por extracción:
la cebm (p. 106) imprime `Estado`/`Gobernador`; la del TSJ (p. 368) imprime
`estado`/`gobernador`. La extracción de texto era fiel en los dos casos — la
diferencia está en los documentos, no en la herramienta.

**Dos fuentes contra una**, y la que queda sola es el texto base de este
proyecto.

**Consecuencia:** no se puede afirmar un texto vigente byte a byte para los
artículos enmendados mientras no haya un facsímil que dirima. La sustancia no
está en duda; la forma exacta sí.

## Hallazgo 4 — Wikisource tiene errores de transcripción reales ⚠

Útil precisamente por ser transcripción humana: falla distinto que un extractor
de PDF. Diferencias contra **ambas** reproducciones oficiales:

| Artículo | Oficial | Wikisource |
|---|---|---|
| 230 (anexo) | puede ser reelegido **o reelegida**. | puede ser reelegido. |
| 160 (anexo) | mayor de **veinticinco** años | mayor de **25** años |
| 162 | que **establezcan** esta Constitución | que **atribuya** esta Constitución |
| 162 | población del Estado y **de** los Municipios | población del Estado y **a** los Municipios |
| 162 | legisladores **o** legisladoras | legisladores **y** legisladoras |
| 174 | El gobierno y **la** administración | El gobierno y administración |

La primera es la más grave: **omite la forma femenina en el artículo de la
reelección indefinida**, justo el que más se cita del texto.

**No usar Wikisource como fuente de texto.** Sirve como tercera señal para
detectar discrepancias, nada más.

---

## Qué cambia en el proyecto

1. **Se corrigió un sobreclaim propio.** Este repositorio llamó "facsímil" a una
   reproducción tipográfica. Corregido en `PROCEDENCIA.md` y `FUENTES.md`.
2. **La lista de espejos ya no implica independencia** — dos de ellos eran el
   mismo archivo.
3. **El Art. 230 puede codificarse**; los otros cuatro quedan a la espera de que
   se dirima la cuestión de mayúsculas.
4. **Falta un facsímil de la 5.908**, no solo de la 36.680. Issue nuevo.

---

## Segunda pasada — los 350 artículos (10-12-2026)

Tras el cotejo de los cinco artículos enmendados se corrió el contraste completo
sobre **todo el cuerpo**, con `herramientas/clasificar.py`, que ordena las
diferencias por gravedad en vez de limitarse a "igual / distinto".

| Categoría | Artículos | Qué significa |
|---|---|---|
| **IDÉNTICO** | **259** | Coinciden tras normalizar espacios y énfasis |
| MAYÚSCULAS | 39 | Solo difiere el uso de mayúsculas |
| PUNTUACIÓN | 2 | Solo difiere puntuación |
| TIPOGRAFÍA | 1 | Solo signos (`º`/`°`) |
| TILDES | 1 | Solo tildes |
| **Sin resolver** | **47** | El cotejo automático no concluye |
| Ausente | 1 | El Art. 284, que la edición del TSJ imprime como «384» — ver [Caso 007](../../Casos/007-la-otra-edicion-tambien-falla.md) |

**259 de 350 artículos coinciden exactamente entre las dos ediciones.**

### Sobre los 47 "sin resolver"

⚠ **No son 47 artículos que difieran en su texto.** Son 47 que la comparación
automática no resuelve. Las revisiones manuales hechas resultaron artefactos:

- el **último artículo absorbe el pie del documento** (firmas, disposiciones,
  índice), así que su longitud difiere sin que difiera el artículo;
- las **Disposiciones Transitorias** se le pegan al Art. 350;
- la extracción a dos columnas del TSJ une encabezados en una sola línea.

Ejemplo comprobado: el **Art. 2** aparecía como "sustantiva". Su cuerpo es
idéntico (363 caracteres en ambas); la discrepancia estaba en el *Artículo 2 de
la Enmienda*, cuyo texto arrastra el cierre del documento (2.988 frente a 11.501
caracteres).

**Por eso se publica como "sin resolver" y no como "difieren".** La diferencia
entre esas dos palabras es la diferencia entre un dato y una acusación.

### La herramienta estaba mal, y se arregló

La primera ejecución dio **113 artículos con diferencias sustantivas**. Falso.
Dos errores propios:

1. El patrón de encabezado **no exigía negrita**. Una referencia en prosa
   —`...del artículo 1º del Estatuto de Funcionamiento...`— pasaba por
   encabezado y **se tragaba 42.751 caracteres**.
2. Marcadores `###` de Markdown y un punto suelto se colaban en el cuerpo.

Corregido: 113 → 47, y los revisados resultaron artefactos. El `Art. 230` siguió
dando idéntico antes y después del arreglo, así que el Caso 001 no se vio
afectado.

Esto queda escrito porque **es el riesgo del proyecto hecho visible**: una
expresión regular mal puesta produce cifras con aspecto de hallazgo.

---

## Lo que este cotejo NO demuestra

- No demuestra que el texto base sea el de la Gaceta impresa. Solo que dos
  reproducciones oficiales coinciden en sustancia.
- No dice nada sobre la validez jurídica de nada.
- No dice nada sobre si algún artículo se cumple.
