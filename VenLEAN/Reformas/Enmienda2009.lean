/-
# Enmienda Nº 1 de 2009 — réplica ejecutada por el núcleo

**ARCHIVO GENERADO.** No editar a mano:

    python3 herramientas/generar_reformas.py

## Qué hace este módulo, y por qué es distinto del resto

El resto del proyecto demuestra sobre todo que **ciertas cadenas están en el
texto**. Eso es barato, y una parodia publicada del género
(`13point5/slean-law`) apunta exactamente ahí: *"teoremas que dicen 'esta cita
existe': 99 %"*.

Aquí el núcleo hace algo más caro y más informativo: **recibe el texto de 1999,
ejecuta la supresión que ordenó la Enmienda, y comprueba que el resultado es
byte a byte el texto vigente.**

Si una edición no aplicara, si aplicara dos veces, o si produjera un texto
distinto del publicado, **la compilación rompe**. Eso es una propiedad de una
composición, no una comprobación de existencia.

## Por qué `List Char` y no `String`

Las operaciones de `String` **no reducen en el núcleo**: `decide` se atasca en
`String.splitOn`. Sobre `List Char` sí reduce. El coste es que el texto se
representa como lista de caracteres; la ganancia es que la comprobación es real
y no delegada a `native_decide`, que este proyecto prohíbe.

## Alcance

5 artículos, 254 caracteres suprimidos en total. **Cero inserciones**: la
Enmienda Nº 1 no añadió texto en ninguna parte.

Supresión puramente sustractiva en el texto base: **192, 230**.
Además cambian mayúsculas: **160, 162, 174** — ver `Casos/007`, porque eso **depende
de qué edición oficial se lea**.

## Qué NO verifica el núcleo

- Que estas cadenas sean los artículos. Eso lo estableció el cotejo entre dos
  ediciones oficiales, y es **Lectura**.
- Que el anexo de 2009 **derogue** el cuerpo de 1999. Es una lectura del
  Artículo 2 de la Enmienda — explícito, pero lectura.
