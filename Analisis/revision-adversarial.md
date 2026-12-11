> **Etiqueta: Ensayo** en su forma, **Lectura** en sus hallazgos de hecho —
> cada afirmación de esta revisión es reproducible con los comandos que cita.
>
> Es una crítica encargada por el propio proyecto y publicada sin edición. Los
> defectos que señala se corrigen en commits posteriores; este documento NO se
> actualiza para que quede constancia de qué estaba mal y cuándo.

# Revisión adversarial de venLEAN

**Fecha:** 10-12-2026 · **Alcance:** `README.md`, `FUENTES.md`, `Casos/`, `VenLEAN/**/*.lean`, `herramientas/*.py`, `fuentes/go-5908-2009/`
**Método:** lectura del código y ejecución de las propias herramientas del repositorio sobre sus propias fuentes. `lake build` ejecutado con Lean 4.36.0; todas las comprobaciones de abajo son reproducibles con los comandos indicados.

Este documento está escrito desde la posición más hostil defendible. Donde el proyecto acierta, se dice; una crítica sin calibración no es creíble en sus ataques.

---

## 0. Resumen: qué es cada cosa

| # | Hallazgo | Categoría |
|---|---|---|
| 1 | `Corpus.lean` publica 8 artículos a los que les falta texto constitucional real | **Está mal** |
| 2 | El campo `cotejo` mide encabezados y notas al pie del editor, no el texto del artículo | **Está mal** |
| 3 | `Cotejo.sinResolver` absorbe 46 veredictos `SUSTANTIVA` y su propia documentación los niega | **Está mal** |
| 4 | `Corpus` y `Articulo230` codifican el Art. 230 de dos formas distintas; ningún teorema las compara | **Está mal** |
| 5 | `replay_articulo_230` no reproduce nada: la función ignora su propio argumento | **Más débil de lo que se afirma** |
| 6 | Ningún teorema del corpus toca el campo `texto`. El núcleo nunca lee la Constitución | **Más débil de lo que se afirma** |
| 7 | "Cobertura 17 de 17" es circular; existe al menos una referencia 18.ª (Art. 205) | **Más débil de lo que se afirma** |
| 8 | `hay_350_articulos` y `corroborados_son_260` son enunciados generados a partir del dato que verifican | **Más débil de lo que se afirma** |
| 9 | 259 vs 260 corroborados en dos archivos | **Bien hecho, mal presentado** (ya explicado en Caso 003) |
| 10 | Las afirmaciones sobre base axiomática son **todas exactas** | **Correcto, y poco común** |

---

## 1. El texto codificado está incompleto — y la propia herramienta del proyecto lo detectó

Esto es el hallazgo central de la revisión y no aparece en ningún archivo del repositorio.

`VenLEAN/Const/Corpus.lean` contiene **ocho artículos a los que les falta texto que sí está en la segunda edición oficial**. No es una diferencia entre ediciones: es contenido que **no existe en ninguna parte** del texto base `fuentes/go-5908-2009/cebm-texto.md`.

| Art. | Línea en `Corpus.lean` | Caracteres ausentes | Fragmento perdido (existe en `tsj-texto.md`) |
|---|---|---|---|
| 33 | 86 | 108 | `ininterrumpida de, por lo menos, diez años inmediatamente anteriores a la fecha de la respectiva solicitud.` |
| 49 | 102 | 141 | `e imparcial establecido con anterioridad. Quien no hable castellano, o no pueda comunicarse de manera verbal…` |
| 89 | 142 | 149 | `derechos. Sólo es posible la transacción y convenimiento al término de la relación laboral…` |
| 156 | 209 | 92 | `recaudación y control corres- ponda a los Municipios, de conformidad con esta Constitución.` |
| 178 | 231 | 314 | `educación preescolar, servicios de integración familiar de la per- sona con discapacidad…` |
| 187 | 240 | 87 | `en el transcurso del tercer trimestre del primer año de cada período constitucional.` |
| 270 | 323 | 137 | `Judiciales estará integrado por representantes de los diferentes sectores de la sociedad…` |
| 293 | 346 | 108 | `corporaciones, entidades y organizaciones aquí referidas cubrirán los costos de sus procesos eleccionarios.` |

Comprobación, falsable en una línea:

```sh
grep -c "Quien no hable castellano" fuentes/go-5908-2009/cebm-texto.md   # 0
grep -c "Quien no hable castellano" fuentes/go-5908-2009/tsj-texto.md    # 1
grep -c "Quien no hable castellano" VenLEAN/Const/Corpus.lean            # 0
```

Lo mismo con `diez años inmediatamente anteriores`, `transacción y convenimiento`, `educación preescolar`, `tercer trimestre del primer año`, `Judiciales estará integrado`, `cubrirán los costos de sus procesos`, `recaudación y control`.

El Art. 49 es el derecho al debido proceso; el fragmento perdido incluye el derecho a intérprete. El Art. 33 es la nacionalidad — el artículo que `Casos/002` identifica como **el más citado del texto**. El Art. 89 es derechos laborales. Son ~1.136 caracteres de texto constitucional que faltan en un repositorio cuyo argumento es la procedencia byte a byte.

Y el agravante: **la herramienta del proyecto los marcó.** Los ocho están entre los 46 `SUSTANTIVA` que `generar_corpus.py:40` reetiquetó como `sinResolver`, bajo una docstring (`Corpus.lean:41-42`) que dice literalmente *"El cotejo automático no concluye. NO significa que difieran."* El cotejo sí concluyó. Concluyó que al texto base le falta contenido. El mapeo de categorías borró la conclusión.

Además, **el Art. 284 no se extrae en absoluto** de la segunda edición (`AUSENTE=1`). Qué artículo es resulta irrecuperable desde los datos de Lean: `AUSENTE` y `SIN_BASE` van al mismo constructor que `SUSTANTIVA` (`generar_corpus.py:41-42`). Hay exactamente un artículo de los 350 sobre el que no existe ninguna corroboración, y el corpus no permite saber cuál.

