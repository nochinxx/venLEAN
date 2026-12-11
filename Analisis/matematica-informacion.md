> **Etiqueta: Medición.** Todo número de este documento sale de un script
> reproducible que lee `fuentes/go-5908-2009/cebm-texto.md`. Ninguno es **Lean**:
> el núcleo no ha verificado nada de lo que sigue. Ninguno es **Lectura** en el
> sentido del repositorio: no son interpretaciones jurídicas. Son mediciones
> sobre el texto extraído, y heredan los límites de esa extracción —
> enumerados en el Apéndice A.
>
> Donde paso de medir a interpretar, lo marco **[Lectura]** en el propio párrafo.
> Donde una dirección de análisis no dio nada, lo digo y la cierro.

# Estructura medible de la CRBV: grafo, longitudes, fórmula y la edición de 2009

## 0. El objeto

El cuerpo de 1999 tal como se imprime en la G.O. 5.908, extraído artículo por
artículo y normalizado por `herramientas/cotejar.py`:

| Magnitud | Valor |
|---|---|
| Artículos | 350 (numeración 1–350, sin huecos — esto sí es **Lean**, ver `VenLEAN/Const/Corpus.lean`) |
| Caracteres en los 350 artículos | 220.233 |
| Caracteres del texto concatenado | 220.582 |
| Caracteres de disposiciones derogatoria, transitorias y final | 20.012 |
| Caracteres del preámbulo (excluido de las medidas) | ≈ 1.475 |
| Tokens de palabra en el cuerpo | 33.402 |
| Tipos (palabras distintas) | 4.100 |

Las nueve divisiones de primer nivel se recuperan exactamente, lo que es una
comprobación independiente de que la extracción no se descuadró:

| Título | Artículos | Rango | Caracteres | % del cuerpo | Mediana |
|---|---|---|---|---|---|
| I | 9 | 1–9 | 2.748 | 1,2 % | 303 |
| II | 9 | 10–18 | 5.882 | 2,7 % | 574 |
| III | 117 | 19–135 | 69.429 | 31,5 % | 519 |
| IV | 50 | 136–185 | 38.400 | 17,4 % | 537 |
| V | 113 | 186–298 | 69.565 | 31,6 % | 407 |
| VI | 23 | 299–321 | 16.617 | 7,5 % | 493 |
| VII | 11 | 322–332 | 6.074 | 2,8 % | 502 |
| VIII | 7 | 333–339 | 6.495 | 2,9 % | 759 |
| IX | 11 | 340–350 | 5.023 | 2,3 % | 371 |

Dos títulos — III (deberes, derechos humanos y garantías) y V (organización del
Poder Público Nacional) — concentran **230 de 350 artículos (65,7 %)** y
**63,1 % del texto**. Los otros siete títulos reparten el tercio restante.

---

## 1. El grafo de referencias: no es disperso, es de aristas sin etiqueta

### 1.1 Lo que hay

| Medida | Valor |
|---|---|
| Referencias numéricas a artículos en todo el documento | 17 |
| …dentro de los 350 artículos | 3 (Art. 36 → 33, Art. 37 → 33, Art. 74 → 236) |
| …en las disposiciones transitorias | 14 |
| Artículos que citan a otro por número | 3 de 350 (0,86 %) |
| Densidad del grafo dirigido en el cuerpo, 3 / (350 × 349) | 2,456 × 10⁻⁵ |
| Grado medio de salida | 0,00857 |

Para dar escala: un grafo dirigido de 350 nodos admite 121.800 aristas. Este
tiene tres. No hay ciclos, no hay componentes no triviales, no hay nada que
analizar como red.

### 1.2 Por qué "cero referencias rotas" dice muy poco

El repositorio registra 0 referencias rotas sobre 17. Conviene cuantificar
cuánta información aporta ese resultado. Si cada referencia fallara de forma
independiente con probabilidad *p*, observar 0 fallos en *n* intentos da una
cota superior al 95 %:

| *n* | Cota superior 95 % para *p* |
|---|---|
| 17 (documento completo) | **16,2 %** |
| 3 (solo el cuerpo) | **63,2 %** |

Es decir: el dato descarta tasas de rotura por encima de ~16 %, y nada más. No
es evidencia de que el texto esté bien referenciado; es evidencia de que **casi
no se referencia por número**. chiLEAN pudo informar 8 referencias rotas porque
el texto chileno sí usa referencias numéricas. Aquí ese chequeo es casi vacío, y
decirlo importa: es el tipo de número que se puede exhibir como logro sin que lo
sea.

### 1.3 Pero el documento sí está densamente conectado

La pregunta "¿artículos autocontenidos o documento en red?" tiene una respuesta
medible, y no es ninguna de las dos.

| Forma de remisión | Ocurrencias | Artículos que la usan |
|---|---|---|
| `ley` / `leyes` | **406** | 228 de 350 (65,1 %) |
| `la ley` | 304 | 199 |
| `esta Constitución` | 123 | 85 |
| `la Constitución` | 3 | 3 |
| `que establezca / determine / disponga / señale / fije la ley` | 50 | 45 |
| `las leyes` | 32 | 29 |
| `ley orgánica` | 23 | 23 |
| `tratados` | 23 | 22 |
| `en los términos` | 19 | 17 |
| `de acuerdo con la ley` | 11 | 10 |
| `reglamento` | 11 | 11 |
| `conforme a la ley` | 9 | 9 |
| **Referencia a un artículo por número** | **3** | **3** |

