/-
# Referencias cruzadas del texto de 1999

Una constitución que remite a "el artículo 999" remite a nada. Ese fallo existe
en textos reales y es **mecánicamente comprobable**: se extrae cada referencia
numérica y se pregunta si el artículo destino existe.

Es justo lo que una formalización aporta y una lectura humana no hace a escala.
Nadie revisa a mano 350 artículos buscando referencias rotas.

## El dato

Extraído con `herramientas/referencias.py` del texto cotejado
`fuentes/go-5908-2009/cebm-texto.md`.

Cobertura comprobada: el texto contiene **17** ocurrencias del patrón
`artículo <número>` en prosa (minúscula inicial, para distinguirlas de los 357
encabezados en mayúscula). La herramienta encontró las 17. No se escapó ninguna.

## El resultado, por adelantado

**Cero referencias rotas.**

Y una observación estructural más interesante que el propio recuento: la CRBV de
1999 **casi no usa referencias numéricas**. Solo 3 en 350 artículos; las otras 14
están en las Disposiciones Transitorias. El texto prefiere decir "de esta
Constitución" y "la ley" antes que citar un número.

Eso **evita por construcción** el modo de fallo que la formalización buscaba. Es
un resultado negativo, y vale: dice que, en este eje, el texto venezolano está
mejor construido de lo que cabría esperar.
-/

namespace VenLEAN.Const.Referencias

/-- Una referencia: de qué artículo sale y a cuál apunta. -/
structure Ref where
  desde : Nat
  hacia : Nat
  deriving Repr, DecidableEq

/-- Número de artículos del cuerpo de la Constitución de 1999. -/
def totalArticulos : Nat := 350

/--
Referencias numéricas **dentro de artículos numerados**. Solo tres en todo el
texto.
-/
def refsEnArticulos : List Ref :=
  [ { desde := 36, hacia := 33 }      -- renuncia a la nacionalidad
  , { desde := 37, hacia := 33 }      -- naturalización
  , { desde := 74, hacia := 236 } ]   -- materias excluidas del referendo

/--
Referencias dentro de las **Disposiciones Transitorias**. `desde := 0` indica
que no provienen de un artículo numerado: las transitorias no están numeradas
como artículos, y atribuírselas al 350 sería un error de lectura con apariencia
de dato.
-/
def refsEnTransitorias : List Ref :=
  [ { desde := 0, hacia := 18 },  { desde := 0, hacia := 38 }
  , { desde := 0, hacia := 32 },  { desde := 0, hacia := 33 }
  , { desde := 0, hacia := 36 },  { desde := 0, hacia := 45 }
  , { desde := 0, hacia := 92 },  { desde := 0, hacia := 125 }
  , { desde := 0, hacia := 167 }, { desde := 0, hacia := 119 }
  , { desde := 0, hacia := 164 }, { desde := 0, hacia := 105 }
  , { desde := 0, hacia := 113 }, { desde := 0, hacia := 113 } ]

/-- Todas las referencias numéricas del texto. -/
def todas : List Ref := refsEnArticulos ++ refsEnTransitorias

/-- Una referencia resuelve si su destino es un artículo que existe. -/
def resuelve (r : Ref) : Bool := 1 ≤ r.hacia && r.hacia ≤ totalArticulos

/-!
## Enunciados verificados por el núcleo

Etiqueta: **Lean** — pero léase con cuidado qué se verifica. Ver más abajo.
-/

/-- **Ninguna referencia del texto está rota.** -/
theorem ninguna_referencia_rota : todas.all resuelve = true := by
  decide

/-- Son 17 en total. -/
theorem hay_diecisiete_referencias : todas.length = 17 := by
  decide

/-- Solo 3 están dentro de artículos numerados. -/
theorem solo_tres_en_articulos : refsEnArticulos.length = 3 := by
  decide

/-- Las otras 14 están en las Disposiciones Transitorias. -/
theorem catorce_en_transitorias : refsEnTransitorias.length = 14 := by
  decide

/-- El artículo 33 es el más citado del texto. -/
theorem art33_citado_tres_veces :
    (todas.filter (fun r => r.hacia == 33)).length = 3 := by
  decide

/-!
## Qué verifica el núcleo y qué NO — importante

El núcleo verifica que **esta lista** de referencias tenga estas propiedades.

El núcleo **no** verifica que la lista corresponda al texto constitucional. Eso
lo estableció `herramientas/referencias.py` sobre el texto extraído, y es
**Lectura**, no **Lean**.

La cadena completa de confianza es:

  1. PDF → texto      `pdf-to-md.py`         ← puede fallar
  2. texto → cotejo   `cotejar.py`           ← cotejado contra 2ª edición
  3. texto → refs     `referencias.py`       ← cobertura comprobada: 17 de 17
  4. refs → Lean      transcripción a mano   ← **Lectura**
  5. propiedades      núcleo de Lean         ← **Lean**

Solo el paso 5 es grado **Lean**. Decir "Lean demostró que no hay referencias
rotas en la Constitución" sería falso. Lo correcto: *"la extracción encontró 17
referencias con cobertura comprobada, y el núcleo verifica que las 17 apuntan
dentro del rango de artículos existentes."*
-/

#print axioms ninguna_referencia_rota
#print axioms hay_diecisiete_referencias
#print axioms art33_citado_tres_veces

end VenLEAN.Const.Referencias