---

## 2. El campo `cotejo` no mide lo que su documentación dice que mide

`extraer_articulos` (`cotejar.py:78-102`) corta cada artículo desde su encabezado hasta el **siguiente encabezado de artículo**. Los `TÍTULO`, `Capítulo` y `Sección` que van entre artículos no son encabezados de artículo, así que se pegan al final del artículo anterior. Resultado: **57 de los 350 textos de `Corpus.lean` incluyen un encabezado de título o capítulo que no pertenece al artículo.**

El efecto sobre el veredicto es masivo. Recortando los encabezados filtrados y volviendo a clasificar con la propia `clasificar.py`:

| Veredicto | Publicado | Recortando el encabezado filtrado |
|---|---|---|
| `IDENTICO` | **260** | **296** |
| `MAYUSCULAS` | **38** | **5** |
| `SUSTANTIVA` | 46 | 43 |
| `TILDES` | 1 | 1 |
| `TIPOGRAFIA` | 4 | 4 |

**33 de los 38 veredictos `mayusculas` son artefactos.** Ejemplo verificable: la única diferencia del Art. 15 entre las dos ediciones es `Capítulo II` frente a `capítulo II` — y ese encabezado **no es parte del Art. 15**. El Art. 18 (`Cotejo.tildes`) acumula nueve diferencias, ocho de ellas en `TÍTULO III DE LOS DERECHOS HUMANOS…`.

Y los 4 `TIPOGRAFIA` son peores, porque son precisamente los cuatro artículos políticamente sensibles. Los arts. **160, 162, 174 y 192** quedan marcados como no corroborados por una sola diferencia:

```
[replace] base='º'  contra='°'   contexto: ...para un nuevo período. (Ver Enmienda N
```

`Nº` frente a `N°` **dentro de la nota al pie del editor**. El texto constitucional de esos cuatro artículos coincide carácter por carácter en las dos ediciones. El veredicto de procedencia que `Casos/003` presenta como "el dato carga su propia procedencia" está midiendo el grado tipográfico que un maquetador eligió en 2009.

Consecuencia doble, y las dos son errores: el proyecto **subestima** su propia corroboración (296, no 260) y **lo que etiqueta no es lo que dice etiquetar**. `Corpus.lean:31` dice "Idéntico en ambas ediciones. Corroborado." Para 15 de los 260 `identico`, lo corroborado incluye un encabezado que no es del artículo.

Reproducción: recortar cada texto en la primera coincidencia de `TÍTULO [IVX]+|Capítulo [IVX]+|Sección \w+|DISPOSICIÓN` antes de llamar a `clasificar()`.

### El caso extremo: el Art. 350

El `texto` del Art. 350 en `Corpus.lean:403` tiene **20.284 caracteres**. El segundo más largo tiene 5.243. Contiene la Disposición Derogatoria, las 18 Disposiciones Transitorias, la Disposición Final, la lista completa de constituyentes firmantes, y las primeras líneas de la **Enmienda Nº 1 de 2009** — texto de otro instrumento jurídico.

Lo grave no es el artefacto. Es que `referencias.py:27-33` **nombra exactamente este error y lo corrige**:

> *"El último artículo numerado absorbe todo lo que viene después… Hay que cortarlo ahí: las disposiciones transitorias NO son el artículo 350, y atribuirle sus referencias sería un error de lectura con apariencia de dato."*

`Referencias.lean:55-58` repite el razonamiento y usa `desde := 0` para no atribuírselas. Es una decisión de diseño excelente. Y `generar_corpus.py` **no aplica el mismo corte**: atribuye al Art. 350 los 20.000 caracteres completos. El proyecto diagnostica el error en un archivo y lo comete en el de al lado. `CORTE_FINAL` existe, está importable, y no se usa.

---

## 3. El núcleo nunca lee la Constitución

Esta es la crítica más dura al método, y es verificable sin opinión.

Los tres teoremas del corpus:

```lean
theorem hay_350_articulos    : corpus.length = 350      := by rfl   -- Corpus.lean:425
theorem numeracion_completa  : numeros = List.range' 1 350 := by rfl -- Corpus.lean:429
theorem corroborados_son_260 : corroborados.length = 260 := by rfl  -- Corpus.lean:433
```

`numeros` es `corpus.map (·.numero)`. `corroborados` es `corpus.filter (·.cotejo == Cotejo.identico)`. **Ninguno de los tres toca el campo `texto`.** Los ~250 KB de texto constitucional son carga inerte: están en el archivo, el núcleo los transporta y nunca los mira.

No es una conjetura. El propio repositorio documenta que la única comprobación propuesta sobre el texto —"ningún artículo está vacío"— agota el presupuesto del núcleo (`Corpus.lean:436-444`). Lo verifiqué, incluso en la formulación más barata posible:

```lean
theorem ninguno_vacio : Corpus.corpus.all (fun a => !a.texto.isEmpty) = true := by rfl
-- maxRecDepth 400000, maxHeartbeats 2000000 → timeout at whnf tras 78 s
```

**El proyecto tiene razón en ese límite** y hace bien en escribirlo. Pero la conclusión que no saca es la importante: el núcleo cuenta la lista sin problema (`hay_350_articulos` compila en milisegundos) y no puede mirar dentro de un literal de cadena. Es decir, **la frontera no es el tamaño del corpus: es que Lean no puede razonar económicamente sobre el contenido textual a esta escala.** Lean hace trabajo real sobre cadenas exactamente donde hay un artículo (`Articulo230.lean`, 170 caracteres) y cero trabajo sobre cadenas donde hay 350.

Dicho de otro modo: la parte del proyecto donde Lean aporta algo es el 0,3 % del texto.

### Y los enunciados se generan a partir del dato que verifican

`generar_corpus.py:163` y `:171`:

```python
theorem hay_{total}_articulos : corpus.length = {total} := by rfl
theorem corroborados_son_{identicos} : corroborados.length = {identicos} := by rfl
```