Y las instituciones, que el texto nombra en lugar de citar el artículo que las
crea (19 órganos rastreados):

| Órgano | Ocurrencias | Artículos |
|---|---|---|
| Asamblea Nacional | 126 | 82 |
| Presidente/a de la República | 68 | 46 |
| Tribunal Supremo de Justicia | 38 | 33 |
| Vicepresidente/a Ejecutivo/a | 31 | 21 |
| Poder Ciudadano | 20 | 12 |
| Alcalde/sa | 19 | 8 |
| Contraloría General | 17 | 12 |
| Fuerza Armada Nacional | 15 | 11 |
| Defensoría del Pueblo | 14 | 9 |
| Banco Central de Venezuela / Consejo Moral Republicano | 12 / 12 | 3 / 9 |
| Consejo Legislativo | 11 | 8 |
| Procuraduría General | 10 | 9 |
| Ministerio Público | 9 | 8 |
| Gobernador/a | 9 | 5 |
| Consejo Nacional Electoral | 8 | 4 |
| Consejo Federal de Gobierno | 6 | 3 |
| Consejo de Estado / Concejo Municipal | 3 / 1 | 3 / 1 |
| **Total** | **429** | 150 artículos tocan al menos uno |

**Aristas artículo → órgano: 287.** Frente a 3 aristas artículo → artículo.

Tres razones, todas calculadas:

- **135 : 1** — menciones de `ley` frente a referencias numéricas internas.
- **42 : 1** — autorreferencias globales (`esta Constitución` + `la Constitución`)
  frente a referencias a un artículo concreto. El documento se cita a sí mismo
  **como un todo**, nunca por partes.
- **96 : 1** — aristas nominales a órganos frente a aristas numéricas.

Y el dato que cierra la pregunta: solo **95 de 350 artículos (27,1 %)** no
contienen ni `ley`, ni `Constitución`, ni `reglamento`, ni un número de
artículo. El 72,9 % del articulado es **textualmente abierto**: no se puede
resolver sin un instrumento externo.

Así que la disyuntiva del enunciado — ¿disperso por buen diseño o disperso
porque remite a "la ley"? — se decide con números: **disperso porque remite**.
El grafo numérico está vacío mientras el grafo real tiene al menos 287 + 406
aristas; lo que falta no son las conexiones, son las **etiquetas resolubles por
máquina**.

### 1.4 Dos consecuencias, una de ellas útil para este proyecto

**Invariancia ante renumeración (medición).** Permutar los 350 números de
artículo deja intactas 33.385 de las 33.402 palabras del cuerpo y solo invalida
17 referencias. La numeración es un **índice externo**: sirve para citar la
Constitución desde afuera, no para que la Constitución se cite a sí misma. Es
una propiedad falsable — basta renumerar y contar qué enunciados cambian.

**Qué se puede verificar mecánicamente aquí (y qué no).** El chequeo de
referencias, que es lo primero que uno formaliza, es casi vacío sobre este
texto (§1.2). La superficie realmente verificable es otra: completitud de la
numeración, cotejo entre ediciones, replay de ediciones con su Gaceta. Esto
tiene consecuencia operativa para venLEAN: no vale la pena invertir en
infraestructura de grafo de referencias.

> **[Lectura]** La convención "remitir por nombre y a la ley" hace el texto
> robusto a la renumeración y frágil a la verificación automática. No afirmo que
> fuera un objetivo de diseño: no hay nada en el texto que lo establezca.

---

## 2. La distribución de longitudes: log-normal, y una mezcla de dos poblaciones

### 2.1 Forma global

| Estadístico | Valor |
|---|---|
| Media | 629,2 caracteres |
| Mediana | 476,5 |
| Desviación típica | 536,8 |
| Mínimo / Máximo | 58 (Art. 138) / 5.243 (Art. 156) |
| Percentil 90 / mediana | 2,40 |
| Percentil 99 | 2.631 |
| Gini | 0,384 |
| Asimetría / curtosis (crudas) | 3,44 / 19,55 |
| Asimetría / curtosis (en log) | 0,215 / 0,125 |
| μ, σ del log | 6,198 ; 0,685 |

Cola pesada, sí. Pero **no es una ley de potencias**, y eso se decide por ajuste,
no por impresión:

| Ajuste | log-verosimilitud | AIC | *p* de Kolmogorov–Smirnov |
|---|---|---|---|
| **log-normal** | −2.532,3 | **5.070,7** | **0,879** |
| gamma | −2.548,3 | 5.102,5 | 0,398 |
| exponencial | −2.571,7 | 5.147,5 | 1,1 × 10⁻⁶ |
| Pareto | −2.571,7 | 5.149,5 | 1,1 × 10⁻⁶ |
| Weibull | −2.621,1 | 5.248,1 | 3,2 × 10⁻²⁸ |
| normal | −2.696,1 | 5.396,2 | 2,5 × 10⁻⁹ |

