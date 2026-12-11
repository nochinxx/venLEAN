# Registro de fuentes — Vía A (CRBV 1999 y cambios posteriores)

Estado al 10-12-2026. Este archivo responde a la pregunta que condiciona todo lo
demás: *¿existen textos autorizados, y se pueden citar?*

**Respuesta: sí, para la Vía A.** Toda edición al texto vigente es rastreable a un
número y fecha de *Gaceta Oficial*, y se obtuvo al menos un facsímil escaneado.
La formalización puede proceder.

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
| 4 | Asamblea Nacional Constituyente | 2017 | decretos constituyentes | No se promulgó constitución nueva |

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

### Paso 3: Enmienda Nº 1 — verificada contra facsímil de Gaceta

Se obtuvo un PDF escaneado que conserva el encabezado textual:

> **AÑO CXXXVI—MES V  Caracas, jueves 19 de febrero de 2009  N°5.908 Extraordinario**

Sancionada por la Asamblea Nacional el 14-01-2009, aprobada en referendo el
15-02-2009, promulgada el 19-02-2009.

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

Confirmado en el facsímil: ambas versiones de cada artículo modificado aparecen en
el mismo documento.

| | Cuerpo (texto de 1999) | Anexo (enmienda de 2009) |
|---|---|---|
| **Art. 230** | "El período presidencial es de seis años. El Presidente o Presidenta de la República puede ser reelegido o reelegida, **de inmediato y por una sola vez, para un nuevo período**." | "El período presidencial es de seis años. El Presidente o Presidenta de la República **puede ser reelegido o reelegida**." |

La supresión de *de inmediato y por una sola vez, para un nuevo período* es la
totalidad de la reelección presidencial indefinida: cinco palabras eliminadas.

**Por qué importa para el diseño:** quien lee el documento oficial tiene que
aplicar el reemplazo por su cuenta. Dos artículos con el mismo número coexisten en
una misma Gaceta, y solo la nota al pie indica cuál rige. Resolver eso es
mecánico, comprobable, y es exactamente la función de un motor de réplica — que es
el argumento más fuerte disponible a favor de construir la Vía A.

**Etiqueta: Lectura.** Que ambas cadenas estén en el facsímil es comprobable por
máquina y será **Lean** cuando se codifique. Que el anexo *derogue* el cuerpo es
una interpretación del Artículo 2 — segura, porque el Artículo 2 es explícito,
pero interpretación.

---

## Fuentes obtenidas

Primaria (facsímil):
- [G.O. 5.908 Extraordinario, 19-02-2009 — CRBV con Enmienda Nº 1](https://www.cebm.gob.ve/wp-content/uploads/2025/07/1.-CONSTITUCION-DE-VENEZUELA-2009.pdf) — Gaceta escaneada, encabezado íntegro, 357 encabezados de artículo, 108 pp. Extraída localmente a `fuentes/go-5908-2009/`.

Espejos oficiales (texto, sin encabezado de Gaceta — para contrastar, no para citar):
- [TSJ — Constitución](https://www.tsj.gob.ve/en/constitucion)
- [TSJ, Escuela Nacional de la Magistratura — CRBV PDF](https://enm.tsj.gob.ve/pluginfile.php/687/mod_folder/content/0/CONSTITUCI%C3%93N%20DE%20LA%20REP%C3%9ABLICA%20BOLIVARIANA%20DE%20VENEZUELA.pdf)
- [SAPI — CRBV con Exposición de Motivos y Enmienda Nº 1](https://sapi.gob.ve/wp-content/uploads/2020/11/CONSTITUCION.pdf)
- [MPPP — reimpresión "GO 5453 Ext."](https://www.mppp.gob.ve/wp-content/uploads/2023/07/01-CONSTITUCION-NACIONAL-Reimpresion.pdf)
- [FAOLEX — escaneo de Gaceta](https://faolex.fao.org/docs/pdf/ven127787.pdf)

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
3. Contrastar el texto extraído de 2009 contra una segunda copia independiente —
   el error de OCR/extracción es el riesgo real, y un byte equivocado en el texto
   base invalida toda afirmación posterior.
4. Confirmar si algún decreto constituyente de 2017 pretendió alterar texto
   constitucional. Registrado por ahora como "no se promulgó constitución nueva";
   **no verificado**.