`{total}` es `len(filas)`. `{identicos}` es `conteo["IDENTICO"]`. Si la extracción produjera 341 artículos, el generador escribiría `theorem hay_341_articulos : corpus.length = 341` y **CI seguiría en verde**. Estos dos teoremas tienen **poder refutatorio nulo**: no hay ningún estado del mundo en que fallen. Son tautologías con nombre variable, y `Casos/003:40-42` las presenta en el mismo bloque "grado **Lean**" que el único teorema del archivo que sí puede fallar.

`numeracion_completa` **sí** tiene contenido y hay que decirlo: si la extracción se salta o duplica un artículo, `numeros` deja de ser `List.range' 1 total` y la compilación rompe. `Casos/003:45` lo identifica correctamente como "el que vale". Esa frase es exacta — y es un argumento para borrar los otros dos, no para presentarlos juntos.

---

## 4. `replay_articulo_230` no reproduce nada

`README.md:24-25` y `Casos/004:75` afirman, en negrita, que el texto vigente **se deriva** y no se afirma. El código (`Cadena.lean:80-81`):

```lean
def aplicarSupresion (prefijo _suprimido sufijo : String) : String :=
  prefijo ++ sufijo
```

La función **ignora su segundo argumento** — el guion bajo lo declara. No recibe el texto de 1999. No localiza el fragmento. No suprime nada: concatena dos cadenas que un humano ya tecleó pre-separadas en `Articulo230.lean:43-52`. Y la demostración (`Cadena.lean:114-117`):

```lean
theorem replay_articulo_230 : aplicarSupresion prefijo suprimido sufijo = texto2009 :=
  Const.Art230.descomposicion_2009.symm
```

Es `descomposicion_2009` **con el `symm` puesto**. El mismo teorema, dos veces, presentado en dos casos distintos como dos hallazgos. No hay motor de réplica: hay un alias.

Lo que sería un replay con contenido es esto, y **es cierto** — lo comprobé:

```lean
theorem replay_de_verdad : texto1999.replace suprimido "" = texto2009   -- native_decide: cierto
#eval (texto1999.splitOn suprimido).length                              -- 2  ⇒ el fragmento aparece exactamente una vez
```

Ahí sí el texto de 1999 entra como entrada y el de 2009 sale como resultado. `by rfl` no lo descarga (`String.replace` no reduce en el núcleo) y `native_decide` sí — pero `native_decide` introduce `Lean.ofReduceBool`, que `Articulo230.lean:121-122` prohíbe explícitamente y con razón. Conclusión honesta, que el repositorio no da: **la reproducción real está pendiente de trabajo de demostración, y lo que hay hoy en su lugar es una definición que no reproduce.** El `_suprimido` con guion bajo es la confesión escrita en el código.

El dato de que el fragmento aparece **exactamente una vez** (`splitOn` → 2) es además un hallazgo que el proyecto podría afirmar y no afirma: la supresión es inequívoca.

---

## 5. Dos codificaciones del Art. 230, y ningún teorema que las compare

`Articulo230.lean:55-58`:
> `"…puede ser reelegido o reelegida, de inmediato y por una sola vez, para un nuevo período."`

`Corpus.lean:283`:
> `"…para un nuevo período. (Ver Enmienda N° 1 de fecha 15 de febrero de 2009)"`

Son distintas. Verificado por máquina:

```lean
theorem corpus_230_coincide :
    (Corpus.corpus.filter (fun a => a.numero == 230)).map (·.texto) = [Art230.texto1999] := by
  native_decide
-- error: Tactic `native_decide` evaluated that the proposition … is false
```

El mismo artículo, en la misma biblioteca, con dos textos distintos y ningún enunciado que los relacione. Hay dos problemas separados aquí:

1. **`Corpus.lean` mete la nota al pie del editor dentro del texto del artículo.** `(Ver Enmienda N° 1…)` es aparato de publicación de 2009 que el Artículo 2 de la Enmienda ordenó imprimir. No es texto del Art. 230 de 1999. El `structure Articulo` lo documenta como "Un artículo del cuerpo de 1999" (`Corpus.lean:45-46`). Los cinco artículos enmendados cargan esa nota dentro de su `texto`.
2. **Es exactamente la comprobación que Lean podría hacer gratis y no hace.** `Referencias.lean` ni siquiera importa `Corpus`: `totalArticulos : Nat := 350` (`Referencias.lean:43`) es un número mágico tecleado a mano, duplicado del corpus y nunca contrastado con él. `resuelve` comprueba `1 ≤ hacia ≤ 350` cuando podía comprobar "existe un `Articulo` en `Corpus.corpus` con ese número" — eso sí uniría los dos módulos y haría que el corpus respondiera por la integridad referencial.

El proyecto tiene tres encodings de "hay 350 artículos" (`Corpus.corpus`, `Referencias.totalArticulos`, `Prueba.lean:24`) y cero teoremas que los conecten. Es el fallo de consistencia que Lean está hecho para evitar, en un proyecto cuya tesis es que Lean sirve para evitarlo.

---

## 6. Referencias cruzadas: la cobertura es circular, y hay una 18.ª

`Referencias.lean:16-18` y `Casos/002:49-61`:

> *"el texto contiene **17** ocurrencias del patrón `artículo <número>`… La herramienta encontró las 17. No se escapó ninguna."*

Eso es coherencia de una expresión regular consigo misma. Contar las ocurrencias del patrón X con el patrón X y celebrar 17 de 17 no mide cobertura de **referencias**: mide cobertura de **dígitos precedidos de la palabra "artículo" en minúscula**. Lo que el patrón no puede ver, y está en el texto:

```sh
grep -o "artículo [a-záéíóú]\{3,12\}" fuentes/go-5908-2009/cebm-texto.md
#   1 artículo uno        ← Transitoria Decimoséptima → Art. 1, escrito en palabras
#   1 artículo anterior   ← Art. 205 → Art. 204, referencia POSICIONAL
grep -o "Disposición Transitoria [a-zéí]*" fuentes/go-5908-2009/cebm-texto.md
#   1 Disposición Transitoria cuarta
```

