# Registro de fuentes — Vía A (CRBV 1999 y cambios posteriores)

Estado al 10-12-2026. Este archivo responde a la pregunta que condiciona todo lo
demás: *¿existen textos autorizados, y se pueden citar?*

**Respuesta: parcialmente.** Toda edición al texto vigente es rastreable a un
número y fecha de *Gaceta Oficial*. Pero **no se posee ningún facsímil de Gaceta**
— ni de la 36.680 de 1999 ni de la 5.908 de 2009. Lo que hay son reproducciones
tipográficas oficiales, y **las dos de 2009 no coinciden entre sí** en el texto
de la enmienda (ver [`fuentes/go-5908-2009/COTEJO.md`](fuentes/go-5908-2009/COTEJO.md)).

La formalización puede proceder para el **Art. 230**, cuyo texto está corroborado
por dos ediciones distintas. Los otros cuatro artículos enmendados quedan a la
espera.

> ⚠ **Corrección del 10-12-2026.** Una versión anterior de este archivo decía que
> se había obtenido "un facsímil escaneado". **Era falso.** El documento es una
> reproducción compuesta digitalmente que pega el cabezote de la Gaceta como
> imagen. Se detectó abriendo las páginas en vez de confiar en la extracción de
> texto. Queda registrado aquí porque un proyecto cuyo argumento es la
> procedencia no puede borrar sus propios errores de procedencia.

Nada en este archivo es una interpretación jurídica. Registra qué documentos
existen y qué dicen de sí mismos.

---

## La cadena

| # | Hecho | Fecha | Instrumento | Estado |
|---|---|---|---|---|
| 0 | CRBV promulgada | 30-12-1999 | **G.O. 36.680** | Sustituida por la reimpresión siguiente |
| 1 | Reimpresión "por error del ente emisor" | 24-03-2000 | **G.O. 5.453 Extraordinario** | Texto base |
| 2 | Reforma constitucional propuesta | 02-12-2007 | — | **Rechazada en referendo — una no-edición** |
| 3 | Enmienda Nº 1 | 19-02-2009 | **G.O. 5.908 Extraordinario** | Vigente; modifica Arts. 160, 162, 174, 192 y 230 |
| 4 | Asamblea Nacional Constituyente | 2017-2020 | decretos constituyentes | No se promulgó constitución nueva. **Enumeración incompleta** |

### Paso 0→1: el texto base ya son dos documentos

El texto de 1999 se publicó en la G.O. 36.680 (30-12-1999) y luego fue
**reimpreso** en la G.O. 5.453 Extraordinario (24-03-2000) por error material del
ente emisor. Es decir: "la constitución original" no es un solo objeto. Cualquier
réplica a nivel de bytes debe declarar de cuál de los dos parte, y el *diff* entre
ambos es en sí mismo un objeto de procedencia que vale la pena registrar.

⚠ **Pendiente:** no se ha obtenido un facsímil de la propia G.O. 36.680. Hasta
tenerlo, el *diff* 1999→2000 no se puede calcular, solo afirmar. Se toma la
reimpresión de 2000 como texto base y el paso anterior queda marcado como **no
verificado**.

### Paso 2: la reforma rechazada

La reforma de 2007 fue rechazada en referendo (Bloque A ~50,70 % No; Bloque B
~51,05 % No; abstención ~44 %, según el primer boletín del CNE). Por lo tanto
**no tiene cita de Gaceta como ley** — y esa asimetría es justamente el punto: una
no-edición solo puede acreditarse con registros electorales, nunca con un número
de Gaceta. La réplica debe poder representar "propuesto y rechazado" como un paso
de primera clase, con un tipo de cita distinto al de todos los demás pasos.

Las fuentes aquí son secundarias (prensa, resultados del CNE según lo reportado).
Grado **Lectura**, no grado **Lean**.

### Paso 3: Enmienda Nº 1 — dos reproducciones, sin facsímil