ΔAIC(Pareto − log-normal) = **78,8**. Y las pruebas de normalidad sobre el
logaritmo no rechazan: Shapiro–Wilk *W* = 0,9948, *p* = 0,288; Anderson–Darling
*A*² = 0,410 contra un valor crítico al 5 % de 0,750. Sobre las longitudes
crudas, Shapiro rechaza de forma aplastante (*W* = 0,713, *p* = 4,5 × 10⁻²⁴).

**Las longitudes de artículo son log-normales.** Eso es lo que se espera de un
proceso multiplicativo de redacción —un artículo crece por subdivisión y
agregado de incisos, no por suma de unidades independientes— y es exactamente lo
contrario de la cola de potencias que generan los procesos de apego preferencial.

### 2.2 La cola es una sola cosa: enumeraciones

El 9,4 % de los artículos lleva enumeración ordinal interna (`1.`, `2.`, `3.`…).
Son 33 artículos con **265 ítems** enumerados en total, y explican la cola
completa:

| | Artículos-lista | Artículos en prosa |
|---|---|---|
| Número | 33 (9,4 %) | 317 (90,6 %) |
| Caracteres | 52.700 (**23,9 %** del cuerpo) | 167.533 |
| Mediana | 1.185 | 450 |
| Máximo | 5.243 | 1.651 |
| Asimetría | 1,64 | 1,20 |
| Shapiro sobre el log (*p*) | 0,741 | 0,110 |

- Mann–Whitney entre las dos poblaciones: *p* = 1,0 × 10⁻¹⁴.
- **Los 10 artículos más largos son, los diez, artículos-lista.**
- Ningún artículo en prosa pasa de 1.651 caracteres.

Las dos subpoblaciones son log-normales por separado y difieren por un factor
**2,63** en la mediana. La "cola pesada" del agregado es, literalmente, el
catálogo de competencias y atribuciones.

Los seis artículos más cortos y los seis más largos:

| Extremo | Art. | Caracteres | Inicio |
|---|---|---|---|
| ↓ | 138 | 58 | *Toda autoridad usurpada es ineficaz y sus actos son nulos.* |
| ↓ | 34 | 78 | *La nacionalidad venezolana no se pierde al optar o adquirir otra…* |
| ↓ | 212 | 126 | *Al texto de las leyes precederá la siguiente fórmula…* |
| ↓ | 215 | 136 | *La ley quedará promulgada al publicarse con el correspondiente "Cúmplase"…* |
| ↓ | 105 | 137 | *La ley determinará las profesiones que requieren título…* |
| ↓ | 133 | 139 | *Toda persona tiene el deber de coadyuvar a los gastos públicos…* |
| ↑ | 266 | 2.430 | *Son atribuciones del Tribunal Supremo de Justicia: 1. …* |
| ↑ | 167 | 2.583 | *Son ingresos de los Estados: 1. …* |
| ↑ | 281 | 2.677 | *Son atribuciones del Defensor o Defensora del Pueblo: 1. …* |
| ↑ | 236 | 3.100 | *Son atribuciones y obligaciones del Presidente o Presidenta…* |
| ↑ | 187 | 3.593 | *Corresponde a la Asamblea Nacional: 1. …* |
| ↑ | 156 | 5.243 | *Es de la competencia del Poder Público Nacional: 1. …* |

El artículo más corto del texto (138) es una regla de nulidad de una sola
oración; el más largo (156) es el reparto completo de competencias nacionales y
es **23 veces más largo que la mediana** y 90 veces más largo que el 138.

### 2.3 Orden y vecindad

| Medida | Valor |
|---|---|
| Autocorrelación lag-1 del log de longitud | 0,1038 |
| Nulo por permutación (20.000 réplicas) | media −0,0026 ; σ = 0,0533 |
| *p* de una cola | **0,024** |
| Spearman (número de artículo vs longitud) | ρ = 0,060 ; *p* = 0,27 |

Hay un agrupamiento positivo débil: artículos contiguos se parecen algo en
longitud, compatible con bloques temáticos. Es una prueba única con *p* = 0,024;
no la presentaría como resultado firme. Y no hay deriva a lo largo del documento:
los artículos del final no son ni más largos ni más cortos que los del principio.

La prueba de Kruskal–Wallis entre los nueve títulos da *H* = 17,44, *p* = 0,026
con 9 grupos. Sugerente, no concluyente.

---

## 3. Léxico: dirección cerrada por falta de control

Las medidas piden ser interpretadas contra una base, y la base no existe en
este repositorio. Reporto lo medido y cierro la dirección.

| Medida | Valor |
|---|---|
| Tokens / tipos | 33.402 / 4.100 |
| TTR global | 0,1227 |
| TTR a 10.000 tokens | 0,2161 |
| Hapax legomena | 2.004 (48,9 % de los tipos) |
| Heaps: *V* = *K N^β* | β = 0,755 ; *K* = 2,01 ; *R*² = 0,996 |
| Zipf: pendiente rango-frecuencia (rangos 1–1.000) | *s* = 0,956 ; *R*² = 0,991 |
| Hill (*x*min = 5) | α = 2,00 (896 tipos) |
| Entropía de unigrama de palabra | 8,73 bits |
| Entropía de unigrama de carácter | 4,18 bits |