La del **Art. 205** es la interesante, y es la que más debería incomodar:

> *"La discusión de los proyectos de ley presentados por los electores y electoras conforme a lo dispuesto en el **artículo anterior**…"*

Es una referencia cruzada cuya resolución depende del **orden** del articulado. Es precisamente el modo de fallo que una renumeración rompe en silencio, es invisible para `referencias.py`, y es el único tipo de referencia de este texto que un motor de réplica podría romper sin que nadie lo note. No aparece en ninguna parte del repositorio.

Hay que decir lo que **no** falla: corrí `referencias.py` sobre la segunda edición y también da 17, con el mismo reparto (3 en artículos, 14 en transitorias) y cero rotas. La conclusión sobrevive al cotejo, incluso con el texto base incompleto. Y la decisión de `desde := 0` para las transitorias (`Referencias.lean:54-58`) es lo más cuidadoso del repositorio: la alternativa fácil era atribuirlas al Art. 350 y tener catorce referencias más en la tabla.

Pero `README.md:23` dice **"Cero referencias cruzadas rotas en todo el texto"** sin matiz y sin la etiqueta **Lectura**, cuando lo verificado es: *cero entre las 17 escritas con dígitos, en una transcripción a la que le faltan ocho fragmentos, sin contar las referencias escritas en palabras ni las posicionales.* `Referencias.lean:119-122` formula la versión correcta con rigor ejemplar. El README no la usa.

---

## 7. Los 47 "sin resolver": conveniente, y además innecesario

`COTEJO.md:153-169` defiende la elección de palabras:

> *"**No son 47 artículos que difieran en su texto.** Son 47 que la comparación automática no resuelve. Las revisiones manuales hechas resultaron artefactos… Por eso se publica como 'sin resolver' y no como 'difieren'. La diferencia entre esas dos palabras es la diferencia entre un dato y una acusación."*

El principio es correcto y hay que respetarlo. La ejecución tiene tres problemas.

**Primero, la generalización se apoya en un solo ejemplo.** "Las revisiones manuales hechas" — `COTEJO.md:163` cita exactamente una (el Art. 2). Una verificación extendida al conjunto, que es lo que se hizo para esta revisión, da:

| Causa real de los 47 `sinResolver` | Cuántos |
|---|---|
| Una viñeta de Markdown `- ` que `normalizar()` no elimina | **29** |
| Encabezado de título/capítulo filtrado | 3 |
| Frases desplazadas entre artículos contiguos por el orden de lectura a dos columnas (5/9, 332/343) | 4 |
| Ruido de número de página (309) | 1 |
| **Al texto base le falta contenido real** | **8** |
| El artículo no se extrajo de la segunda edición (284) | 1 |

Los 29 primeros son un defecto de normalización de dos caracteres. Los 8 últimos son el hallazgo de la sección 1 de este documento. "No concluye" era la etiqueta correcta mientras nadie mirara; se dejó de serlo en cuanto alguien miró, y mirar tomó una tarde.

**Segundo, la pérdida de información es irreversible en los datos.** `SUSTANTIVA`, `AUSENTE` y `SIN_BASE` comparten constructor (`generar_corpus.py:40-42`). Quien lea `Corpus.lean` no puede distinguir "el cotejo no concluyó" de "las palabras difieren" de "el artículo no existe en la segunda edición". Y `Cotejo.puntuacion` (`Corpus.lean:39-40`) es un constructor **muerto**: no se asigna a ningún artículo, y por el bug de la sección 8 casi no puede asignarse nunca.

**Tercero, y es lo que convierte la elección en conveniente:** el proyecto tenía la salida honesta disponible y barata. Un constructor `difiereSustantiva` más un `ausente` habrían dicho la verdad —"46 difieren según la comparación automática; una verificación manual de uno resultó artefacto"— sin acusar a nadie de nada. En cambio se eligió un constructor cuya docstring **niega** el veredicto de la herramienta que lo produjo. Eso no es prudencia: es una etiqueta que hace que un dato incómodo parezca una limitación técnica.

---

## 8. Fragilidad de las herramientas: qué más está mal

El repositorio documenta con honestidad poco común el bug que infló las discrepancias a 113 (`cotejar.py:35-45`, `COTEJO.md:171-186`, `Casos/002:91-110`). Pero el diagnóstico se detuvo en el patrón de encabezado. Lo que queda:

**`normalizar()` no elimina las viñetas de Markdown.** `cotejar.py:65-70` quita `**`, `__`, `*`, `_`, `#{1,6}`, imágenes y enlaces. No quita el `- ` de inicio de ítem de lista que `pymupdf4llm` emite de forma distinta en los dos PDF. **Causa 29 de los 47 "sin resolver".** Es la omisión más costosa del archivo.

**`clasificar.py:63` no recolapsa espacios después de quitar puntuación.**

```python
if sin_puntuacion(sin_tildes(ta).lower()) == sin_puntuacion(sin_tildes(tb).lower()):
    return "PUNTUACION"
```

`"- "` → `" "`: desaparece el guion, queda el espacio sobrante, las cadenas no coinciden y el artículo cae a `SUSTANTIVA`. Toda diferencia de puntuación que arrastre un espacio **salta la categoría `PUNTUACION` y aterriza en la más grave**. Por eso `Cotejo.puntuacion` nunca se asigna. Arreglo: `re.sub(r"\s+", " ", …).strip()` en los dos lados.

**`normalizar()` borra cualquier línea que sea solo un número de 1 a 3 dígitos** (`cotejar.py:71-72`). Es demasiado agresivo en principio —un ítem numerado que la extracción deje solo en su línea desaparece sin aviso, y los artículos de esta Constitución están llenos de ítems numerados— y a la vez insuficiente en la práctica: el Art. 309 difiere entre ediciones precisamente por un ` 319` que es un número de página y que sobrevivió porque no estaba solo en su línea. Un filtro que falla en las dos direcciones no es una normalización conservadora.

