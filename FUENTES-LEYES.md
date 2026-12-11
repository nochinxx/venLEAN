# Registro de fuentes — leyes ordinarias

Reconocimiento del 11-12-2026. Extiende el proyecto de la Constitución a los
códigos. **Todavía no se ha codificado ninguna ley**: esto es sólo el registro
de qué existe y con qué calidad de procedencia.

Mismo criterio que [`FUENTES.md`](FUENTES.md): una transcripción **no** es un
facsímil, y toda afirmación sobre un texto vigente cita su Gaceta.

---

## El hallazgo que cambia la comparación con la Constitución

**Las leyes ordinarias venezolanas están consolidadas por mandato legal.** El
Art. 5 de la **Ley de Publicaciones Oficiales** (G.O. 20.546, 22-07-1941)
ordena:

> *"La Ley que sufra una reforma parcial deberá publicarse íntegramente con las
> modificaciones que hubiere sufrido, las cuales se insertarán en su texto
> suprimiendo los artículos reformados de manera de conservar su unidad."*

Es decir: primero la ley de reforma, después **un solo texto corrido**. Lo
contrario de lo que ordenó el Art. 2 de la Enmienda Nº 1 para la Constitución.

Esa ley fue **derogada** por una nueva Ley de Publicaciones Oficiales
(G.O. 6.688 Ext., 25-02-2022), que **conserva la regla de consolidación** y
añade una prohibición de alterar la edición original.

> **Consecuencia para el proyecto.** La no-consolidación de la Constitución deja
> de ser una rareza aislada y pasa a ser una **excepción documentada**: el resto
> del ordenamiento se publica al revés, y por obligación legal. Eso refuerza el
> hallazgo del [Caso 001](Casos/001-reeleccion-indefinida.md) en vez de
> debilitarlo.

---

## Los códigos y su procedencia

| Código | Vigente desde | Gaceta Oficial | Arts. | Calidad de la fuente |
|---|---|---|---|---|
| **Código Penal** | 2005 | **5.768 Ext., 13-04-2005** (reimpresión de 5.763 Ext., 16-03-2005) | 546 | ✅ **Facsímil** — escaneo 200 dpi, ambas Gacetas |
| **LOTTT** | 2012 | **6.076 Ext., 07-05-2012** | 554 | ✅ **Facsímil** |
| **COPP** | 2021 | **6.644 Ext., 17-09-2021** | 518 | ◻ Gaceta oficial **nativa digital** |
| **Cód. Org. Tributario** | 2020 | **6.507 Ext., 29-01-2020** | 352 | ◻ Gaceta oficial nativa digital |
| **Cód. Org. Justicia Militar** | **2021**, no 1998 | **6.646 Ext., 17-09-2021** | 593 | ◻ Gaceta oficial nativa digital |
| **Código Civil** | 1982 | **2.990 Ext., 26-07-1982** | 1.995 | ⚠ Sólo transcripción |
| **Código de Comercio** | 1955 | **475 Ext., 21-12-1955** (reimpresión de 472 Ext.) | 1.120 | ⚠ Sólo transcripción |
| **LOPA** | 1981 | **2.818 Ext., 01-07-1981** | 108 | ⚠ Sólo transcripción — la peor documentada |

## El vacío no es por código, es por década

| Banda | Facsímiles |
|---|---|
| 1821–1922 | ✅ CIDEP, *Recopilación de Leyes y Decretos*, 45 tomos |
| **1923–1998** | ❌ **Prácticamente nada** |
| 1999–2012 | ✅ archivo de URBE |
| 2010–2026 | ✅ portal oficial, PDF nativos |

**Cuatro de los ocho códigos vigentes** —Civil 1982, Comercio 1955, LOPA 1981,
COJM 1998— caen justo en la banda sin archivo. No es cuestión de esfuerzo.

## Archivos localizados

- **`http://www.gacetaoficial.gob.ve/`** — portal oficial de la Imprenta
  Nacional. **Sólo HTTP**, con `www`. Cobertura 2010-2026. Ruta por número y
  búsqueda avanzada; enlaza el PDF oficial.