**Por qué no concluyo nada de aquí:**

*Heaps.* El exponente depende del tamaño de la muestra, y lo medí:

| *N* | β | tipos |
|---|---|---|
| 2.000 | 0,827 | 698 |
| 5.000 | 0,814 | 1.357 |
| 10.000 | 0,796 | 2.161 |
| 20.000 | 0,775 | 3.211 |
| 33.402 | 0,755 | 4.100 |

β decrece monótonamente. Comparar 0,755 medido sobre 33 mil tokens con valores
de literatura medidos sobre millones no significa nada. Sin un corpus de control
en español del mismo tamaño y registro, **no hay afirmación posible**.

*Zipf.* *s* = 0,956 es el valor canónico. No hay desviación que explicar.

*Hill.* α ≈ 2,00 parece una constante bonita. No lo es: depende del corte.

| *x*min | 2 | 3 | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|---|
| α | 1,834 | 1,919 | **2,001** | 2,098 | 2,164 | 1,898 |

El 2,0007 del primer cálculo era un artefacto de elegir *x*min = 5. **Numerología
descartada.**

*Hapax.* Un 49 % de hapax es lo normal para cualquier texto de ~33 mil tokens.
No informa.

**Único contraste interno válido.** Dentro del texto sí puedo comparar las dos
poblaciones de §2.2 con el número de tokens igualado. (El primer intento usó
remuestreo *con* reemplazo desde pozos de tamaño distinto, lo que infla
artificialmente la diferencia: el pozo pequeño ofrece menos tipos. Corregido:
pozos igualados, muestreo sin reemplazo, más un diseño por bloques de artículos
enteros.)

| Diseño | TTR listas | TTR prosa | *d* de Cohen |
|---|---|---|---|
| (a) pozos igualados a 7.866 tokens, muestra de 3.933 sin reemplazo | 0,2902 ± 0,0042 | 0,3073 ± 0,0052 | −3,65 |
| (b) bloques de artículos enteros hasta 3.000 tokens | 0,3035 ± 0,0131 | 0,3203 ± 0,0099 | −1,45 (*p* = 1,5 × 10⁻⁸⁰) |
| Hapax (diseño b) | 0,6406 | 0,6576 | |
| Longitud media de palabra | 5,479 | 5,474 | |

Resultado, y va contra la intuición: **las enumeraciones son léxicamente menos
diversas que la prosa**, no más. Un catálogo de atribuciones repite su andamiaje
(*"Son atribuciones de…"*, *"El régimen y administración de…"*) con más
insistencia que la prosa normativa repite la suya. El efecto es pequeño pero
consistente en los dos diseños.

---

## 4. Redundancia: fórmula, dobletes y aporte marginal

Aquí sí hay estructura medible, porque las comparaciones son internas y no
necesitan corpus externo.

### 4.1 Compresión y sus nulos

| Texto | bits por carácter |
|---|---|
| Cuerpo tal cual | **1,856** |
| Palabras permutadas al azar (conserva el histograma de palabras) | 2,290 |
| Caracteres permutados al azar (conserva solo el histograma de letras) | 4,437 |

Descomposición: la identidad de las palabras aporta 4,437 − 2,290 = **2,147
bits/carácter**; todo lo que vive **por encima** de la palabra —orden, sintaxis,
fórmula repetida— aporta 2,290 − 1,856 = **0,434 bits/carácter**, el **19,0 %**
de la línea base de palabras permutadas.

La curva no ha convergido, así que no doy una tasa de entropía absoluta:

| Fracción del texto | 5 % | 10 % | 25 % | 50 % | 100 % |
|---|---|---|---|---|---|
| Caracteres | 11.029 | 22.058 | 55.145 | 110.291 | 220.582 |
| bits/carácter | 3,061 | 2,656 | 2,306 | 2,103 | 1,856 |

### 4.2 Cuánto del texto es fórmula

Cobertura de tokens que caen dentro de algún *n*-grama que aparece **al menos
dos veces** en el cuerpo:

| *n* | *n*-gramas distintos | repetidos | cobertura de tokens | el más frecuente |
|---|---|---|---|---|
| 3 | 24.552 | 3.364 | **59,7 %** | *de la república* (145) |
| 4 | 28.673 | 2.183 | 40,9 % | *presidente o presidenta de* (70) |
| 5 | 30.695 | 1.421 | 28,1 % | *presidente o presidenta de la* (69) |
| 6 | 31.755 | 951 | 19,9 % | *presidente o presidenta de la república* (65) |
| 8 | 32.747 | 475 | **10,4 %** | *por el presidente o presidenta de la república* (10) |

**Uno de cada diez tokens del articulado está dentro de una secuencia de ocho
palabras que se repite literalmente.** Otras fórmulas de la cabeza del
*ranking*: *de conformidad con la ley* (35), *vicepresidente ejecutivo o
vicepresidenta ejecutiva* (29), *esta constitución y en la ley* (15), *de las dos
terceras partes de sus integrantes* (7).

### 4.3 El doblete de género, medido

La CRBV 1999 duplica sistemáticamente el género gramatical. Eso es
cuantificable. Detecto pares `X o Y` donde *Y* es el femenino morfológico de *X*
(`Presidente o Presidenta`, `ciudadano o ciudadana`, `Defensor o Defensora`,
`los o las`, `Alcalde o Alcaldesa`):