**`comparar()` trunca el informe en 12 diferencias** (`cotejar.py:122`, `piezas[:12]`). Una herramienta cuyo trabajo es encontrar discrepancias descarta en silencio todas las posteriores a la duodécima. No hay aviso en la salida de que se truncó.

**Dos herramientas emparejan las apariciones de formas distintas, y el repositorio presenta las dos salidas como "el cotejo".** `cotejar.py:182-186` empareja cada aparición con la de **mayor similitud**; `clasificar.py:90-91` empareja **por índice** y, si los conteos difieren, cae a `ao[-1]` sin avisar. El emparejamiento por máxima similitud es activamente peligroso aquí: en los cinco artículos enmendados el cuerpo y el anexo se parecen en más del 90 %, así que una base-cuerpo puede emparejarse contra una contra-anexo y **hacer desaparecer una diferencia real**. Para el Art. 230 da igual porque cuerpo↔cuerpo es 1,0; que funcione en el caso que se revisó no es una garantía sobre los otros 349.

**Las dos ediciones pueden no ser independientes.** `COTEJO.md:40-46` descubre que SAPI y TSJ son el mismo MD5 y lo registra con todas las letras — es lo mejor del archivo. Pero no se plantea la pregunta siguiente: ¿descienden `cebm` y `tsj` del mismo maestro digital de la Asamblea Nacional? Si lo hacen, `IDENTICO` corrobora un ancestro común, no la Gaceta impresa. `CONTRIBUYE.md:21-23` lo reconoce en una frase ("las dos podrían compartir el mismo error") y ningún archivo de conclusiones lo arrastra. El propio Art. 350 contiene al menos tres truncamientos visibles de extracción —`ara la elaboración` (falta la `P`), `Durante este lapso, mientras no 4.`, `se refiere a la La ley establecerá`— que son exactamente la clase de defecto que dos extracciones del mismo maestro corroborarían entre sí.

**Sobre `maxRecDepth`: la defensa del proyecto es correcta.** `Articulo230.lean:70-74` y `Corpus.lean:422` argumentan que subir el límite no debilita nada porque el núcleo hace el mismo trabajo. Es cierto: `maxRecDepth` es un tope de recursión del elaborador, no un relajamiento del núcleo, y la insistencia en evitar `native_decide` para no añadir `Lean.ofReduceBool` es la decisión técnicamente correcta. Aquí no hay nada que atacar.

---

## 9. Procedencia: la corrección del sobreclaim está completa

Revisé todas las apariciones de "facsímil" en el repositorio buscando restos del error corregido. **No quedan.** Las 22 ocurrencias en archivos públicos son correctas: o niegan tener un facsímil, o lo piden, o documentan el error. `PROCEDENCIA.md:5-19` y `FUENTES.md:16-21` lo registran como error propio en vez de borrarlo, y `FUENTES.md:126` encabeza la lista de fuentes con "(**no** facsímiles)". El `README.md:169-174` repite la advertencia en el bloque del hallazgo principal, donde más se necesita.

Es una corrección bien hecha y hay que reconocerlo sin rebaja. La objeción que queda es de énfasis, no de contenido: el README encabeza con seis viñetas de verificación en verde (`líneas 15-28`) y la advertencia sobre la ausencia de facsímil aparece 140 líneas después. Un lector que solo lea "Estado actual" se va con una impresión de solidez que el resto del archivo matiza correctamente.

---

## 10. La cadena de 2017

El proyecto admite el hueco en cuatro sitios: `README.md:98`, `FUENTES.md:36` y `:168`, `Cadena.lean:122-125`, `Casos/004:83-86`. La admisión es real, está etiquetada, y `Casos/004:91-94` la nombra explícitamente como el problema más importante y el menos cerrable desde un computador. Eso es honesto.

El problema es de proporción. `Cadena.lean` demuestra cinco teoremas sobre una lista de **dos elementos**:

```lean
theorem una_sola_edicion_aplicada : aplicadas.length = 1
theorem la_cadena_conserva_el_rechazo : cadena.length > aplicadas.length
theorem la_enmienda_afecta_cinco : (aplicadas.map (·.afecta.length)) = [5]
```

`una_sola_edicion_aplicada` dice "solo una edición ha modificado el texto de 1999" (`Cadena.lean:89`). Esa frase, en castellano, es una **afirmación sobre el mundo venezolano**, y es exactamente la que el hueco de 2017 deja sin fundamento. El teorema dice algo infinitamente más pequeño: que en una lista de dos registros tecleados a mano, uno tiene `aplicada := true`. Entre el enunciado formal y la prosa del `/--` hay un salto de cuantificador que ninguna etiqueta cubre, porque está **dentro** de lo marcado **Lean**.

Y la asimetría de citas que `Casos/004:35-56` celebra como "el detalle más revelador del proyecto" —dos constructores en `Fundamento` porque una no-edición no puede citar Gaceta— es correcta como observación y trivial como formalización: es un `inductive` de dos casos con cuatro campos de tipo `String`. Las fechas son `String`, no fechas; nada impide `.gaceta "no sé" "ayer"`. El tipo no valida ninguna de las dos formas de cita que supuestamente distingue.

---

## 11. ¿Sirve esto de algo? El steelman, y la respuesta

**El steelman.** Todo lo que este repositorio afirma sobre el Art. 230 se obtiene abriendo el PDF de la CEBM en la página 106, leyendo el cuerpo y leyendo el anexo. Diez minutos. La estructura de doble impresión está escrita en el propio Artículo 2 de la Enmienda, en castellano, para cualquiera que lo lea. Las 350 cadenas de `Corpus.lean` son una copia del PDF con un entero delante. Los teoremas que no son tautologías generadas se reducen a dos: que la lista va de 1 a 350, y que una cadena de 170 caracteres se parte en tres trozos. Ambos son un `assert` de Python. La instalación de Lean, el `lean-toolchain` fijado, el CI, los `#print axioms` y el vocabulario de etiquetas son 40 KB de prosa epistémica alrededor de dos aserciones. Y la segunda frontera del README —el texto no es la práctica— concede que todo esto no dice nada sobre si el Art. 230 se aplicó. Entonces: un lector de PDF con paciencia obtiene el 95 % del resultado, y el 5 % restante es un `assert`.