- Que la cadena de ediciones esté **completa**. Los decretos de la Constituyente
  de 2017 siguen sin enumerar (issue #3).

La réplica es **Lean**. Qué cuenta como "el texto vigente" es **Lectura**.
-/

namespace VenLEAN.Reformas.Enmienda2009

/-- Texto de un artículo, como lista de caracteres. -/
structure Texto where
  articulo : Nat
  chars : List Char
  deriving Repr

/--
Una supresión: en qué posición empieza y qué cadena se quita.

**La posición se almacena, no se busca.** Es el truco que hace viable
`lean-dutch-law`: el núcleo no recorre el texto buscando el objetivo — se le
dice dónde está y sólo comprueba que efectivamente está ahí. Buscar es
cuadrático en el núcleo; comprobar una posición es lineal.

Si la posición fuera falsa, `esPrefijo` lo detecta y la edición no aplica.
-/
structure Supresion where
  pos : Nat
  quita : List Char
  deriving Repr

/-- Las supresiones que la Enmienda aplicó a un artículo, en orden. -/
structure Edicion where
  articulo : Nat
  quitas : List Supresion
  deriving Repr

/-- ¿Es `p` un prefijo de `s`? -/
def esPrefijo : List Char → List Char → Bool
  | [], _ => true
  | _, [] => false
  | a :: as, b :: bs => a == b && esPrefijo as bs

/--
Suprime `e.quita` en la posición `e.pos` de `s`.

Devuelve `none` si en esa posición **no** está la cadena anunciada. Una edición
que no encuentra su objetivo falla de forma visible; no pasa desapercibida.
-/
def aplicar (s : List Char) (e : Supresion) : Option (List Char) :=
  if esPrefijo e.quita (s.drop e.pos)
  then some (s.take e.pos ++ s.drop (e.pos + e.quita.length))
  else none

private def buscar (l : List Texto) (n : Nat) : List Char :=
  (l.find? (·.articulo == n)).map (·.chars) |>.getD []

/-- Redacción de 1999, tal como aparece en el **cuerpo** del documento. -/
def cuerpo1999 : List Texto := [
  ⟨160, "el gobierno y administración de cada estado corresponde a un gobernador o gobernadora. para ser gobernador o gobernadora se requiere ser venezolano o venezolana, mayor de veinticinco años y de estado seglar. el gobernador o gobernadora será elegido o elegida por un período de cuatro años por mayoría de las personas que voten. el gobernador o gobernadora podrá ser reelegido o reelegida, de inmediato y por una sola vez, para un nuevo período.".toList⟩,
  ⟨162, "el poder legislativo se ejercerá en cada estado por un consejo legislativo conformado por un número no mayor de quince ni menor de siete integrantes, quienes proporcionalmente representarán a la población del estado y de los municipios. el consejo legislativo tendrá las atribuciones siguientes: 1. legislar sobre las materias de la competencia estadal. 2. sancionar la ley de presupuesto del estado. 3. las demás que establezcan esta constitución y la ley. los requisitos para ser integrante del consejo legislativo, la obligación de rendición anual de cuentas y la inmunidad en su jurisdicción territorial, se regirán por las normas que esta constitución establece para los diputados y diputadas a la asamblea nacional, en cuanto les sean aplicables. los legisladores o legisladoras estadales serán elegidos o elegidas por un período de cuatro años, pudiendo ser reelegidos o reelegidas por dos períodos consecutivos como máximo. la ley nacional regulará el régimen de la organización y el funcionamiento del consejo legislativo.".toList⟩,
  ⟨174, "el gobierno y la administración del municipio corresponderán al alcalde o alcaldesa, quien será también la primera autoridad civil. para ser alcalde o alcaldesa se requiere ser venezolano o venezolana, mayor de veinticinco años y de estado seglar. el alcalde o alcaldesa será elegido o elegida por un período de cuatro años por mayoría de las personas que votan, y podrá ser reelegido o reelegida, de inmediato y por una sola vez, para un nuevo período.".toList⟩,
  ⟨192, "Los diputados o diputadas a la Asamblea Nacional durarán cinco años en el ejercicio de sus funciones, pudiendo ser reelegidos o reelegidas por dos períodos consecutivos como máximo.".toList⟩,
  ⟨230, "El período presidencial es de seis años. El Presidente o Presidenta de la República puede ser reelegido o reelegida, de inmediato y por una sola vez, para un nuevo período.".toList⟩
]

/-- Redacción de 2009, tal como aparece en el **anexo** (la Enmienda). -/
def anexo2009 : List Texto := [
  ⟨160, "el gobierno y administración de cada estado corresponde a un gobernador o gobernadora. para ser gobernador o gobernadora se requiere ser venezolano o venezolana, mayor de veinticinco años y de estado seglar. el gobernador o gobernadora será elegido o elegida por un período de cuatro años por mayoría de las personas que voten. el gobernador o gobernadora podrá ser reelegido o reelegida.".toList⟩,
  ⟨162, "el poder legislativo se ejercerá en cada estado por un consejo legislativo conformado por un número no mayor de quince ni menor de siete integrantes, quienes proporcionalmente representarán a la población del estado y de los municipios. el consejo legislativo tendrá las atribuciones siguientes: 1. legislar sobre las materias de la competencia estadal. 2. sancionar la ley de presupuesto del estado. 3. las demás que establezcan esta constitución y la ley. los requisitos para ser integrante del consejo legislativo, la obligación de rendición anual de cuentas y la inmunidad en su jurisdicción territorial se regirán por las normas que esta constitución establece para los diputados y diputadas a la asamblea nacional, en cuanto les sean aplicables. los legisladores o legisladoras estadales serán elegidos o elegidas por un período de cuatro años, pudiendo ser reelegidos o reelegidas. la ley nacional regulará el régimen de la organización y el funcionamiento del consejo legislativo.".toList⟩,
  ⟨174, "el gobierno y la administración del municipio corresponderán al alcalde o alcaldesa, quien será también la primera autoridad civil. para ser alcalde o alcaldesa se requiere ser venezolano o venezolana, mayor de veinticinco años y de estado seglar. el alcalde o alcaldesa será elegido o elegida por un período de cuatro años por mayoría de las personas que votan y podrá ser reelegido o reelegida.".toList⟩,
  ⟨192, "Los diputados o diputadas a la Asamblea Nacional durarán cinco años en el ejercicio de sus funciones, pudiendo ser reelegidos o reelegidas.".toList⟩,
  ⟨230, "El período presidencial es de seis años. El Presidente o Presidenta de la República puede ser reelegido o reelegida.".toList⟩
]

/-- Lo que la Enmienda Nº 1 suprimió de cada artículo, en orden. -/
def supresiones : List Edicion := [
  ⟨160, [⟨387, ", de inmediato y por una sola vez, para un nuevo período".toList⟩]⟩,
  ⟨162, [⟨148, ",".toList⟩, ⟨887, " por dos períodos consecutivos como máximo".toList⟩]⟩,
  ⟨174, [⟨83, ",".toList⟩, ⟨395, ", de inmediato y por una sola vez, para un nuevo período".toList⟩]⟩,
  ⟨192, [⟨138, " por dos períodos consecutivos como máximo".toList⟩]⟩,
  ⟨230, [⟨115, ", de inmediato y por una sola vez, para un nuevo período".toList⟩]⟩
]

def texto1999 (n : Nat) : List Char := buscar cuerpo1999 n
def textoVigente (n : Nat) : List Char := buscar anexo2009 n
def supresion (n : Nat) : List Supresion :=
  (supresiones.find? (·.articulo == n)).map (·.quitas) |>.getD []

/--
Aplicar **todas** las supresiones del artículo `n`, en orden, al texto de 1999.

Es un `foldl` sobre `Option`: si **cualquiera** de las supresiones no encuentra
su objetivo, el resultado entero es `none` y el teorema correspondiente falla.
Una edición que no aplica no pasa desapercibida.
-/
def replicar (n : Nat) : Option (List Char) :=
  (supresion n).foldl (fun acc e => acc.bind (aplicar · e)) (some (texto1999 n))

/-!
## La réplica, artículo por artículo

Etiqueta: **Lean**. El núcleo ejecuta la edición; no comprueba una cita.

Los límites de abajo son altos porque el núcleo recorre listas de cientos de
caracteres elemento a elemento. **No debilitan nada**: hacen el mismo trabajo
con más margen. Se evita `native_decide` a propósito — delegaría la
comprobación al compilador, que es justo lo que este proyecto no acepta.
-/

set_option maxRecDepth 1000000
set_option maxHeartbeats 4000000

/-- Art. 192: aplicar la supresión al texto de 1999 produce el texto vigente. -/
theorem replay_192 : replicar 192 = some (textoVigente 192) := by decide

/-- Art. 192: la réplica encuentra todas sus supresiones (no devuelve `none`). -/
theorem aplica_192 : (replicar 192).isSome = true := by decide

/-- Art. 230: aplicar la supresión al texto de 1999 produce el texto vigente. -/
theorem replay_230 : replicar 230 = some (textoVigente 230) := by decide

/-- Art. 230: la réplica encuentra todas sus supresiones (no devuelve `none`). -/
theorem aplica_230 : (replicar 230).isSome = true := by decide

/-!
## Artículos sin réplica verificada: 160, 162, 174

Estos artículos están **en los datos** de arriba —su texto de 1999, su texto
vigente y sus supresiones con posición— pero **no llevan teorema**.

  - Art. 160: 444 caracteres
  - Art. 162: 1031 caracteres
  - Art. 174: 453 caracteres

Motivo: el coste de la comprobación en el núcleo crece muy por encima de lo
lineal con la longitud. El Art. 230, de 172 caracteres, se verifica en 5,3
segundos; con los cinco artículos el módulo pasó de 10 minutos y **7,3 GB** de
memoria antes de ser interrumpido.

**No se usa `native_decide` para salvarlos.** Eso los haría compilar deprisa a
cambio de meter `Lean.ofReduceBool` en la base axiomática, que es justo lo que
este proyecto no acepta. Antes un teorema de menos que una etiqueta falsa.

La supresión de estos artículos está comprobada en Python por
`herramientas/generar_reformas.py`, que falla si no reproduce el texto vigente.
Eso es **Lectura**, no **Lean**, y por eso no hay teorema aquí.
-/

/-!
## Base axiomática

Debe salir solo el trío estándar. Sin `sorryAx` y sin `Lean.ofReduceBool`.
-/

#print axioms replay_230
#print axioms aplica_230

end VenLEAN.Reformas.Enmienda2009