Se obtuvieron **dos reproducciones tipográficas oficiales**, de `cebm.gob.ve` y
del TSJ. Ambas reproducen el cabezote:

> **AÑO CXXXVI—MES V  Caracas, jueves 19 de febrero de 2009  N°5.908 Extraordinario**

pero en la primera ese cabezote es una **imagen pegada** sobre una página de
texto digital. **Ninguna es un escaneo de la Gaceta impresa.**

Sancionada por la Asamblea Nacional el 14-01-2009, aprobada en referendo el
15-02-2009, promulgada el 19-02-2009.

**Las dos reproducciones difieren** en el uso de mayúsculas dentro del texto de
la enmienda (`Gobernador` frente a `gobernador`, `Municipio` frente a
`municipio`). El Art. 230 sí coincide exactamente en ambas. Detalle completo en
[`fuentes/go-5908-2009/COTEJO.md`](fuentes/go-5908-2009/COTEJO.md).

---

## El hallazgo estructural

**El texto vigente no es un documento continuo, y la Gaceta lo ordena
explícitamente.** El Artículo 2 de la Enmienda prescribe su propio formato de
publicación:

> **_Artículo 2._** Imprímase íntegramente la Constitución de la República
> Bolivariana de Venezuela, y publíquese a continuación de esta Constitución la
> Enmienda sancionada y anótese al pie de los artículos 160, 162, 174, 192 y 230
> del texto constitucional la referencia de número y fecha de esta Enmienda.

Entonces el documento oficial imprime el cuerpo de 1999 **sin modificar**, anexa
la enmienda a continuación, y agrega una nota al pie en los cinco artículos
afectados. La reforma deliberadamente **no** se incorpora al texto.

Confirmado en **ambas** reproducciones: las dos versiones de cada artículo
modificado aparecen en el mismo documento, y tras el texto de 1999 se imprime
literalmente la nota `(Ver Enmienda N° 1 de fecha 15 de febrero de 2009)` que el
Artículo 2 ordena.

| | Cuerpo (texto de 1999) | Anexo (enmienda de 2009) |
|---|---|---|
| **Art. 230** | "El período presidencial es de seis años. El Presidente o Presidenta de la República puede ser reelegido o reelegida, **de inmediato y por una sola vez, para un nuevo período**." | "El período presidencial es de seis años. El Presidente o Presidenta de la República **puede ser reelegido o reelegida**." |

La supresión de *de inmediato y por una sola vez, para un nuevo período* es la
totalidad de la reelección presidencial indefinida: **11 palabras y 56
caracteres** eliminados.

**Por qué importa para el diseño:** quien lee el documento oficial tiene que
aplicar el reemplazo por su cuenta. Dos artículos con el mismo número coexisten en
una misma Gaceta, y solo la nota al pie indica cuál rige. Resolver eso es
mecánico, comprobable, y es exactamente la función de un motor de réplica — que es
el argumento más fuerte disponible a favor de construir la Vía A.

**Etiqueta: Lectura.** Que ambas cadenas estén en el documento es comprobable por
máquina — y ya se comprobó, en dos ediciones distintas. Será **Lean** cuando se
codifique. Que el anexo *derogue* el cuerpo es
una interpretación del Artículo 2 — segura, porque el Artículo 2 es explícito,
pero interpretación.

---

## Fuentes obtenidas