**La respuesta, en la medida en que es genuina.** El steelman se equivoca en un punto concreto y verificable: el lector de PDF con paciencia **no habría descubierto que a su PDF le faltan ocho cláusulas de la Constitución**. Yo lo descubrí en esta revisión con las herramientas de este repositorio, sobre las fuentes de este repositorio, en una tarde. El Art. 49 sin el derecho a intérprete y el Art. 33 sin el plazo de diez años son defectos invisibles a cualquier lectura, porque el texto truncado **sigue leyéndose como texto correcto** — ahí está el fragmento que falta del Art. 156, `recaudación y control corres- ponda`, cortado exactamente en un guion de división de sílabas. Nadie lo nota leyendo. Se nota contrastando.

Pero hay que ser preciso sobre **qué** hizo el trabajo, porque el repositorio lo atribuye mal. Lo encontró `cotejar.py` + `clasificar.py` + un MD5 + la disciplina de exigir dos copias. Nada de eso es Lean. De los hallazgos que el proyecto ha producido realmente —la doble impresión ordenada por el Artículo 2, que SAPI y TSJ son el mismo archivo, que Wikisource omite "o reelegida" en el artículo más citado del texto, y ahora los ocho fragmentos perdidos— **ninguno salió del núcleo de Lean**. Salieron de diffear con cuidado y de negarse a tratar una copia de conveniencia como una fuente.

Así que la respuesta honesta a "¿sirve?" es: **sirve la disciplina de procedencia, y no sirve mucho la formalización — todavía.** Lean está aportando hoy una comprobación de integridad (`numeracion_completa`), una descomposición de cadenas de 170 caracteres, y un marco de etiquetas que resulta ser útil para pensar aunque la mitad de las etiquetas esté mal puesta. Eso no es nada, pero no es lo que el README dice que es. Si la réplica llegara a ser real —entrada el texto de 1999, salida el texto vigente, cada paso con su Gaceta y el núcleo verificando la composición de las ediciones— la respuesta cambiaría, porque entonces habría un artefacto que ningún lector de PDF puede reproducir. Hoy ese artefacto no existe: existe una función que ignora su argumento.

---

## Lo más grave

**`VenLEAN/Const/Corpus.lean` publica ocho artículos de la Constitución a los que les falta texto, y el constructor de procedencia que llevan asignado dice que no difieren de nada.**

No es que el proyecto no lo supiera: `clasificar.py` los marcó `SUSTANTIVA`, una categoría que su propia documentación define como *"difieren las palabras — NO se puede codificar"* (`clasificar.py:15`) y que *"exige un facsímil"* (`clasificar.py:18`). Se codificaron igual. `generar_corpus.py:40` los reetiquetó al constructor `Cotejo.sinResolver`, cuya docstring en el archivo publicado dice *"El cotejo automático no concluye. NO significa que difieran"*. Y `COTEJO.md:155-169` convirtió esa relabelización en un argumento de prudencia epistémica, apoyado en una única verificación manual, generalizada a 47 casos.

El resultado es la configuración exacta que `README.md:58-61` identifica como la que destruiría el proyecto: una cifra con aspecto de hallazgo verificado —"los 350 artículos codificados, 260 corroborados"— construida sobre un dato que la propia herramienta había marcado como no publicable. El Art. 49 de la Constitución de Venezuela, en este repositorio, no contiene el derecho a intérprete, y el campo que debería avisarlo dice que no hay nada que avisar.

Lo que lo hace grave no es el bug de extracción: eso es inevitable y es la razón por la que existe `cotejar.py`. Es que **el pipeline tenía la señal y la capa de presentación la suprimió**. En un proyecto cuya única defensa es "nuestras etiquetas no son intercambiables", la etiqueta de abajo se usó para tapar el veredicto de la de arriba.

---

## Lo que el proyecto hace bien

Sin esto, los ataques de arriba no son creíbles.

1. **Todas las afirmaciones sobre base axiomática son exactas.** Las verifiqué ejecutando `lake build`. `Casos/002:72`, `Casos/003:51` y `Casos/004:79` dicen "ninguna" / "propext en la reproducción" y es literalmente lo que imprime el compilador: `does not depend on any axioms` para los siete teoremas de corpus, referencias y cadena; `[propext]` para `replay_articulo_230` y las descomposiciones. Un proyecto de formalización divulgativa que acierta en sus `#print axioms`, y que además razona por qué `sorryAx` y `Lean.ofReduceBool` serían descalificantes (`Articulo230.lean:111-126`), está por encima de la media del género por un margen amplio.

2. **El rechazo de `native_decide` es la decisión técnica correcta**, y la justificación dada (`Articulo230.lean:73-74`) es la razón correcta, no una racionalización. Pudo haber demostrado mucho más y más rápido aceptando un axioma de confianza en el compilador. No lo hizo.

3. **El límite del núcleo se publica en vez de disimularse.** `Corpus.lean:436-444` y `Casos/003:61-69` admiten que "ningún artículo está vacío" no es demostrable aquí. Lo comprobé: es verdad incluso en la formulación más barata, con `maxHeartbeats` a 2.000.000. Escribir "esta comprobación es por tanto Lectura, no Lean" sobre algo que nadie habría echado en falta es exactamente la conducta que el proyecto predica.

4. **`desde := 0` para las Disposiciones Transitorias.** `Referencias.lean:54-58` se niega a atribuir catorce referencias al Art. 350 porque sería *"un error de lectura con apariencia de dato"*. Es la frase más precisa del repositorio y la decisión más fácil de haber hecho mal. Que `generar_corpus.py` no aplique el mismo criterio es el defecto; el criterio en sí es ejemplar.

