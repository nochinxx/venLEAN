/-
# Reelección en el texto de 1999: la enmienda fue exhaustiva

## La pregunta que esto responde

El análisis de ciencia política planteó una prueba falsable sobre la Enmienda
Nº 1 de 2009 (ver `Analisis/ciencia-politica.md`, §6):

> Si detrás de la enmienda hay un principio coherente —"el límite de reelección
> es una restricción indebida"— entonces los cinco artículos enmendados deben
> **agotar** el conjunto de artículos del texto de 1999 que imponen un límite de
> reelección. Si queda alguno fuera, la universalidad es incompleta y la omisión
> es informativa.

Es una pregunta sobre cadenas presentes en el texto, no sobre su significado
jurídico. Por tanto es decidible.

## El resultado

**Seis** artículos del cuerpo de 1999 mencionan reelección. **Cinco** de ellos
imponían un límite, y **esos cinco son exactamente los cinco enmendados**.

El sexto, el **Art. 273** (presidencia rotatoria del Consejo Moral Republicano,
períodos de un año), ya permitía la reelección **sin límite alguno** en 1999, y
la enmienda **no lo tocó**.

La enmienda fue exhaustiva respecto de su propia fórmula: después de 2009 no
queda en el texto ningún límite de reelección expresado con el verbo *reelegir*.

## Lo que esto NO resuelve

Hay una segunda familia de cláusulas que limita la permanencia **sin usar el
verbo reelegir**: la fórmula *"un único período de N años"*.

  - **Art. 264** — magistrados del TSJ, *un único período de doce años*
  - **Art. 280** — Defensoría del Pueblo, *un único período de siete años*

Esas siguen en pie. La frontera entre las dos familias coincide con la frontera
entre **cargos de elección popular** y **cargos designados** — pero que esa
coincidencia signifique algo es **Lectura**, no **Lean**.

El dato verificable es que son dos familias de cadenas disjuntas, que la
enmienda agotó una y no tocó la otra.
-/

namespace VenLEAN.Const.Reeleccion

/-- Cómo trata cada artículo la reelección del cargo que regula. -/
inductive Regimen where
  /-- Permite reelección con un tope explícito. -/
  | conLimite
  /-- Permite reelección sin tope. -/
  | sinLimite
  deriving Repr, DecidableEq

/-- Un artículo del texto de **1999** que menciona reelección. -/
structure Mencion where
  articulo : Nat
  regimen : Regimen
  /-- Cargo regulado, para que la tabla se lea sola. -/
  cargo : String
  deriving Repr

/--
Los seis artículos del cuerpo de 1999 que mencionan reelección.

Extraído de `fuentes/go-5908-2009/cebm-texto.md` buscando `reelec|reelegi` en
los 350 artículos. Cobertura: la búsqueda recorre el cuerpo completo.
-/
def menciones1999 : List Mencion :=
  [ { articulo := 160, regimen := .conLimite, cargo := "Gobernador o Gobernadora" }
  , { articulo := 162, regimen := .conLimite, cargo := "legisladores estadales" }
  , { articulo := 174, regimen := .conLimite, cargo := "Alcalde o Alcaldesa" }
  , { articulo := 192, regimen := .conLimite, cargo := "diputados a la Asamblea Nacional" }
  , { articulo := 230, regimen := .conLimite, cargo := "Presidente o Presidenta" }
  , { articulo := 273, regimen := .sinLimite,
      cargo := "presidencia del Consejo Moral Republicano" } ]

/-- Los artículos que la Enmienda Nº 1 de 2009 modificó. -/
def enmendados2009 : List Nat := [160, 162, 174, 192, 230]

/-- Artículos de 1999 cuya reelección estaba acotada. -/
def conLimite1999 : List Nat :=
  (menciones1999.filter (·.regimen == Regimen.conLimite)).map (·.articulo)

/-- Artículos de 1999 cuya reelección ya era ilimitada. -/
def sinLimite1999 : List Nat :=
  (menciones1999.filter (·.regimen == Regimen.sinLimite)).map (·.articulo)

/-!
## Enunciados verificados por el núcleo

Etiqueta: **Lean** sobre los datos codificados; que los datos sean el texto es
**Lectura**, como siempre en este repositorio.
-/

/--
**La enmienda fue exhaustiva.** El conjunto de artículos con límite de
reelección en 1999 es **exactamente** el conjunto de artículos enmendados en
2009. Ni uno de más, ni uno de menos.
-/
theorem enmienda_exhaustiva : conLimite1999 = enmendados2009 := by
  decide

/-- Quedó un artículo fuera, y no por olvido: ya no tenía límite que quitar. -/
theorem queda_uno_fuera : sinLimite1999 = [273] := by
  decide

/-- Seis artículos mencionan reelección; cinco tenían límite. -/
theorem seis_menciones_cinco_limites :
    menciones1999.length = 6 ∧ conLimite1999.length = 5 := by
  constructor <;> decide

/-- El Art. 273 **no** está entre los enmendados. -/
theorem art273_no_enmendado : ¬ (273 ∈ enmendados2009) := by
  decide

/-!
## Lectura del resultado

La enmienda no eligió cinco artículos de entre un conjunto mayor de candidatos:
**agotó** los candidatos disponibles bajo su propia fórmula. Eso descarta la
lectura de que los otros cuatro artículos fueran decoración alrededor del 230,
porque no había ningún otro límite que dejar en pie.

Y el texto resultante converge a una redacción que **ya existía en el mismo
documento**: la del Art. 273. La enmienda no inventó una forma nueva de decir
"reelegible sin tope"; adoptó la que el texto de 1999 ya usaba para un cargo.

Que eso revele una intención de diseño es **Lectura**. Que el conjunto coincida
exactamente, y que la redacción resultante sea la del 273, es comprobable.
-/

#print axioms enmienda_exhaustiva
#print axioms queda_uno_fuera
#print axioms art273_no_enmendado

end VenLEAN.Const.Reeleccion