- **`https://virtual.urbe.edu/gacetas/`** — directorio abierto con **3.514
  Gacetas escaneadas**, `NNNNN.pdf`. Denso ≈1999-2019.
- **CIDEP** — ya usado para el corpus histórico.

⚠ **La colección de Wikimedia Commons es un espejo de URBE**, no una fuente
independiente: `05768.pdf` pesa exactamente lo mismo en ambos. Es la misma
trampa que SAPI/TSJ, ya registrada en `FUENTES.md`. **Contarlas como dos
fuentes inflaría la confianza sin base.**

### Lo que NO está

Se probó el archivo de URBE para las tres Gacetas que el proyecto más necesita:

| Gaceta | Resultado |
|---|---|
| **5.908** (Enmienda 2009) | 404 |
| **5.453** (reimpresión 2000) | 404 |
| **36.680** (original 1999) | 404 |

**No es un patrón.** Se mapeó la vecindad antes de decir nada: en el entorno de
la 5.908 faltan también la 5.900, 5.901, 5.903, 5.904 y de la 5.909 a la 5.915;
y de la 5.448 a la 5.457 **no hay ninguna**. El archivo es **incompleto**, no
selectivo. Los issues #1 y #5 siguen abiertos.

---

## El mejor primer objetivo: la reimpresión del Código Penal

El *Aviso Oficial* de la G.O. 5.768 declara que la reimpresión se ordenó por
*"discrepancias en las remisiones a otros artículos"* y **enumera 73 artículos**
afectados.

**Las dos Gacetas existen como facsímil y las dos traen el código completo.** Así
que esta proposición es comprobable:

> El *diff* entre la G.O. 5.763 y la G.O. 5.768 toca **exactamente** los 73
> artículos que el Aviso enumera.

Es la misma especie que el *diff* 36.680 → 5.453 que la Constitución no permite
verificar por falta de facsímil — **salvo que aquí los dos facsímiles están
disponibles.**

⚠ **Riesgo:** los escaneos no tienen capa de texto. Hace falta OCR, y la calidad
del OCR es todo el riesgo. Este proyecto ya demostró lo que pasa cuando se
confía en una extracción sin cotejar.

## Un hallazgo que exige motor de réplica

El Art. 21 de la G.O. 6.644 (COPP 2021) ordena, además de las reformas:

> *"…aplíquese el lenguaje de género en los artículos que corresponda,
> agréguese epígrafes a los artículos que no lo tengan, y corríjase la
> numeración…"*

Es decir: **el texto vigente contiene cambios en artículos que ninguna reforma
tocó.** Una réplica que aplique sólo las modificaciones enumeradas **no
reproduce el texto en vigor**. La diferencia es una instrucción editorial del
ejecutivo, no un acto legislativo — y es mecánicamente comprobable.

## Una referencia rota en la propia Gaceta

La G.O. 6.644 cita *"Nº 37.002 de fecha 25 de agosto de 2000"*. La G.O. 37.002
es del 28-07-2000; la reforma del COPP está en la **37.022**, del 25-08-2000.
Transposición de dígitos **en la Gaceta oficial**, no en una transcripción.

## Y un texto oficial equivocado

El Ministerio de Defensa publica como Código de Justicia Militar el texto de
**1998**, no el de 2021. La reforma de 2021 tenía como objeto central prohibir
el juzgamiento de civiles por tribunales militares.

---

## Pendientes antes de codificar cualquier ley

1. **Decidir alcance.** Ocho códigos son ~5.000 artículos, catorce veces la
   Constitución. El proyecto no ha demostrado que su método escale ahí.
2. **OCR de las dos Gacetas del Código Penal**, y cotejo contra transcripciones.
3. **Derogaciones externas.** Ningún texto disponible está consolidado frente a
   ellas: el Art. 1.989 del Código Civil fue **anulado por sentencia**
   (G.O. 4.738, 23-06-1994) y ninguna transcripción lo refleja. Del Código
   Penal, la Sala Constitucional ha anulado varios artículos sin que se ordenara
   reimpresión. **No existe documento publicado que diga qué Código Penal rige.**
4. **Permiso de redistribución.** La Ley de Publicaciones Oficiales de 2022
   prohíbe alterar la edición original. Hay que decidir qué se versiona.