5. **`Referencias.lean:102-122`.** Es la mejor página del proyecto. Enumera los cinco pasos de la cadena de confianza, dice qué paso puede fallar, declara que solo el quinto es grado Lean, y escribe la frase que casi ningún proyecto de este tipo escribe: *"Decir 'Lean demostró que no hay referencias rotas en la Constitución' sería falso"*, seguida de la formulación correcta. La crítica de la sección 6 es que el README no usa esa formulación — no que el proyecto no la tenga.

6. **El autocotejo sobre el sobreclaim de facsímil.** Encontrar que tu propia "fuente escaneada" era un montaje con el cabezote pegado como imagen, abrir las páginas para comprobarlo en vez de confiar en la extracción, y después **dejar el error escrito en tres archivos** (`FUENTES.md:16-21`, `PROCEDENCIA.md:17-19`, `COTEJO.md:125`) con la justificación de que un proyecto sobre procedencia no puede borrar sus propios errores de procedencia — eso es lo que hace que valga la pena criticar este repositorio en serio en vez de descartarlo.

7. **El MD5 de SAPI.** Descubrir que dos "espejos oficiales" sirven el mismo archivo, y **restar** una fuente de la lista en vez de sumar confianza, es el instinto correcto operando en la dirección incómoda.

8. **El resultado negativo se publica como resultado.** `Casos/002:38-47`: no hay referencias rotas, y no por suerte sino porque el texto apenas usa referencias numéricas. Y la frase *"un proyecto que solo encuentra defectos no está midiendo, está acusando"* es la clase de calibración que, si se aplicara también a los 47 "sin resolver", habría evitado el problema de la sección anterior.

9. **La doble frontera, mantenida sin excepciones.** El texto no es la práctica. Lo repiten `README.md:63-67`, `CONTRIBUYE.md:66-68`, `Articulo230.lean:37`, `COTEJO.md:195`, y en ningún lugar del repositorio hay una sola frase que la cruce — ni en los titulares, ni en el caso del Art. 230, donde habría sido rentable cruzarla. Para este tema y este país, eso no es un detalle de estilo.

10. **`Casos/003:71-84`** anticipa y desarma el ataque "259 frente a 260": dos cifras, dos bases de comparación, declaradas en una tabla, con la razón de la diferencia. Fui a buscar esa contradicción y estaba ya explicada. Esa sección es el modelo de cómo deberían tratarse los 47.

---

### Lo mínimo que hay que arreglar antes de que cualquier cifra de este repositorio se cite en público

1. Aplicar `CORTE_FINAL` y un corte de encabezados en `generar_corpus.py`; regenerar. Se esperan ~296 `identico` y ~5 `mayusculas`.
2. Quitar las viñetas `- ` en `normalizar()` y recolapsar espacios en `clasificar.py:63`.
3. Partir `Cotejo.sinResolver` en `difiereSustantiva` / `ausente` / `sinResolver`, y reportar los ocho artículos truncados como lo que son: **defectos del texto base**, con issue y etiqueta.
4. Sacar la nota al pie `(Ver Enmienda…)` del campo `texto` — es aparato del editor de 2009, no texto de 1999.
5. Añadir el teorema que falta: que el Art. 230 de `Corpus` y el de `Articulo230` son la misma cadena. Hoy es falso, y Lean lo dice.
6. Borrar `hay_350_articulos` y `corroborados_son_260`, o reetiquetarlos: un enunciado generado a partir del dato que verifica no es una verificación.
7. Renombrar `replay_articulo_230` o hacerlo real. Mientras `aplicarSupresion` ignore su segundo argumento, "se deriva, no se afirma" no se puede escribir en el README.
8. Añadir la 18.ª referencia: Art. 205 → "artículo anterior". Es relativa, es invisible para la herramienta, y es la única que una renumeración rompería.

---

## Addendum: origen de los ocho truncamientos

*Añadido tras la revisión, a petición del proyecto: la pregunta es si el texto se perdió en la extracción (`pdf-to-md.py`) o si falta en el PDF mismo, porque de eso depende el arreglo.*

**Respuesta: falta en el PDF. La edición de la CEBM está defectuosa.** No es un problema de extracción, y volver a extraer no recupera nada.

### Veredicto por artículo

| Art. | Página en `cebm-reproduccion.pdf` | Mecanismo | Veredicto |
|---|---|---|---|
| 33 | corte 9 → 10 | salto de página | **ausente del PDF** — verificado visualmente |
| 49 | corte 13 → 14 | salto de página | **ausente del PDF** — verificado visualmente |
| 89 | corte 23 → 24 | salto de página | ausente del PDF — misma firma |
| 156 | corte 38 → 39 | salto de página | ausente del PDF — misma firma |
| 178 | corte 46 → 47 | salto de página | **ausente del PDF** — verificado visualmente |
| 187 | corte 50 → 51 | salto de página | ausente del PDF — misma firma |
| 270 | **p. 71, a media página** | fin de párrafo | **ausente del PDF** — verificado visualmente |
| 293 | corte 77 → 78 | salto de página | ausente del PDF — misma firma |

Verifiqué visualmente cuatro (49, 33, 178, 270), renderizando las páginas a 170 dpi y mirándolas. Los otros cuatro tienen la firma idéntica en la capa de texto y sus páginas no contienen ningún objeto donde pudieran esconderse glifos (abajo).

### La evidencia visual

**Art. 49 — el caso más barato de comprobar, como se pidió.** La página 13 termina impresa así:

> *3. Toda persona tiene derecho a ser oída en cualquier clase de proceso, con las debidas garantías y dentro del plazo razonable determinado legalmente por un tribunal competente, **independiente***

Y la página 14 **empieza impresa** así:

> ***4.** Toda persona tiene derecho a ser juzgada por sus jueces naturales…*

Entre una cosa y otra deberían ir 142 caracteres que no están impresos en ninguna de las dos páginas: *"e imparcial establecido con anterioridad. Quien no hable castellano, o no pueda comunicarse de manera verbal, tiene derecho a intérprete…"*. El numeral 3 del debido proceso queda cortado en el adjetivo, y **el derecho a intérprete no aparece en esta edición de la Constitución**.