| Medida | Valor |
|---|---|
| Dobletes | **378** |
| Formas distintas | 91 |
| Artículos con al menos uno | 142 de 350 (40,6 %) |
| Caracteres del miembro femenino | 3.301 |
| Caracteres del femenino + el conector " o " | 4.435 |
| Fracción del cuerpo | **2,01 %** |
| Caracteres de los dobletes completos (`M o F`) | 7.669 |

Los más frecuentes: *Presidente o Presidenta* (83), *los o las* (23+8),
*Ministros o Ministras* (20), *funcionarios o funcionarias* (14), *diputados o
diputadas* (13), *designado o designada* (12), *Contralor o Contralora* (9),
*Defensor o Defensora* (8), *elegidos o elegidas* (8).

Y el efecto colateral que no esperaba. En el *ranking* de frecuencias, la
conjunción **`o` es la sexta palabra más frecuente del articulado, con 867
apariciones** — por delante de `en`, `las` y `a`. De esas 867, **378 (43,6 %)**
son conectores de doblete de género. La convención de género reordena la
distribución de frecuencias de palabras función del documento. Es un resultado
limpio: una decisión normativa deja una firma estadística medible en el léxico.

Coste informacional del doblete, y aquí la cosa se vuelve interesante: quitar el
miembro femenino ahorra **4.435 caracteres** del texto plano (2,01 %) pero solo
**412 bytes** del texto comprimido (0,81 % de 51.164). El doblete cuesta
**0,093** bytes comprimidos por carácter frente a **0,232** del promedio del
documento: es **2,5 veces más comprimible que el texto medio**. En términos
informacionales es casi pura redundancia. En términos normativos no lo es en
absoluto. **La teoría de la información mide la sorpresa, no la intención** — y
este es el ejemplo más nítido del documento.

### 4.4 Qué artículos son formulaicos y cuáles no

Para cada artículo calculo su **aporte marginal**: C(cuerpo) − C(cuerpo sin ese
artículo), con LZMA. Mide cuántos bytes comprimidos del artículo **no** son
predecibles desde el resto del texto.

El aporte marginal es casi lineal en la longitud (pendiente 0,2078 bytes por
carácter, *R*² = 0,938; restringido a artículos de longitud mediana o mayor,
0,2155 y *R*² = 0,928). Comparar densidades sin corregir premia a los artículos
cortos por puro gasto fijo, así que miro el **residuo** de esa regresión.

Más formulaicos (residuo más negativo: dicen poco que el resto no diga ya):

| Art. | Marginal (bytes) | Caracteres | Residuo | Materia |
|---|---|---|---|---|
| 336 | 352 | 2.141 | −89,8 | Jurisdicción constitucional del TSJ |
| 281 | 468 | 2.677 | −85,2 | Atribuciones del Defensor del Pueblo |
| 296 | 228 | 1.512 | −83,1 | Consejo Nacional Electoral |
| 289 | 212 | 1.429 | −81,8 | Atribuciones de la Contraloría |
| 73 | 104 | 892 | −78,2 | Referendos |
| 162 | 148 | 1.082 | −73,7 | Legisladores estadales |
| 74 | 204 | 1.342 | −71,7 | Referendos abrogatorios |
| 71 | 108 | 879 | −71,5 | Referendos consultivos |

Menos formulaicos (vocabulario propio):

| Art. | Marginal (bytes) | Caracteres | Residuo | Materia |
|---|---|---|---|---|
| 156 | 1.240 | 5.243 | +153,6 | Competencias del Poder Público Nacional |
| 178 | 528 | 2.071 | +100,8 | Competencias del Municipio |
| 11 | 440 | 1.651 | +100,1 | Espacio insular (nombres de archipiélagos) |
| 44 | 484 | 1.872 | +98,1 | Libertad personal |
| 13 | 272 | 1.027 | +61,7 | Territorio, inalienabilidad |
| 305 | 316 | 1.255 | +58,3 | Producción agroalimentaria |
| 9 | 124 | 354 | +53,6 | Idiomas |
| 153 | 272 | 1.069 | +53,0 | Integración latinoamericana |

Nótese que la categoría "artículo-lista" **se parte en dos** según esta medida.
Las listas de *materias* (156, 178) son las más informativas del documento: cada
ítem introduce un campo temático nuevo. Las listas de *atribuciones sobre
órganos* (336, 281, 296, 289) son las más formulaicas: repiten la plantilla
*"Son atribuciones de X: 1. … 2. …"* con un vocabulario procedimental compartido.
Los artículos de referendo (71, 73, 74) son el caso extremo: tres artículos
consecutivos que reutilizan casi el mismo mecanismo con el sujeto cambiado.

> **[Lectura]** Que "aporte marginal bajo" signifique "redacción plantillada" es
> una interpretación. Lo medido es predictibilidad por un compresor, no estilo.

---

## 5. La enmienda de 2009 como evento informacional

### 5.1 La medición, con el ruido editorial retirado