Reproducciones oficiales del texto de 2009 (**no** facsímiles):
- [CEBM — CRBV con Enmienda Nº 1](https://www.cebm.gob.ve/wp-content/uploads/2025/07/1.-CONSTITUCION-DE-VENEZUELA-2009.pdf) — reproducción tipográfica con cabezote de Gaceta en imagen, 108 pp. En `fuentes/go-5908-2009/cebm-reproduccion.pdf`.
- [TSJ, Escuela Nacional de la Magistratura](https://enm.tsj.gob.ve/pluginfile.php/687/mod_folder/content/0/CONSTITUCI%C3%93N%20DE%20LA%20REP%C3%9ABLICA%20BOLIVARIANA%20DE%20VENEZUELA.pdf) — edición en libro, 201 pp. En `fuentes/go-5908-2009/tsj-edicion.pdf`.

⚠ **Estas dos no son independientes de forma ilimitada, y otras no lo son en
absoluto.** El PDF de SAPI tiene el **mismo MD5** que el del TSJ: es el mismo
archivo en dos dominios. El de FAOLEX es OCR degradado e inservible. Ver
[`COTEJO.md`](fuentes/go-5908-2009/COTEJO.md).

Otros espejos (texto, para contrastar, **no** para citar):
- [TSJ — Constitución](https://www.tsj.gob.ve/en/constitucion)
- [SAPI](https://sapi.gob.ve/wp-content/uploads/2020/11/CONSTITUCION.pdf) — **mismo archivo que el del TSJ** (MD5 idéntico). Sin valor para cotejar.
- [MPPP — reimpresión "GO 5453 Ext."](https://www.mppp.gob.ve/wp-content/uploads/2023/07/01-CONSTITUCION-NACIONAL-Reimpresion.pdf) — del texto de 2000; sin cotejar todavía.
- [FAOLEX](https://faolex.fao.org/docs/pdf/ven127787.pdf) — **OCR degradado, inservible** (`rn`→`m`, `ñ`→`ft`, tildes perdidas).
- [Wikisource (1999)](https://es.wikisource.org/wiki/Constituci%C3%B3n_de_la_Rep%C3%BAblica_Bolivariana_de_Venezuela_(1999)) — transcripción humana, 350 artículos sin huecos. **Tiene errores reales** (omite "o reelegida" en el Art. 230 del anexo). Útil como tercera señal, nunca como autoridad.

Secundarias:
- [ConstitutionNet — registro de la G.O. 5.453](https://constitutionnet.org/vl/item/constitucion-de-la-republic-de-venezuela-publicada-en-gaceta-oficial-extraordinaria-no-5453)
- [Acceso a la Justicia — CRBV](https://accesoalajusticia.org/constitucion-de-la-republica-bolivariana-de-venezuela/)
- [gacetaoficial.org — entrada de la 5.453](https://gacetaoficial.org/2000-03-24-gaceta-oficial-venezuela-5453)
- [Referéndum constitucional de 2007 (Wikipedia en español)](https://es.wikipedia.org/wiki/Refer%C3%A9ndum_constitucional_de_Venezuela_de_2007)
- [SciELO — análisis del referendo de 2007](https://ve.scielo.org/scielo.php?script=sci_arttext&pid=S1315-64112008000200011)

**Inalcanzable:** `asambleanacional.gob.ve` no resuelve por DNS desde aquí
(`ENOTFOUND`). Es el servidor más autorizado para el texto sancionado y debe
reintentarse desde otra red antes de considerar completo este registro.

---

## Pendientes antes de codificar cualquier artículo

1. Obtener un facsímil de la **G.O. 36.680** (30-12-1999) para que el paso 0→1 sea
   verificable.
2. Fijar el texto base: la reimpresión de 2000, con la 36.680 registrada como
   antecedente.
3. ~~Contrastar el texto extraído de 2009 contra una segunda copia
   independiente.~~ **Hecho el 10-12-2026** — ver
   [`COTEJO.md`](fuentes/go-5908-2009/COTEJO.md). Resultado: el Art. 230 queda
   corroborado; los otros cuatro artículos enmendados difieren en mayúsculas
   entre ediciones y quedan sin dirimir.
3b. **Obtener un facsímil de la G.O. 5.908** para dirimir esas mayúsculas. No se
   posee ninguno.
4. Confirmar si algún decreto constituyente de 2017 pretendió alterar texto
   constitucional. Registrado por ahora como "no se promulgó constitución nueva";
   **no verificado**.
