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

El texto contiene **17** ocurrencias del patrón `artículo <número>` en prosa, y
la herramienta encontró las 17.

⚠ **Eso no es cobertura.** Contar las ocurrencias del patrón X con el patrón X y
celebrar "17 de 17" mide la coherencia de una expresión regular consigo misma.
La cobertura real es menor: existen al menos **dos referencias más** que el
patrón no puede ver, y están abajo en `refsNoNumericas`.

## El resultado, por adelantado

**Cero referencias rotas** — pero léase con la cautela que merece.

Observar 0 fallos en 17 intentos solo descarta, al 95 % de confianza, tasas de
rotura superiores al **16 %**. Sobre las 3 referencias del cuerpo, la cota sube
al **63 %**. No es evidencia de que el texto esté bien referenciado: es
evidencia de que **casi no se referencia por número**.

chiLEAN pudo informar 8 referencias rotas en Chile porque el texto chileno sí
usa referencias numéricas. Aquí esta comprobación es casi vacía, y decirlo
importa: es el tipo de cifra que se puede exhibir como logro sin serlo.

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

/--
**Referencias que NO son numéricas**, y que por tanto la herramienta no ve.

Las encontró una revisión adversarial (`Analisis/revision-adversarial.md`). La
primera es la importante:

  - **Art. 205 → "el artículo anterior"** — referencia **posicional**. Su
    destino depende del ORDEN del articulado, no de un número. Es la única
    referencia del texto que una renumeración rompería en silencio, y es
    invisible para cualquier patrón que busque dígitos.
  - **Disposición Transitoria Decimoséptima → "artículo uno"**, escrito en
    palabras.

Que `referencias.py` informe "17 de 17" es coherencia de una expresión regular
consigo misma, no cobertura de referencias. Estas dos lo demuestran.
-/
def refsNoNumericas : List Ref :=
  [ { desde := 205, hacia := 204 }   -- "el artículo anterior"
  , { desde := 0,   hacia := 1 } ]   -- "artículo uno", en Transitoria Decimoséptima

/-- Todas las referencias numéricas del texto. -/
def todas : List Ref := refsEnArticulos ++ refsEnTransitorias

/-- Todas las referencias, numéricas y no numéricas. -/
def todasIncluidasNoNumericas : List Ref := todas ++ refsNoNumericas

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

/--
También resuelven las dos referencias no numéricas. **19**, no 17.
-/
theorem tambien_resuelven_las_no_numericas :
    todasIncluidasNoNumericas.all resuelve = true := by
  decide

/-- Existe una referencia **posicional**, que una renumeración rompería. -/
theorem hay_una_referencia_posicional :
    refsNoNumericas.any (fun r => r.desde == 205 && r.hacia == 204) = true := by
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
  3. texto → refs     `referencias.py`       ← cobertura NO comprobada: el
                                                patrón no ve las referencias
                                                posicionales ni las escritas
                                                en palabras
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