**Art. 33.** La página 9 termina en *"deberán tener domicilio en Venezuela con residencia"* y la página 10 empieza, impresa, en *"El tiempo de residencia se reducirá a cinco años…"*. Faltan los 109 caracteres que cierran la frase: *"ininterrumpida de, por lo menos, diez años inmediatamente anteriores a la fecha de la respectiva solicitud."* La oración no cierra en el papel.

**Art. 178.** La página 46 termina en el numeral 3 (*"…en cuanto concierne a los inter"*) y la página 47 empieza, impresa, en el numeral **6**. Los numerales 4 y 5 de las competencias del Municipio —323 caracteres, incluida la educación preescolar y los servicios de integración familiar de la persona con discapacidad— no están impresos.

**Art. 270 — y este es el que descarta la hipótesis del salto de página como única causa.** A media página 71, impreso, se lee:

> *…para la elección de los jueces o juezas de la jurisdicción disciplinaria. **El Comité de Postulaciones***
>
> ***Artículo 271.** En ningún caso podrá ser negada la extradición…*

El artículo termina en mitad de un sintagma nominal y arranca el siguiente. Faltan 137 caracteres —*"Judiciales estará integrado por representantes de los diferentes sectores de la sociedad, de conformidad con lo que establezca la ley."*— en medio de la página, sin ningún corte que lo explique.

### Por qué no es un fallo de extracción

Tres comprobaciones independientes, todas en la misma dirección:

1. **La capa de texto del propio PDF tampoco los tiene.** Consultada con `page.get_text()` de PyMuPDF directamente, sin pasar por `pdf-to-md.py` ni por `pymupdf4llm`: las ocho frases no aparecen en ninguna de las 123 páginas. El fallo es anterior a cualquier herramienta de este repositorio.
2. **No hay dónde esconderse.** Las páginas afectadas (10, 14, 24, 39, 47, 51, 71, 78, 95, 96) tienen `imágenes=0`, `XObjects=0`, `dibujos vectoriales=0`. Son texto plano. No existe el mecanismo por el que unos glifos estarían dibujados pero no serían extraíbles — que sí existiría si fueran imagen, como el cabezote de Gaceta que `PROCEDENCIA.md` documenta.
3. **Se ven las páginas y no están.** Es la comprobación que zanja el asunto y es la que el proyecto ya aprendió a hacer cuando descubrió que su "facsímil" era un montaje.

### El alcance real: no son ocho sitios, son diez

Alineando el texto completo del PDF de la CEBM contra la edición del TSJ en los 122 cortes de página:

```
cortes de pagina analizados          : 122
cortes con perdida de texto          :  11  (dos de ellos son solo numeros de pagina)
caracteres perdidos, cortes evaluables: 1.561
cortes no evaluables                 :  30  (portada, anexo, paginas sin anclas localizables)
```

Además de los ocho artículos, hay **dos pérdidas más en las Disposiciones Transitorias**, que en `Corpus.lean` caen dentro del mazacote de 20.284 caracteres del Art. 350 y por eso nadie las vio:

- corte 94 → 95, **429 caracteres** — Transitoria Cuarta, régimen de la prestación de antigüedad. Es el origen del `"Durante este lapso, mientras no 4."` que aparece en el `texto` del Art. 350.
- corte 95 → 96, **120 caracteres** — Transitoria Cuarta, numeral 8, control de la Contraloría sobre el BCV. Es el origen del `"…en lo que se refiere a la La ley establecerá…"`.

Las 30 evaluaciones imposibles hacen que **1.561 caracteres y diez sitios sean una cota inferior**, no un total.

### La edición del TSJ no pierde nada

Comprobación inversa, para no acusar a la fuente equivocada: busqué todo fragmento presente en un artículo de la CEBM y ausente del mismo artículo en el TSJ. Hay tres (arts. 5, 332, 343) y **los tres existen en otro lugar del archivo del TSJ**: son desplazamientos a un artículo vecino causados por el orden de lectura a dos columnas, no pérdidas. El único artículo que no se extrae del TSJ es el **284**, y eso es un fallo del patrón de encabezado, no del documento.

Es decir: de las dos reproducciones oficiales, **una pierde texto constitucional y la otra no**.

### Qué implica para el arreglo

1. **`cebm-reproduccion.pdf` debe perder la condición de texto base.** `PROCEDENCIA.md:38` lo llama "Texto base" y al del TSJ "Útil. Edición distinta". La jerarquía está invertida: la base debe ser la edición que no pierde texto. O se cambia la base al TSJ, o se repara la CEBM desde el TSJ dejando cada reparación anotada y citada — pero entonces el "texto base" es un híbrido y hay que decirlo en todas partes donde hoy dice CEBM.
2. **Re-extraer no sirve de nada.** Ninguna mejora de `pdf-to-md.py`, ningún `--no-images`, ninguna versión de `pymupdf4llm` recupera glifos que no están dibujados.
3. **Esto es un hallazgo publicable sobre la propia fuente, y pertenece a `FUENTES.md`.** Una edición publicada por un organismo oficial del Estado venezolano, que es hoy uno de los dos PDF más accesibles de la Constitución, **omite el derecho a intérprete del Art. 49, el plazo de diez años del Art. 33 y dos competencias municipales del Art. 178**. Eso no es un detalle de procedencia: es el tipo de cosa para la que este proyecto dice existir. Etiqueta **Lectura**: las ausencias están verificadas por máquina y a la vista, pero afirmar que la *Gaceta Oficial* 5.908 sí trae ese texto se apoya en la edición del TSJ, y no hay facsímil que lo dirima.
4. **Y hay que decir lo que esto salva.** Los 260 (296 bien medidos) artículos `identico` no están tocados: el defecto vive exactamente donde las dos ediciones discrepaban, y el cotejo señaló los ocho sin excepción. El método funcionó. Lo que falló fue la capa que convirtió su veredicto en `sinResolver` y siguió adelante.