Hay una trampa que hay que desarmar antes de medir. El cuerpo de 1999 impreso en
la G.O. 5.908 lleva, al pie de cada artículo enmendado, la nota que ordena el
Art. 2 de la propia Enmienda: *"(Ver Enmienda Nº 1 de fecha 15 de febrero de
2009)"*. Esa nota no es texto de 1999 ni texto enmendado: es aparato editorial.
Si no se retira, la distancia de edición medida es **567 caracteres** en lugar de
252 — una inflación de **2,25×**. (El Art. 192 además absorbe el encabezado de la
"Sección segunda" por la forma del patrón de extracción; también se retira.)

Con el ruido fuera, comparando la primera aparición de cada artículo contra la
versión del anexo:

| Art. | Car. 1999 | Car. 2009 | Borrados | Insertados | Palabras borradas | Cadena suprimida |
|---|---|---|---|---|---|---|
| 160 | 444 | 388 | 56 | **0** | 11 | *, de inmediato y por una sola vez, para un nuevo período* |
| 162 | 1.031 | 989 | 42 | **0** | 6 | * por dos períodos consecutivos como máximo* |
| 174 | 453 | 397 | 56 | **0** | 11 | *, de inmediato y por una sola vez, para un nuevo período* |
| 192 | 181 | 139 | 42 | **0** | 6 | * por dos períodos consecutivos como máximo* |
| 230 | 172 | 116 | 56 | **0** | 11 | *, de inmediato y por una sola vez, para un nuevo período* |
| **Total** | | | **252** | **0** | **45** | |

| Razón | Valor |
|---|---|
| Caracteres editados / documento (240.594) | 0,105 % = **1.047 ppm** |
| Caracteres editados / cuerpo (220.582) | 0,114 % |
| Artículos tocados / 350 | 1,43 % |
| **Inserciones** | **0** |

Nota sobre un número que circula en las notas internas: la supresión del Art.
230 son **11 palabras y 56 caracteres**, no cinco palabras. La cadena es *"de
inmediato y por una sola vez, para un nuevo período"* más la coma inicial.

**Longitud de descripción.** Toda la enmienda se describe como: *borrar la cadena
S₁ (56 car.) de los artículos 160, 174 y 230; borrar S₂ (42 car.) de los
artículos 162 y 192.* Eso son 98 caracteres de contenido más cinco direcciones de
≈9 bits: **≈104 bytes**, frente a los **51.164 bytes** del cuerpo comprimido con
LZMA. El parche es **0,20 %** de la descripción comprimida del documento.

### 5.2 La pregunta difícil: ¿se puede formalizar la desproporción?

El encargo pregunta si la intuición "cambio semántico enorme / cambio sintáctico
mínimo" se puede formalizar, o si es solo retórica. Mi respuesta es que **se
puede formalizar en parte, y la parte formalizable es más fuerte que la
intuición de la que parte** — pero no toma la forma de una razón entre dos
números.

**Lo que sí es formal (1): la edición es puramente sustractiva.** 252 borrados,
**0 inserciones**. Si se codifica el articulado como una conjunción de
restricciones, eliminar conjuntos solo puede **ampliar** el conjunto de modelos:
M(1999) ⊆ M(2009). Es una afirmación de retículo, no una opinión, y el hecho que
la sostiene —cero inserciones— es mecánicamente comprobable y **codificable en
Lean**. (La parte que es **[Lectura]** es que cada cadena suprimida funcionaba
como restricción y no como permiso: suprimir un *"no"* fortalecería en vez de
debilitar. Aquí las cadenas suprimidas son cláusulas adverbiales limitativas, y
leerlas así es juicio humano.)

**Lo que sí es formal (2): la razón que se pide no es grande, es indefinida.**
Codifíquese, para un cargo, el conjunto *T* ⊆ ℕ de números de mandatos
consecutivos que una misma persona puede ocupar.

- Texto de 1999, Art. 230: hay una cota explícita. sup *T* = 2, *T* **finito**.
- Texto de 2009: no hay cota de ninguna clase. *T* = ℕ, **infinito numerable**.

Entonces: la medida sintáctica de la edición está acotada (252 caracteres, 1.047
ppm), y la medida del conjunto de modelos inducido **no lo está** — pasa de
finito a infinito. No se puede formar una razón porque el denominador no es un
número. Eso es precisamente el contenido matemático de la intuición: las dos
magnitudes son **inconmensurables**, y por eso no existe "el factor" por el cual
el cambio semántico supera al sintáctico.

Dicho de otro modo: 56 caracteres convirtieron un predicado acotado —decidible
por enumeración finita— en uno no acotado. La diferencia no es de grado.

**Lo que es solo retórica, y lo digo:** cualquier intento de poner un número al
"tamaño del cambio semántico" en general. La cardinalidad del conjunto de
modelos funciona para *esta* edición porque lo suprimido era una cota numérica.
No es una medida general de impacto semántico, y no la presento como tal. Si se
suprimieran 56 caracteres de la cláusula de idiomas del Art. 9, el conjunto de
modelos de la codificación también cambiaría, y no habría nada que decir sobre
cardinalidades.

### 5.3 Un hallazgo que no esperaba: la enmienda es exhaustiva y no innova

Censo de **todos** los artículos del cuerpo de 1999 que mencionan reelección:

| Art. | ¿Enmendado en 2009? | Fórmula de 1999 |
|---|---|---|
| 160 | sí | *podrá ser reelegido o reelegida, de inmediato y por una sola vez, para un nuevo período* |
| 174 | sí | ídem |
| 230 | sí | *puede ser reelegido o reelegida, de inmediato y por una sola vez…* |
| 162 | sí | *pudiendo ser reelegidos o reelegidas por dos períodos consecutivos como máximo* |
| 192 | sí | ídem |
| **273** | **no** | ***pudiendo ser reelegido o reelegida*** — sin límite alguno |

Son **seis** artículos, y los cinco enmendados son exactamente los cinco que
llevaban límite. El sexto, el Art. 273 (presidencia rotatoria del Consejo Moral
Republicano, períodos de un año), **ya permitía reelección sin límite en 1999** y
no se tocó.

Dos consecuencias medibles:

1. **La enmienda es exhaustiva respecto de su fórmula.** No quedó ningún límite
   de reelección expresado con el verbo *reelegir* en el texto vigente. Antes:
   tres redacciones distintas de límite (*"por una sola vez, para un nuevo
   período"*, *"por dos períodos consecutivos como máximo"*) más una de
   reelección sin límite. Después: **cero** redacciones de límite y **seis**
   de reelección sin límite.
2. **La enmienda no inventó una redacción.** El texto resultante de los cinco
   artículos converge a la plantilla que el Art. 273 ya traía. Formalmente, la
   edición es una **normalización hacia una plantilla preexistente en el mismo
   documento**, no la introducción de una forma nueva. Esto refuerza §5.2(1): no
   hay texto nuevo en ninguna parte.

Y lo que la enmienda **no** tocó, porque usa otro dispositivo. El texto de 1999
limita la permanencia de los cargos designados con una fórmula distinta,
*"un único período de N años"*:

| Art. | Cargo | Fórmula |
|---|---|---|
| 264 | Magistrados del TSJ | *un único período de doce años* |
| 280 | Defensor o Defensora del Pueblo | *un único período de siete años* |

Esos dos siguen en pie. Ningún artículo del cuerpo usa la fórmula *"no podrán
ser reelegidos"*: la limitación de los cargos designados se expresa siempre como
unicidad del período, nunca como prohibición de reelección.

> **[Lectura]** Que *"un único período"* y *"reelegible por una sola vez"* sean
> dos dispositivos para la misma función —limitar permanencia— es una lectura
> jurídica. Lo medido es que son dos **familias de cadenas disjuntas**, que la
> enmienda de 2009 agotó una y no tocó la otra, y que la frontera entre ellas
> coincide con la frontera entre cargos de elección popular y cargos designados.
> Esa coincidencia es un hecho del texto; su significado, no.

---

## 6. Numerología descartada

Para que quede por escrito qué miré y decidí no reportar como estructura:

| Patrón | Veredicto |
|---|---|
| Hill α = 2,0007 | **Artefacto** del corte *x*min = 5. Varía 1,83–2,16 (§3). |
| Zipf *s* = 0,956 ≈ 1 | **Esperado**, no hallazgo. Zipf es robusto en cualquier corpus. |
| Heaps β = 0,755 | **No interpretable** sin control de tamaño. β cae con *N* (§3). |
| 49 % de hapax | **Normal** para 33 mil tokens. |
| "350 artículos", "26 constituciones" | **Nada**. Números redondos sin estructura. |
| Cero referencias rotas | **Casi vacío**: solo descarta tasas > 16 % (§1.2). |
| "o" como sexta palabra más frecuente | **Sí es hallazgo**, porque se explica: 43,6 % son dobletes de género (§4.3). |
| Primer dígito de los números de artículo | **Descartado**: uniforme 1–350 por construcción, no hay Benford que probar. |

---

## Apéndice A — Límites de estas mediciones

1. **Una sola edición.** Todo sale de `cebm-texto.md`, normalizado por
   `cotejar.py`. El cotejo contra la edición del TSJ da 260 de 350 artículos
   idénticos; el resto difiere en mayúsculas y tipografía (ver `COTEJO.md`). Las
   longitudes llevan por tanto un error de unos pocos caracteres por artículo.
   Ninguna conclusión de este documento depende de esa precisión, salvo las
   cifras exactas de §5.1, que están en el bloque de artículos coincidentes.
2. **No hay facsímil.** Las dos ediciones son reproducciones tipográficas
   oficiales, no la Gaceta. Si ambas comparten un error, estas mediciones lo
   heredan.
3. **Preámbulo y disposiciones excluidos** de las medidas de los 350 artículos.
   Se cuentan aparte: 1.475 y 20.012 caracteres.
4. **Artefactos de extracción detectados y corregidos**, dejados constar porque
   son el tipo de error que produce números creíbles y falsos:
   - `[IVXLC]+` con `IGNORECASE` y sin `\b` final casaba dentro de palabras en
     prosa (*"título civil"* → título "C"), y reasignaba artículos a títulos
     ajenos. Corregido: los nueve rangos de título se recuperan exactos (§0), lo
     que sirve de verificación.
   - `\bleyes?\b` casa *"leye"*/*"leyes"*, **no** *"ley"*. Subcontaba las
     remisiones a la ley en un factor de 8,5 (48 en vez de 406).
   - `es_femenino_de` sin la regla `-e → -a` perdía *Presidente o Presidenta*, el
     doblete más frecuente del texto (378 en vez de 292).
   - El remuestreo con reemplazo desde pozos desiguales inflaba *d* de Cohen de
     −1,45 a −9,16 en §3.
   - La nota al pie del Art. 2 de la Enmienda infla la distancia de edición de
     252 a 567 caracteres (§5.1).
5. **La compresión no es la entropía.** LZMA da una cota superior a la
   complejidad de Kolmogorov, no la tasa de entropía del español jurídico. Todas
   las afirmaciones de §4 son relativas a nulos calculados sobre el mismo texto
   con el mismo compresor; ninguna es absoluta.
6. **Nada de aquí es Lean.** Lo único verificado por el núcleo sobre este corpus
   sigue siendo lo que dice `VenLEAN/Const/Corpus.lean`: 350 artículos, numeración
   1–350 sin huecos ni repeticiones, y el recuento de artículos corroborados por
   las dos ediciones.

---

## Apéndice B — Código

Cuatro scripts en `herramientas/`. Cada uno escribe su JSON en
`fuentes/go-5908-2009/`, y todos reutilizan la extracción de `cotejar.py`, de
modo que ninguna medición vuelve a parsear el PDF por su cuenta.

```bash
conda run -n agent python herramientas/analisis_estructura.py  # -> analisis-estructura.json
conda run -n agent python herramientas/analisis_forma.py       # -> analisis-forma.json
conda run -n agent python herramientas/analisis_lexico.py      # -> analisis-lexico.json
conda run -n agent python herramientas/analisis_enmienda.py    # -> analisis-enmienda.json
```

| Script | Secciones que produce |
|---|---|
| `analisis_estructura.py` | §0, §1.1, §1.3, §2.1, §2.3, §3 (tabla base), §4.1 |
| `analisis_forma.py` | §2.2, §1.3 (grafo nominal), §4.2, §4.3, §2.3 |
| `analisis_lexico.py` | §3 (controles de Heaps y listas vs prosa), §4.1 (nulos), §5.3 |
| `analisis_enmienda.py` | §5.1, §4.4 |

Orden: `analisis_enmienda.py` lee `analisis-estructura.json`, así que
`analisis_estructura.py` va primero.

Las tres funciones que cargan el peso de las conclusiones, por si se quieren
auditar sin clonar el repositorio:

```python
# §4.4 — aporte marginal: bytes comprimidos que el artículo n añade al corpus.
def comp(b: bytes) -> int:
    return len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME))

c_todo = comp(cuerpo.encode("utf-8"))
for n in range(1, 351):
    resto = " ".join(arts[k]["texto"] for k in range(1, 351) if k != n)
    marginal[n] = c_todo - comp(resto.encode("utf-8"))
# y después: residuo de la regresión marginal ~ longitud, porque la relación
# es casi lineal (R^2 = 0,938) y comparar densidades crudas premia a los cortos.
```

```python
# §4.3 — doblete de género: Y debe ser el femenino morfológico de X.
def es_femenino_de(m: str, f: str) -> bool:
    m_, f_ = m.lower(), f.lower()
    if m_ == f_:
        return False
    return (f_ == m_ + "a"                                 # sufijo -a (un -> una)
            or (m_.endswith("o")  and f_ == m_[:-1] + "a")  # ciudadano -> ciudadana
            or (m_.endswith("or") and f_ == m_ + "a")       # Defensor  -> Defensora
            or (m_.endswith("e")  and f_ == m_[:-1] + "a")  # Presidente-> Presidenta
            or (m_.endswith("os") and f_ == m_[:-2] + "as") # los       -> las
            or (m_ == "el" and f_ == "la")
            or (m_.endswith("e")  and f_ == m_ + "sa"))     # alcalde   -> alcaldesa

PAT_DOBLETE = re.compile(r"\b([A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,})\s+o\s+"
                         r"([A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,})\b")
```

```python
# §5.1 — la edición de 2009, con el aparato editorial retirado antes de medir.
PAT_NOTA = re.compile(r"\s*\(Ver Enmienda N[º°o]?\s*1[^)]*\)", re.IGNORECASE)
PAT_SECCION = re.compile(r"\s*Secci[óo]n\s+\w+:.*$", re.IGNORECASE | re.DOTALL)

def limpiar(t: str) -> str:
    return PAT_SECCION.sub("", PAT_NOTA.sub("", t)).strip()

# La primera aparición del artículo es el cuerpo de 1999; la segunda, el anexo
# de la Enmienda. Que haya dos es lo que ordena el Art. 2 de la propia Enmienda.
for n in (160, 162, 174, 192, 230):
    a, c = limpiar(aparic[n][0]), limpiar(aparic[n][1])
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(
            None, a, c, autojunk=False).get_opcodes():
        ...  # borrados += i2-i1 si op in (delete, replace); insertados += j2-j1
```

Semillas fijas en todos los remuestreos (`default_rng(0)`, `(7)`, `(11)`), de
modo que las cifras de §2.3, §3 y §4.1 se reproducen bit a bit.
