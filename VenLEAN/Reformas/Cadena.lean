/-
# La cadena de ediciones al texto de 1999

Esto es lo que distingue al proyecto de una simple copia del texto: **cada
cambio al texto vigente se representa como un paso, con su fundamento legal**, y
la cadena se puede reproducir.

## Por qué una reforma rechazada ocupa un lugar en la cadena

La reforma de 2007 **no modificó nada**: fue rechazada en referendo. Un corpus
normal la omitiría. Aquí no.

"Lo que se propuso y se rechazó" es parte de la procedencia del texto vigente.
Un lector que pregunte "¿por qué el Art. 230 dice esto y no aquello?" merece ver
que hubo un intento anterior y que fracasó. Omitirlo deja la historia incompleta
de una forma que favorece a quien quiera contarla de otro modo.

Por eso `Edicion` tiene un campo `aplicada`, y la cadena contiene pasos que
**no** se aplicaron. Una no-edición es un dato, no un hueco.

## La asimetría de las citas

Una edición aplicada cita una *Gaceta Oficial*: número y fecha.
Una no-edición **no puede**: nunca se publicó como ley. Solo puede citar el
resultado electoral que la detuvo.

Eso obliga a que el tipo `Fundamento` tenga dos constructores distintos. No es
un detalle de diseño: es la forma del problema.
-/

import VenLEAN.Const.Articulo230

namespace VenLEAN.Reformas

/-- Fundamento legal de un paso de la cadena. -/
inductive Fundamento where
  /-- Publicado en *Gaceta Oficial*: número y fecha. -/
  | gaceta (numero : String) (fecha : String)
  /-- Sometido a referendo. `aprobado = false` es una no-edición. -/
  | referendo (fecha : String) (aprobado : Bool)
  deriving Repr

/-- Un paso de la cadena: un cambio al texto, aplicado o no. -/
structure Edicion where
  nombre : String
  anio : Nat
  fundamento : Fundamento
  /-- Artículos que el instrumento modifica o pretendía modificar. -/
  afecta : List Nat
  /-- `false` si el instrumento no llegó a modificar el texto. -/
  aplicada : Bool
  deriving Repr

/--
La cadena completa de intentos de modificar el texto de 1999, en orden
cronológico.
-/
def cadena : List Edicion :=
  [ { nombre := "Reforma constitucional"
    , anio := 2007
    , fundamento := .referendo "2007-12-02" false
    , afecta := []          -- no se detallan: no llegaron a tener efecto
    , aplicada := false }
  , { nombre := "Enmienda Nº 1"
    , anio := 2009
    , fundamento := .gaceta "5.908 Extraordinario" "2009-02-19"
    , afecta := [160, 162, 174, 192, 230]
    , aplicada := true } ]

/-- Pasos que efectivamente cambiaron el texto. -/
def aplicadas : List Edicion := cadena.filter (·.aplicada)

/-- Pasos registrados que **no** cambiaron el texto. -/
def noAplicadas : List Edicion := cadena.filter (fun e => !e.aplicada)

/--
Aplicar una supresión: el texto resultante es el prefijo seguido del sufijo.
La parte suprimida simplemente no aparece.
-/
def aplicarSupresion (prefijo _suprimido sufijo : String) : String :=
  prefijo ++ sufijo

/-!
## Enunciados verificados por el núcleo

Etiqueta: **Lean**, sobre la cadena tal como está codificada.
-/

/-- Solo **una** edición ha modificado el texto de 1999. -/
theorem una_sola_edicion_aplicada : aplicadas.length = 1 := by
  decide

/-- La reforma de 2007 está **registrada y no aplicada**. -/
theorem reforma_2007_registrada_sin_aplicar :
    cadena.any (fun e => e.anio == 2007 && !e.aplicada) = true := by
  decide

/-- La cadena conserva el intento fallido: tiene más pasos que ediciones. -/
theorem la_cadena_conserva_el_rechazo : cadena.length > aplicadas.length := by
  decide

/-- La única edición aplicada afecta a cinco artículos. -/
theorem la_enmienda_afecta_cinco :
    (aplicadas.map (fun e => e.afecta.length)) = [5] := by
  decide

/--
**Reproducción del Art. 230.** Aplicar la supresión de la Enmienda Nº 1 al texto
de 1999 produce exactamente el texto vigente.

Esto es la cadena funcionando: no se afirma el texto vigente, se **deriva** del
texto de 1999 más la edición.
-/
theorem replay_articulo_230 :
    aplicarSupresion Const.Art230.prefijo Const.Art230.suprimido
                     Const.Art230.sufijo = Const.Art230.texto2009 :=
  Const.Art230.descomposicion_2009.symm

/-!
## Qué NO está verificado

- Que la cadena esté **completa**. Que no exista un instrumento posterior que
  nadie registró aquí es una afirmación sobre el mundo, no sobre estos datos.
  En concreto, los decretos de la Constituyente de 2017 están **sin investigar**
  (issue #3).
- Que la reforma de 2007 fuera efectivamente rechazada. Eso se apoya en
  resultados del CNE según prensa — fuentes secundarias. Grado **Lectura**.
- Que el anexo de 2009 derogue el cuerpo de 1999. Lectura del Artículo 2 de la
  Enmienda.

La reproducción del Art. 230 **sí** es grado **Lean**: se deriva de las
descomposiciones de cadenas que el núcleo verificó en `Const/Articulo230.lean`.
-/

#print axioms una_sola_edicion_aplicada
#print axioms reforma_2007_registrada_sin_aplicar
#print axioms replay_articulo_230

end VenLEAN.Reformas
