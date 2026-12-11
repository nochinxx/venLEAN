/-
# Artículo 230 — período presidencial y reelección

Primer artículo formalizado del proyecto.

## Por qué este artículo y no otro

Es el único de los cinco enmendados cuyo texto está **corroborado por dos
ediciones oficiales distintas**, carácter por carácter, en sus dos apariciones.
Ver `fuentes/go-5908-2009/COTEJO.md`.

Los otros cuatro (160, 162, 174, 192) **no** se codifican todavía: las dos
ediciones disponibles discrepan en el uso de mayúsculas y no hay facsímil que
dirima (issue #5).

## Fuente

G.O. 5.908 Extraordinario del 19-02-2009, que publica la Constitución de 1999
con la Enmienda Nº 1 anexa. Cotejado entre:

  - `fuentes/go-5908-2009/cebm-reproduccion.pdf`  (MD5 bb3651ed…)
  - `fuentes/go-5908-2009/tsj-edicion.pdf`        (MD5 2061c4e5…)

Ambas reproducciones son tipográficas. **No se posee un facsímil de la Gaceta
impresa** (issue #5). Las cadenas de abajo son idénticas en las dos.

## Qué verifica el núcleo y qué no

El núcleo verifica **solo** las descomposiciones de cadenas de más abajo: que el
texto de 1999 se compone de un prefijo, un fragmento suprimido y un sufijo, y
que el de 2009 es ese mismo prefijo seguido del mismo sufijo.

El núcleo **no** verifica, y no puede verificar:

  - que estas cadenas sean efectivamente el Artículo 230  →  **Lectura**
  - que el anexo de 2009 derogue el cuerpo de 1999        →  **Lectura**
  - que el artículo se cumpla en la práctica              →  fuera de alcance
-/

namespace VenLEAN.Const.Art230

/-- Parte común a ambas redacciones, antes del punto final. -/
def prefijo : String :=
  "El período presidencial es de seis años. El Presidente o Presidenta de la \
República puede ser reelegido o reelegida"

/-- Lo que la Enmienda Nº 1 suprimió. Cinco palabras y una coma. -/
def suprimido : String :=
  ", de inmediato y por una sola vez, para un nuevo período"

/-- El punto final, común a ambas redacciones. -/
def sufijo : String := "."

/-- Redacción de 1999, tal como aparece en el **cuerpo** del documento. -/
def texto1999 : String :=
  "El período presidencial es de seis años. El Presidente o Presidenta de la \
República puede ser reelegido o reelegida, de inmediato y por una sola vez, \
para un nuevo período."

/-- Redacción de 2009, tal como aparece en el **anexo** (Enmienda Nº 1). -/
def texto2009 : String :=
  "El período presidencial es de seis años. El Presidente o Presidenta de la \
República puede ser reelegido o reelegida."

/-!
## Enunciados verificados por el núcleo

Etiqueta: **Lean**. Son comprobaciones de cadenas, no de derecho.

`maxRecDepth` se sube porque el núcleo reduce la concatenación de cadenas
carácter por carácter, y estas pasan de 170. Subir el límite **no debilita** la
verificación: el núcleo hace el mismo trabajo, solo se le permite hacerlo. Se
evita `native_decide` a propósito — delegaría la comprobación al compilador y
añadiría una suposición de confianza que este proyecto no puede permitirse.
-/

set_option maxRecDepth 8000

/-- El texto de 1999 se descompone en prefijo + suprimido + sufijo. -/
theorem descomposicion_1999 : texto1999 = prefijo ++ suprimido ++ sufijo := by
  rfl

/-- El texto de 2009 es el mismo prefijo seguido del mismo sufijo. -/
theorem descomposicion_2009 : texto2009 = prefijo ++ sufijo := by
  rfl

/-- La enmienda **sí** cambió el artículo: las dos redacciones difieren. -/
theorem la_enmienda_cambia_el_texto : texto1999 ≠ texto2009 := by
  intro h
  simp [texto1999, texto2009] at h

/--
**La medida exacta de lo suprimido: 56 caracteres.**

Este enunciado existe por una razón concreta. El proyecto afirmó durante un
tiempo que la enmienda quitó "cinco palabras", y lo repitió en seis archivos
incluido el título de un Caso. Eran **once**. El error se propagó porque era
prosa: nadie lo comprobaba al escribirlo.

Ahora el recuento es un teorema. Si alguien vuelve a cambiar la cifra en la
prosa sin cambiar el texto, el núcleo no lo detecta — pero si cambia la cadena,
esto rompe. Ver `Analisis/README.md`, fe de erratas.
-/
theorem longitud_de_lo_suprimido : suprimido.length = 56 := by
  rfl

/-- Lo suprimido no es vacío: hubo una supresión real. -/
theorem hubo_supresion : suprimido ≠ "" := by
  intro h
  simp [suprimido] at h

/-!
## Lo que esto significa, en castellano

Tomadas juntas, `descomposicion_1999` y `descomposicion_2009` dicen que la
Enmienda Nº 1 modificó el Artículo 230 **únicamente** suprimiendo la cadena
`suprimido`. No reescribió el artículo: le quitó **11 palabras, 56 caracteres**.

La reelección presidencial indefinida es, textualmente, esa supresión.

El período de seis años **no cambió**: está en `prefijo`, que es idéntico en
ambas redacciones — y eso también lo verifica el núcleo, porque es el mismo
identificador en los dos enunciados.
-/

/-!
## Base axiomática

`lake build` imprime de qué axiomas dependen estos enunciados. Debe salir **solo**
el trío estándar de Lean — `propext`, `Classical.choice`, `Quot.sound` — que es
la base de la matemática clásica ordinaria.

Lo que **no** debe aparecer nunca:

  - `sorryAx`            → habría una demostración admitida sin probar
  - `Lean.ofReduceBool`  → se habría delegado la comprobación al compilador
                            (`native_decide`) en vez de al núcleo

Si alguna vez aparece uno de esos dos, el enunciado **no** es grado **Lean** y la
etiqueta está mal puesta. Es comprobación, no adorno: déjela en su sitio.
-/

#print axioms descomposicion_1999
#print axioms descomposicion_2009
#print axioms la_enmienda_cambia_el_texto
#print axioms hubo_supresion
#print axioms longitud_de_lo_suprimido

end VenLEAN.Const.Art230
