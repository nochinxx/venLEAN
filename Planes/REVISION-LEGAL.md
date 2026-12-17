> **Etiqueta: Ensayo.** Revisión de riesgo encargada por el proyecto antes de
> ejecutar el método sobre ninguna persona. **No es asesoría jurídica** y su
> autor no es abogado venezolano. Antes de publicar sobre una persona viva con
> nombre y apellido, esto debe pasar por un abogado con ejercicio en Venezuela.
>
> Las citas llevan su nivel de verificación. Las marcadas como no verificadas
> **no deben citarse** en ningún otro documento del repositorio hasta
> comprobarlas contra el original.

# Revisión legal y ética del método `Planes/` — antes de correrlo sobre una persona real

**Fecha:** 17-12-2026
**Alcance:** `Planes/METODO.md`, `Planes/esquema/afirmacion.json`, `herramientas/validar_perfil.py`.
**Qué es esto:** una revisión de riesgo, no asesoría jurídica. No soy abogado venezolano y no hay relación profesional aquí. Antes de publicar sobre una persona viva con nombre y apellido, esto debe pasar por un abogado con ejercicio en Venezuela.

---

## 0. Cómo leer las citas de este documento

El proyecto tiene una norma: una cita no verificada es peor que ninguna. La aplico a mí mismo. Tres niveles:

| Nivel | Significa |
|---|---|
| **Primaria** | Tengo el documento y la cita es textual de él |
| **Secundaria** | La cita viene de un resumen o reproducción de tercero, no del original |
| **No verificada** | Lo menciono porque importa, pero **no pude comprobarlo** |

Las citas del **Código Penal** de este documento son **primarias pero de transcripción**: provienen de un PDF que se presenta como el texto de la G.O. 5.768 Ext. del 13-04-2005 (`vertic.org/media/National Legislation/Venezuela/VE_Codigo_Penal.pdf`, descargado 17-12-2026, 93 págs.). Por la propia disciplina de `FUENTES.md`, **una transcripción no es un facsímil**. `FUENTES-LEYES.md` registra que existe facsímil a 200 dpi de las G.O. 5.763 y 5.768. **Nada de lo que este repositorio publique citando el Código Penal debería salir sin cotejo contra ese facsímil.**

> **Addendum posterior:** esa advertencia dejó de ser formal. El cotejo pendiente
> destapó una discordancia real entre el texto de 2005 y una nulidad parcial
> dictada en 2003. Ver [§A.3](#a3-y-una-discordancia-que-el-cotejo-pendiente-destapa).

---

## 1. Difamación e injuria: qué son exactamente los delitos

### 1.1 Los tipos

**Difamación — Art. 442 CP** (primaria, transcripción):

> *«Quien comunicándose con varias personas, reunidas o separadas, hubiere imputado a algún individuo un hecho determinado capaz de exponerlo al desprecio o al odio público, u ofensivo a su honor o reputación, será castigado con prisión de un año a tres años y multa de cien unidades tributarias (100 U.T.) a un mil unidades tributarias (1.000 U.T.).*
>
> *Si el delito se cometiere en documento público o con escritos, dibujos divulgados o expuestos al público, o con otros medios de publicidad, la pena será de dos años a cuatro años de prisión y multa de doscientas unidades tributarias (200 U.T.) a dos mil unidades tributarias (2.000 U.T.).»*

Elementos: (i) comunicación con **varias** personas; (ii) imputación de un **hecho determinado**; (iii) idoneidad del hecho para exponer al desprecio/odio o para ofender honor o reputación.

**Un repositorio público en GitHub cae de lleno en el segundo aparte.** «Escritos divulgados o expuestos al público… u otros medios de publicidad» describe exactamente lo que el método produce. El tipo base no aplica: aplica el agravado, **2 a 4 años**.

**Injuria — Art. 444 CP**: ofender «de alguna manera el honor, la reputación o el decoro» sin imputar hecho determinado; 6 meses a 1 año, y **1 a 2 años** si se usan los medios del primer aparte del 442. Lo relevante del 444 para este método es que **no hace falta imputar un hecho**: una valoración basta. Es la razón por la que la lista `VALORATIVAS` del validador es una buena idea — y la razón por la que ser una lista negra de 40 palabras es insuficiente (§5.2).

### 1.2 El parágrafo único: el repositorio es la prueba

Tanto el 442 como el 444 llevan el mismo parágrafo:

> *«En caso de que la difamación se produzca en documento público o con escritos, dibujos divulgados o expuestos al público o con otros medios de publicidad, se tendrá como prueba del hecho punible y de la autoría, el ejemplar del medio impreso…»*

Traducido al contexto: **el repositorio mismo constituye prueba del hecho y de la autoría.** Sumado a un historial de `git` firmado con nombre real, la carga probatoria de un querellante sobre el *qué* y el *quién* es prácticamente nula. Toda la defensa tiene que estar en el *contenido*, porque no va a estar en la prueba.

No propongo seudónimo ni autoría oculta. Aparte de que sería exactamente lo contrario de publicar con responsabilidad, el **Art. 57 CRBV** dice *«No se permite el anonimato»*. La conclusión correcta es la inversa: como la autoría es indiscutible, **cada afirmación tiene que poder sostenerse sola**.

### 1.3 ¿Penal, civil, o ambos? — Ambos, y en paralelo

- **Penal:** Arts. 442-450 CP.
- **Civil:** **Arts. 1.185 y 1.196 del Código Civil** (secundaria). El 1.185 es la norma general del hecho ilícito; el 1.196 extiende la reparación al **daño moral** y menciona expresamente el *«atentado a su honor»* y a la reputación. El monto lo fija el juez discrecionalmente. No hay tope legal.

Un mismo texto puede generar querella penal **y** demanda civil por daño moral. El estándar interamericano empuja a que sólo quede la vía civil (§3), pero en el derecho venezolano vigente **coexisten**.

### 1.4 Quién puede acusar, y en cuánto tiempo

**Art. 449 CP:** los delitos del capítulo *«no podrán ser enjuiciados sino por acusación de la parte agraviada o de sus representantes legales»* — **acción privada**. El Ministerio Público no actúa de oficio. Esto es una protección real: exige que el ofendido personalmente impulse el proceso.

Dos salvedades importantes:

- Si el agraviado muere antes de accionar, **o si la ofensa es a la memoria de un muerto**, pueden querellar cónyuge, ascendientes, descendientes, hermanos, sobrinos, afines en línea recta y herederos inmediatos. **El método no deja de tener riesgo porque el sujeto haya fallecido.**
- **Art. 450:** la acción prescribe en **1 año** (difamación) y **6 meses** (injuria), y *«cualquier actuación de la víctima en el proceso interrumpirá la prescripción»*.

> ⚠ **Pero cuidado con la prescripción.** En *Álvarez Ramos* la condena venezolana fue por **«difamación agravada continuada», «artículo 444 en relación con el artículo 99»** del código anterior (Álvarez Ramos §51 — primaria). El **Art. 99 CP** considera un solo hecho punible varias violaciones de la misma norma aunque sean en fechas distintas, *«pero se aumentará la pena de una sexta parte a la mitad»*. Si un repositorio permanece en línea y se actualiza por *commits*, un tribunal podría construirlo como publicación continuada, lo que mueve el cómputo de la prescripción y **aumenta la pena**. **No encontré jurisprudencia venezolana sobre publicación permanente en internet y prescripción. Esto queda como incertidumbre abierta, no como conclusión.**

*(Nota de numeración: la reforma de 2005 renumeró. En el código anterior difamación era el Art. 444 e injuria el 446. La jurisprudencia previa a 2005 — incluida la condena de Álvarez — cita esos números. No confundirlos al citar.)*

### 1.5 La *exceptio veritatis*: la respuesta es «no, salvo en tres casos»

Esta es la pregunta central del encargo, y la respuesta es peor de lo que suele asumirse.

**Art. 443 CP** (primaria, transcripción):

> *«Al individuo culpado del delito de difamación no se le permitirá prueba de la verdad o notoriedad del hecho difamatorio, sino en los casos siguientes:*
>
> *1. Cuando la persona ofendida es algún funcionario público y siempre que el hecho que se le haya imputado se relacione con el ejercicio de su ministerio; salvo, sin embargo, las disposiciones de los artículos 222 y 226.*
>
> *2. Cuando por el hecho imputado se iniciare o hubiere juicio pendiente contra el difamado.*
>
> *3. Cuando el querellante solicite formalmente que en la sentencia se pronuncie también sobre la verdad o falsedad del hecho difamatorio.»*

Cuatro consecuencias operativas, en orden de importancia:

1. **La regla por defecto es que la verdad NO se admite como prueba.** La estructura es prohibición + excepciones tasadas. No existe un «verdad + interés público» general como causa de justificación. El interés público no figura en el artículo.

2. **La única excepción que este método puede invocar de forma fiable es la nº 1: que el ofendido sea funcionario público y el hecho se relacione con el ejercicio de su cargo.** Eso convierte una cuestión que el método trata como editorial — ¿esta persona es funcionario? ¿esto es de su función? — en el **presupuesto de admisibilidad de toda la defensa**. Hoy el esquema no registra ninguna de las dos cosas.

3. **La excepción nº 1 está recortada por el «salvo… los artículos 222 y 226».** El Art. 226 dice que en los casos de desacato *«no se admitirá al culpable, prueba alguna sobre la verdad ni aún sobre la notoriedad de los hechos»*. Es decir: si la conducta se encuadra como desacato en vez de como difamación, **la verdad deja de ser discutible**. La calificación del fiscal o del querellante decide si hay defensa o no.

4. **La excepción nº 2 es una ventana estrecha y aprovechable:** si sobre el hecho imputado ya hay juicio iniciado o pendiente contra el sujeto, la prueba de la verdad se admite. Eso es un criterio de selección concreto para el método, y se cruza directamente con el problema del tipo `atribuido` (§6).

Si la verdad se prueba, **Art. 443 último aparte**: el autor queda *exento de pena*, salvo que los medios empleados constituyan por sí mismos injuria. O sea: **probar que el hecho es cierto no te salva si la manera de decirlo es vejatoria.** La exención cubre el hecho, no el adjetivo. La prohibición de lenguaje valorativo del método no es cortesía — es la diferencia entre una exención que funciona y una que no.

> **Addendum posterior — el punto 3 se matiza.** La nulidad parcial de 2003 dejó
> el Art. 222 reducido a la ofensa *por obra* (gesto, mímica), no de palabra ni
> por escrito. Si esa nulidad sigue en pie, el recorte del «salvo… el artículo
> 222» **no alcanza a una publicación escrita**, y la excepción nº 1 queda más
> ancha de lo que este apartado afirma. El Art. 226 en cambio quedó **intacto**.
> Ver [§A.2](#a2-lo-que-esto-corrige-de-esta-revisión).

---

## 2. Protecciones especiales de funcionarios: sí, existen, y son dos regímenes

### 2.1 Arts. 147-151: ofensa al Presidente y vilipendio

**Art. 147** (primaria, transcripción):

> *«Quien ofendiere de palabra o por escrito, o de cualquier otra manera irrespetare al Presidente de la República o a quien esté haciendo sus veces, será castigado con prisión de seis a treinta meses si la ofensa fuere grave, y con la mitad de ésta si fuere leve. La pena se aumentará en una tercera parte si la ofensa se hubiere hecho públicamente.»*

**Art. 148** extiende lo mismo, con pena reducida a la mitad, a: Vicepresidente Ejecutivo, Magistrados del TSJ, Ministros del Despacho, Gobernadores de estado, diputados de la AN, Alcalde Metropolitano, rectores del CNE, Defensor del Pueblo, Procurador General, Fiscal General, Contralor General y miembros del Alto Mando Militar. A su tercera parte para Alcaldes de municipios.

**Art. 149** castiga «vilipendiar públicamente» a la AN, al TSJ, al Gabinete o Consejo de Ministros, consejos legislativos, tribunales superiores y concejos municipales: 15 días a 10 meses.

Cuatro rasgos que importan para el diseño:

- **El verbo del 147 es «irrespetare… de cualquier otra manera».** No exige imputar un hecho. No exige falsedad. No hay prueba de la verdad que oponer, porque no hay un hecho sobre el cual probarla. Es un delito de irrespeto puro.
- **No exigen presencia.** «Por escrito o de cualquier otra manera» alcanza un repositorio.
- **Art. 150:** *«Corresponde a los tribunales de justicia determinar sobre la gravedad o lenidad de las ofensas»*. Discrecionalidad judicial completa sobre la escala de pena.
- **Art. 151 — y esto es lo decisivo:** *«El enjuiciamiento… no se hace lugar sino mediante requerimiento de la persona o cuerpo ofendido, hecho por conducto del representante del Ministerio Público»*. A diferencia de la difamación, aquí **no hay acusación privada: hay requerimiento al MP**. El funcionario no paga abogados ni impulsa el proceso; firma un requerimiento y el aparato del Estado se encarga.

> **Consecuencia de diseño que el método no ha previsto.** El riesgo cambia de naturaleza según *quién* es el sujeto. Un candidato sin cargo: difamación/injuria, acción privada, prescripción corta, verdad admisible si fue funcionario antes. Un funcionario en ejercicio de los del Art. 148: ofensa al funcionario, **acción pública** vía MP, sin prueba de la verdad.
>
> El `METODO.md` establece que *«el mismo esquema para todos»* y que analizar un solo plan *«es un ataque, no una comparación»*. Correcto — y precisamente por eso hay que decidir **ahora**, por escrito, qué pasa cuando le toque el turno al plan del Ejecutivo. Si el método se aplica a opositores y se detiene ante funcionarios, el sesgo que el propio documento identifica como riesgo principal se materializa **por efecto del Código Penal**, no por decisión editorial. Hay que elegir con los ojos abiertos y dejarlo escrito.

### 2.2 Arts. 222-227: desacato en sentido estricto

**Art. 222** castiga ofender *«de palabra u obra»* el honor, reputación o decoro de un diputado o funcionario público, *«si el hecho ha tenido lugar en su presencia y con motivo de sus funciones»*. **Art. 225**, a cuerpos judiciales, políticos o administrativos *«si el delito se ha cometido en el acto de hallarse constituido»*. **Art. 226**: ninguna prueba de verdad ni de notoriedad. **Art. 227**: inaplicable si el funcionario *«ha dado lugar al hecho, excediendo con actos arbitrarios los límites de sus atribuciones»*.

**El requisito de presencia es lo que salva a este proyecto de los Arts. 222-226.** Un repositorio no se publica «en presencia» de nadie ni ante un cuerpo «constituido». El riesgo real viene de los **147-149**, que no tienen ese requisito.

### 2.3 Lo que han dicho los órganos interamericanos

**CIDH, *Informe sobre la compatibilidad entre las leyes de desacato y la Convención Americana*, Informe Anual 1994, Capítulo V** (secundaria; la conclusión está verificada contra `cidh.oas.org/annualrep/94span/cap.v.htm`, pero **no pude confirmar la cadena exacta «OEA/Ser.L/V/II.88, doc. 9 rev.»** — si se cita en el repositorio, verificar esa signatura primero). Conclusión: las leyes de desacato son **incompatibles con el Art. 13** de la Convención.

**Declaración de Principios sobre Libertad de Expresión (CIDH, 2000)** — texto verbatim de reproducción del IIJ-UNAM (secundaria):

> **Principio 10.** *«Las leyes de privacidad no deben inhibir ni restringir la investigación y difusión de información de interés público. La protección a la reputación debe estar garantizada sólo a través de sanciones civiles, en los casos en que la persona ofendida sea un funcionario público o persona pública o particular que se haya involucrado voluntariamente en asuntos de interés público. Además, en estos casos, debe probarse que en la difusión de las noticias el comunicador tuvo intención de infligir daño o pleno conocimiento de que se estaba difundiendo noticias falsas o se condujo con manifiesta negligencia en la búsqueda de la verdad o falsedad de las mismas.»*
>
> **Principio 11.** *«Los funcionarios públicos están sujetos a un mayor escrutinio por parte de la sociedad. Las leyes que penalizan la expresión ofensiva dirigida a funcionarios públicos generalmente conocidas como "leyes de desacato" atentan contra la libertad de expresión y el derecho a la información.»*

**Corte IDH, *Álvarez Ramos vs. Venezuela*, 30-08-2019, Serie C Nº 380** (primaria — el caso más directamente aplicable que existe: un venezolano condenado por difamación agravada por denunciar el manejo de fondos públicos en la Asamblea Nacional):

> **§121.** *«Se entiende que en el caso de un discurso protegido por su interés público, como son los referidos a conductas de funcionarios públicos en el ejercicio de sus funciones, la respuesta punitiva del Estado mediante el derecho penal no es convencionalmente procedente para proteger el honor del funcionario.»*
>
> **§124.** *«Esto no significa que eventualmente la conducta periodística no pueda generar responsabilidad en otro ámbito jurídico, como el civil, o la rectificación o disculpas públicas… tratándose del ejercicio de una actividad protegida por la Convención, se excluye la tipicidad penal…»*
>
> **§128.** *«…no basta con que el funcionario público supuestamente afectado en su honra… accione como privado para que no se deba tener en consideración aquella condición y se eluda así a lo previsto en la Convención…»*

**Y una línea que vale como criterio de diseño, Álvarez Ramos §113** (la Corte adopta tres elementos para que una nota forme parte del debate público):

> *«i) el elemento subjetivo, es decir, que la persona sea funcionaria pública en la época relacionada con la denuncia…; ii) el elemento funcional, es decir, que la persona haya ejercido como funcionario en los hechos relacionados, y iii) el elemento material, es decir, que el tema tratado sea de relevancia pública.»*

**Esos tres elementos son casi exactamente el supuesto del Art. 443.1 CP.** Convertirlos en tres campos obligatorios del esquema alinea, de una sola vez, la defensa interamericana y la única excepción doméstica de prueba de la verdad. Es la modificación de mayor relación valor/coste de todo este informe.

### 2.4 El contrapeso venezolano: el TSJ no acepta esa doctrina

> **⚠ Este apartado quedó superado por el addendum.** Se conserva tal como se
> escribió, con su incertidumbre original, porque el registro de qué se sabía y
> cuándo forma parte del método. **La dispositiva sí se obtuvo después**, y
> confirma el reparto pero obliga a corregir dos cosas. Ver
> [§A.1](#a1-tsj-sala-constitucional-sentencia-nº-1942-del-15-07-2003--obtenida) y
> [§A.2](#a2-lo-que-esto-corrige-de-esta-revisión).

**TSJ, Sala Constitucional, sentencia Nº 1942 del 15-07-2003 (caso Rafael Chavero Gazdik)** — ⚠ **secundaria, y con reserva**. El sitio `historico.tsj.gob.ve` estuvo inaccesible durante esta revisión y **no pude leer la dispositiva**. Según el resumen de Acceso a la Justicia:

- Declaró **sin lugar** la nulidad de los Arts. 141, 148, 149, 150, 151, 152, 227, 444, 445, 446, 447 y 450 CP.
- Declaró **parcialmente con lugar** respecto de los Arts. 223, 224, 225 y 226, suprimiendo la protección de la ofensa *de palabra* al funcionario (razonando que el trato especial al funcionario *«es… violatorio del numeral 1 del artículo 21 constitucional»*), y manteniendo la ofensa *de obra*.
- Sostuvo que *«las recomendaciones de la Comisión Interamericana de Derechos Humanos no son obligatorias»*, con valor sólo *«doctrinario»*, y que *«el máximo y último intérprete… es esta Sala Constitucional»*.

**No cites esta sentencia en el repositorio hasta haber leído la dispositiva original.** El alcance exacto de la nulidad parcial de los 223-226 cambia la conclusión de §2.2 y no debe darse por bueno desde un resumen.

**Lo que sí es seguro:** las leyes de desacato de los Arts. 147-149 **siguen vigentes** y la Sala Constitucional ha reservado para sí la interpretación final. Es decir, **el estándar interamericano existe, obliga internacionalmente, y el foro doméstico no lo aplica.** Ganar en San José después de perder en Caracas es una reparación, no una defensa.

---

## 3. ¿Existe un estándar de figura pública al estilo *NYT v. Sullivan*?

**No como regla legal invocable. Sí como doctrina fragmentaria, y sí en el plano interamericano.** Cuatro piezas:

1. **No hay equivalente legislativo de *Sullivan*** (376 U.S. 254, 1964) en el derecho venezolano. No existe regla de «malicia real» como umbral de responsabilidad.

2. **El Art. 443.1 CP es un equivalente funcional estrecho**: para funcionarios y por hechos de su cargo, se admite probar la verdad. Es menos que *Sullivan* (allá el demandante prueba la falsedad y la malicia; aquí el acusado prueba la verdad y sólo si le dejan), y está recortado por el Art. 226.

3. **El TSJ conoce la doctrina y la cita, pero construye un estándar de diligencia, no de malicia.** En la **sentencia Nº 1013 del 12-06-2001 (caso Elías Santana)** — primaria, PDF en mano — la Sala Constitucional reproduce un fallo de la Sala de Casación Penal del 29-02-2000 que describe la «Real Malicia», y a continuación desarrolla su propio criterio sobre el *«información oportuna, veraz e imparcial»* del Art. 58 CRBV:

   > *«Cuando la información ha sido supuestamente contrastada por el medio antes de su divulgación, aunque tenga errores o inexactitudes, la información puede considerarse veraz, ya que tiene una correspondencia básica con la realidad…»*
   >
   > *«Corresponde a la jurisprudencia, en cada caso, determinar si hubo o no una investigación suficiente sobre la veracidad de lo publicado…»*

   Esto **es aprovechable** para el método: lo que se juzga es si hubo **contraste previo suficiente**. Pero sólo sirve si existe constancia de ese contraste. **Hoy el método no registra en ninguna parte qué verificación se intentó.** Produce el resultado de la diligencia (la cita, la URL, el hash) sin producir el rastro de la diligencia (qué se intentó corroborar, contra qué, qué no se pudo).

4. **El estándar reforzado sí existe en el plano interamericano** (Principios 10 y 11; Álvarez Ramos §§113-129; y **§114**, que protege expresamente expresiones *«que chocan, irritan o inquietan a los funcionarios públicos»*).

> **Conclusión práctica:** no se puede diseñar el método confiando en que la condición de figura pública eleve el estándar ante un tribunal venezolano. Sí se puede, y se debe, **construir el expediente que haría ganar ese argumento** — ante el TSJ, ante la Corte IDH, o en el tribunal de la opinión informada. Es el mismo trabajo en los tres casos: elementos del §113 documentados, interés público explícito por afirmación, y rastro de diligencia.

---

## 4. Jurisdicción y exposición real

### 4.1 Lo que no es el riesgo

- **GitHub no es el punto de ataque.** Es una plataforma estadounidense; **47 U.S.C. § 230** la protege frente a la responsabilidad por contenido de terceros. Atienden órdenes judiciales válidas de tribunales con competencia sobre ellos — un tribunal venezolano no lo es.
- **Una sentencia civil venezolana por daño moral es prácticamente inejecutable en EE. UU.** El **SPEECH Act** (Pub. L. 111-223, 10-08-2010, codificado en **28 U.S.C. §§ 4101-4105**) prohíbe a los tribunales estadounidenses reconocer o ejecutar sentencias extranjeras por difamación salvo que la ley aplicada haya dado al menos tanta protección a la libertad de expresión como la Primera Enmienda, con la carga sobre quien pide la ejecución. El Art. 443 CP no la supera.
- **Extradición: prácticamente descartada.** El **Art. 69 CRBV** prohíbe la extradición de venezolanos; y EE. UU. no extraditaría por difamación (sin doble incriminación — no es delito federal — y con la Primera Enmienda de por medio).

### 4.2 Lo que sí es el riesgo

**Competencia territorial — Art. 3 CP:** *«Todo el que cometa un delito o una falta en el espacio geográfico de la República, será penado con arreglo a la ley venezolana.»* Un repositorio accesible y leído desde Venezuela admite el argumento de que allí se consumó el resultado. **No encontré precedente venezolano sobre el lugar de comisión en publicaciones de internet.** Es un argumento plausible y abierto, no una conclusión.

**Competencia extraterritorial — Art. 4 CP:** el numeral 1 alcanza a *«los venezolanos que, en país extranjero… unos contra otros, cometan hechos punibles según sus leyes»* — venezolano publicando sobre venezolano, desde fuera, encaja. Pero el segundo aparte del numeral 2 exige que *«el indiciado haya venido al espacio geográfico de la República y que se intente acción por la parte agraviada»*. **La vía extraterritorial requiere la presencia del acusado.** Combinado con el Art. 49.1 CRBV y el COPP (no hay juicio en ausencia), nadie es condenado por esta vía estando fuera.

**De manera que la exposición real no es una condena. Es esto, por orden de probabilidad:**

1. **Una querella que se queda esperando.** Admitida la acusación privada y dictada una medida, el regreso a Venezuela deja de ser seguro — indefinidamente. En *Álvarez Ramos* la medida relevante fue, precisamente, **prohibición de salida del país**; la versión espejo para quien está fuera es la imposibilidad de entrar.
2. **Represalia sobre terceros que sí están en el país.** Familia, colaboradores, cualquiera que aporte una fuente o aparezca en los agradecimientos. **Este es el riesgo que el autor no corre y otros sí, y es el que el método no menciona en absoluto.** Si alguien contribuye vía `CONTRIBUYE.md`, su exposición es distinta de la del autor y hay que decírselo antes, no después.
3. **Bloqueo del acceso desde Venezuela.** La **Ley de Responsabilidad Social en Radio, Televisión y Medios Electrónicos** (G.O. 39.579, 2010 — ⚠ número de Gaceta secundario, verificar; hay además una reimpresión posterior que no pude confirmar) responsabiliza en su Art. 27 a los proveedores de medios electrónicos que *no limiten el acceso* ante requerimiento de autoridad competente. El patrón de bloqueo de dominios por CONATEL está ampliamente documentado. Consecuencia de diseño: **el repositorio debe ser replicable y espejable**, o el público al que va dirigido es el que no lo verá.
4. **Imputación por una ley elástica en vez de por difamación.** La **Ley Constitucional contra el Odio, por la Convivencia Pacífica y la Tolerancia** (G.O. 41.274, 08-11-2017 — ⚠ **vi también referencias a la G.O. 41.276; verificar antes de citar**) castiga en su Art. 20 la incitación pública al odio con **10 a 20 años**, es de acción pública, y no tiene ninguna estructura de prueba de la verdad. Un perfil documentado y neutro no es su supuesto; eso no ha impedido su uso expansivo contra críticos. Es riesgo político, no análisis jurídico, y así debe registrarse.
5. ⚠ **No verificado:** la «Ley contra el Fascismo, Neofascismo y Expresiones Similares». Aprobada en primera discusión en abril de 2024 y, según reportes, en noviembre de 2024; **no pude confirmar publicación en Gaceta Oficial ni su entrada en vigor**. No la cites hasta verificarlo.

**Un dato que mejoró el cuadro y conviene conocer:** la Corte IDH, en ***Chirinos Salamanca y otros vs. Venezuela*, excepciones preliminares, 21-08-2025** (⚠ secundaria — fecha y serie por confirmar), rechazó por unanimidad las excepciones *ratione temporis* y *ratione voluntatis* y declaró que la Convención Americana está vigente para Venezuela desde su ratificación del 09-08-1977, pese a la denuncia del 10-09-2012 con efectos desde el 10-09-2013 (esas fechas sí son primarias: Álvarez Ramos §16). Es decir: la vía interamericana está formalmente abierta otra vez. No cambia nada sobre lo que haría un tribunal en Caracas.

---

## 5. Estándares periodísticos: qué tiene el método y qué le falta

> **Nota de registro (añadida al archivar).** Entre el encargo de esta revisión y
> su entrega, el método ya cambió por su cuenta en dos de los puntos de este
> apartado, por efecto de la revisión adversarial interna:
> **`fuente.cache_local` pasó a ser obligatorio** en el esquema y en el validador
> — lo que cierra el fallo **(b)** de §5.2 —, **`fecha_hecho` pasó a ser
> obligatorio** para `dijo`/`hizo`, se añadió una **tabla de compatibilidad
> `tipo` × `fuente.tipo`**, y se añadió la etiqueta **`Autodeclarado`** para
> fuentes no independientes, que cubre parcialmente la carencia **(6)** de §5.3
> sobre jerarquía de calidad de fuentes. El esquema también incorporó ya
> `estado_procesal` y `respuesta_del_sujeto`. Nada de eso proviene de esta
> revisión: se decidió antes de que llegara. Lo anoto para que el registro sea
> exacto, no para repartir mérito.
>
> **Siguen abiertos** de este apartado: la validación contra el propio esquema en
> CI (`jsonschema`), la validación de la prosa, el carácter obligatorio de
> `sha256` y `archivo_web`, y los campos `aviso_previo`, `interes_publico` y
> `diligencia`.

### 5.1 Lo que ya tiene, y es mejor que lo habitual

| Estándar | Estado |
|---|---|
| Cita textual + URL + fecha, obligatorias y **mecánicamente exigidas** en CI | ✅ |
| Separación `dijo` / `hizo` / `atribuido` | ✅ |
| `atribuido` exige nombrar al tercero (`fuente.medio`) | ✅ |
| Prohibición de lenguaje valorativo en `texto` | ✅ parcial (§5.2) |
| Prohibición explícita de inferir motivo, carácter u honestidad | ✅ |
| «Un cambio de posición no es una contradicción, y menos una falta» | ✅ — el párrafo más valioso del documento |
| La síntesis no puede introducir afirmaciones nuevas | ✅ |
| Canal de rectificación visible + `CORRECCIONES.md` con valor anterior | ✅ parcial — es **posterior**, no previo (§5.3) |
| Sesgo por omisión nombrado como riesgo principal | ✅ |
| Plantilla antes que informe, para no analizar a uno solo | ✅ |

El Art. 58 CRBV otorga a toda persona *«la réplica y rectificación cuando se vea afectada directamente por informaciones inexactas o agraviantes»*, y la SC 1013/2001 confirma que ese derecho pertenece **a quien recibe la información y al afectado, no al medio** (*«el derecho a réplica y rectificación no ha sido concedido sino a quienes reciben la información»*), y que su negativa puede atacarse por amparo. Tener un canal de rectificación real no es cortesía: es el único remedio que el ordenamiento venezolano sí reconoce, y negarlo es lo que abre la puerta.

### 5.2 Fallos concretos en las herramientas

**(a) El esquema no se valida nunca.** `validar_perfil.py` implementa comprobaciones *ad hoc* y **no valida contra `afirmacion.json`**. No hay `jsonschema` en `herramientas/` ni en el workflow de CI. **El esquema es decorativo.**

**(b) La comprobación más fuerte del validador es código muerto.** `validar_perfil.py` lee `f.get("cache_local")` para verificar que la cita aparezca en la copia local — la única comprobación que detecta una cita inexacta. Pero `afirmacion.json` define `fuente` con `"additionalProperties": false` y **`cache_local` no está entre sus propiedades**. Un registro que use `cache_local` sería inválido según el esquema; uno válido según el esquema nunca dispara la comprobación. Como el esquema no se valida (a), hoy esto no rompe nada — y el día que se valide, romperá. **Arreglar las dos cosas a la vez.**
*(Ya corregido antes de que esta revisión llegara: `cache_local` es ahora propiedad declarada y obligatoria. Queda pendiente (a).)*

**(c) El validador no mira el texto que se publica.** Sólo recorre `afirmaciones*.json` bajo `Planes/`. Las etapas 4 (contraste) y 5 (síntesis) producen **prosa en Markdown**, que es exactamente donde ocurre la difamación: en la frase que une dos citas. Ninguna herramienta la examina.

**(d) `VALORATIVAS` es una lista negra de ~40 palabras.** No detecta perífrasis («no ha explicado de dónde provienen»), ni la implicatura, ni el adjetivo por acumulación. Sirve como red de seguridad; no como control. Y dado que el Art. 443 *in fine* deja sin efecto la exención si los medios constituyen injuria por sí mismos, **el registro del lenguaje es tan importante como el de los hechos**.

**(e) `sha256` y `archivo_web` son opcionales.** El esquema ya advierte que *«las fuentes venezolanas desaparecen»*. El problema es peor que archivístico: **el Art. 443 exige probar la verdad del hecho, y sin copia conservada de la fuente, esa prueba desaparece.** Una fuente caída convierte una afirmación defendible en indefendible. Son campos probatorios, no de comodidad.

### 5.3 Lo que falta

1. **Aviso previo al sujeto.** El método ofrece rectificación **después** de publicar. El estándar periodístico — y lo que en el derecho venezolano constituye el «contraste previo» de la SC 1013/2001 — es **notificar antes**, con plazo razonable, y publicar la respuesta junto con el material. Es la medida más barata y la que más reduce el riesgo, legal y reputacional.
2. **Registro de la respuesta del sujeto.** No hay campo para ello. Una afirmación negada y publicada sin la negativa es materialmente incompleta.
3. **Registro del estado de la alegación.** Nada distingue una investigación abierta de una archivada, de una absolución, de una condena firme. **Republicar una alegación sobre alguien que luego fue absuelto, sin decirlo, es difamación por omisión** aunque cada cita sea exacta.
4. **Regla contra la yuxtaposición.** El `METODO.md` prohíbe *escribir* «luego miente». No prohíbe **construir una página cuya disposición lo diga sin escribirlo**. La etapa 4 nivel 2 es, por diseño, una yuxtaposición de dos citas: ahí la conclusión la pone el lector porque la estructura se la sirve. Hace falta una regla positiva sobre qué no puede ir adyacente a qué.
5. **Rastro de diligencia.** Qué se intentó verificar, contra qué segunda fuente, qué no se pudo confirmar. Es el elemento que la SC 1013/2001 dice que el juez valorará.
6. **Jerarquía de calidad de fuentes para `atribuido`.** `informe-ong` y `prensa` pesan igual en el esquema. Una sentencia, un informe de contraloría y una nota de prensa sin firma no son la misma cosa.
7. **Terceros nombrados dentro de las citas.** Familiares, empleados, particulares mencionados de pasada. **No tienen condición de figura pública y por tanto no tienen el escudo del Art. 443.1 ni el del interés público.** Son el eslabón más débil y el esquema no los contempla.
8. **El estándar del propio repositorio no se aplica a las personas.** El *issue* #2 del proyecto — que el texto extraído no se ha contrastado contra una segunda copia — está abierto **para la Constitución**. Para un ser humano vivo, publicar sin segunda copia debería ser directamente imposible.
9. **Declaración de responsable y vía de notificación.** Quién publica, desde dónde, qué derecho considera aplicable, y cómo hacerle llegar una reclamación o una notificación formal sin tener que adivinar. Esto es asumir responsabilidad, no eludirla.
10. **Advertencia a colaboradores.** `CONTRIBUYE.md` no dice que contribuir a un perfil de persona viva conlleva una exposición distinta de corregir una referencia cruzada de la Constitución.

Y una pieza ausente que juega **a favor** y conviene incorporar: el **Art. 28 CRBV** reconoce a toda persona el derecho a *«acceder a la información y a los datos que sobre sí misma… consten en registros oficiales o privados… así como de conocer el uso que se haga de los mismos y su finalidad, y de solicitar ante el tribunal competente la actualización, la rectificación o la destrucción de aquellos, si fuesen erróneos»*. Un perfil es, literalmente, un registro privado de datos personales. Reconocer el Art. 28 de forma explícita y ofrecer su ejercicio es coherente con lo que el método ya dice ser, y anticipa el único reclamo que un sujeto puede plantear sin necesidad de alegar daño al honor.

---

## 6. El tipo `atribuido`: la pregunta que decide el diseño

> **Nota de registro (añadida al archivar).** Esta era la recomendación
> principal de la revisión, y **el método ya la había tomado por su cuenta antes
> de que esta revisión llegara**: `METODO.md` recoge ahora que *«las afirmaciones
> de tipo `atribuido` se registran y no entran en el perfil publicado»*, con el
> razonamiento correcto — *«repetir una imputación es publicarla»*. El análisis
> que sigue se conserva porque aporta la autoridad que esa decisión no tenía: el
> fundamento legal concreto de por qué `Atribuido` no protege.

El `METODO.md` afirmaba, en su primera versión:

> *«`Atribuido` es la etiqueta que evita la difamación. Que un medio publique que alguien hizo algo no lo convierte en hecho. Se registra que ese medio lo publicó, con su cita y su fecha, y ahí termina la afirmación del proyecto.»*

**Como ética editorial, es correcto. Como escudo jurídico en Venezuela, es casi con seguridad falso.** Cuatro razones, de la más sólida a la menos:

**(1) El Art. 57 CRBV asigna responsabilidad plena a quien difunde.** *«Quien haga uso de este derecho asume plena responsabilidad por todo lo expresado.»* La SC 1013/2001 lo desarrolla así (primaria): *«una vez emitido el pensamiento, la idea o la opinión, el emisor asume plena responsabilidad por todo lo expresado… y surge así, conforme a la ley, responsabilidad civil, penal, disciplinaria, o de otra índole legal»*.

**(2) La Sala Constitucional adoptó expresamente la regla contraria al reportaje neutral.** En la misma sentencia 1013/2001, citando y haciendo suyo al Tribunal Constitucional español (STC 172/1990) — primaria:

> *«El deber de diligencia en la comprobación razonable de la veracidad de la información no se satisface con la pura y genérica remisión a fuentes indeterminadas que, en ningún caso, liberan al autor de la información del cumplimiento de dicho deber, pues, al asumir y transmitir a opinión pública la noticia, también asume personalmente su veracidad o inveracidad, en cuanto que la obligación de contrastar la verosimilitud de la noticia es un deber propio y específico de cada informador.»*

Hay un matiz que el método puede explotar: la condena es a la *«remisión genérica a fuentes indeterminadas»*, y `atribuido` nombra la fuente — eso está por encima de lo que la sentencia reprocha. Pero la frase siguiente no tiene escapatoria: **al transmitir, se asume personalmente la veracidad o inveracidad.** El deber de contraste es *propio y específico de cada informador*. Nombrar al tercero no lo traslada.

**(3) El Art. 442 no exige autoría del hecho, sólo imputación.** El verbo típico es *«hubiere imputado… un hecho determinado»*. Nada en el texto exige que la imputación sea original. Y la *exceptio veritatis* del Art. 443 se refiere a *«la verdad o notoriedad del hecho difamatorio»* — es decir, **a la verdad del hecho subyacente, no al hecho de que un tercero lo haya afirmado**. Probar que *El Nacional* lo publicó no prueba nada relevante bajo el Art. 443. Es exactamente la trampa de *Herrera Ulloa*. ⚠ *No localicé doctrina ni jurisprudencia venezolana que resuelva este punto de manera directa; esta es mi lectura del texto de los artículos, no una cita.*

**(4) Hay un contrapeso interamericano, fuerte pero del foro equivocado.** En **Herrera Ulloa vs. Costa Rica (02-07-2004, Serie C Nº 107)** el condenado se había limitado a reproducir imputaciones aparecidas en la prensa europea; el tribunal costarricense rechazó la *exceptio veritatis* porque no probó la verdad de lo publicado por terceros, y la Corte IDH consideró que exigirle eso produce un efecto disuasivo e inhibitorio incompatible con el Art. 13. ⚠ **Secundaria:** `corteidh.or.cr` devolvió 403 y no pude leer el original; los §§132-133 provienen de resúmenes. Lo que **sí es primario** es que *Álvarez Ramos* cita «Caso Herrera Ulloa Vs. Costa Rica, párr. 128» en su nota 127 al sostener la protección del discurso de interés público. **Antes de citar los §§132-133 en el repositorio, consíganse del original.**

### El diagnóstico

`atribuido` es la categoría de **mayor** riesgo del método, no la de menor. Es la única donde:

- el método no controla la exactitud del hecho subyacente, sólo la de la cita del tercero;
- la *exceptio veritatis* no sirve, porque exige probar el hecho y no la cita;
- la mitigación que el método cree tener — nombrar al tercero — es precisamente la que la Sala Constitucional declaró insuficiente;
- el daño reputacional al sujeto es máximo, porque las alegaciones de terceros son lo que la gente recuerda;
- y el **aporte propio del proyecto es mínimo**: republicar lo que ya publicó otro no añade verificación formal.

Compárese con el **nivel 1 de la etapa 4** — la coherencia interna de la propuesta. Es lógica sobre un solo documento público, firmado por el sujeto, sin imputación de hecho alguno sobre la persona. **Es lo más valioso que el método produce y su riesgo jurídico es prácticamente nulo.** El `METODO.md` ya lo dice: *«es lo más defendible que produce el método»*. La conclusión obvia es que `atribuido` está mal calibrado respecto del resto.

### La recomendación

**No correr `atribuido` en la primera ejecución.** Sustituirlo por un subtipo estrecho:

- **`atribuido-oficial`** — la alegación consta en un **acto oficial o judicial**: sentencia, informe de contraloría, acta, antejuicio de mérito admitido, resolución administrativa. Esto hace dos cosas a la vez: (a) activa la excepción **nº 2 del Art. 443** cuando hay juicio iniciado o pendiente, que es la única vía de prueba de la verdad que no depende de calificar al sujeto como funcionario; y (b) replica lo que la Corte IDH valoró en **Álvarez Ramos §125**: que los hechos *«ya habían sido incluso objeto de una solicitud de antejuicio que estaba pendiente de decisión»*.

Y si pese a todo se publica alguna alegación de prensa u ONG, entonces como mínimo, y de forma mecánicamente exigida:

- campo obligatorio **`estado_alegacion`** (`abierta` / `archivada` / `desestimada` / `absuelto` / `condenado` / `sin_seguimiento`) — con `sin_seguimiento` tratado como motivo de no publicación, no como valor válido;
- campo obligatorio **`respuesta_sujeto`** — con la respuesta, o constancia fechada de que se pidió y no hubo;
- **prohibición absoluta de que un `atribuido` entre en la síntesis** o aparezca adyacente al análisis de la propuesta.

*(El método resolvió esto por la vía más fuerte: no publicarlos en absoluto. Los campos `estado_procesal` y `respuesta_del_sujeto` ya existen en el esquema para el caso de que algún día se publiquen.)*

---

## 7. Lo que no pude verificar

Para que nadie lo tome por verificado:

| Ítem | Estado |
|---|---|
| Texto del Código Penal | Transcripción, **no facsímil**. Cotejar contra la G.O. 5.768 que registra `FUENTES-LEYES.md` |
| **TSJ SC 1942/2003 — dispositiva exacta** | **No leída.** Sitio del TSJ inaccesible. Alcance de la nulidad parcial de los 223-226 **sin confirmar** → **resuelto en el addendum** |
| Herrera Ulloa §§132-133 | Secundaria. `corteidh.or.cr` devolvió 403 |
| Signatura «OEA/Ser.L/V/II.88, doc. 9 rev.» del informe de desacato 1994 | Conclusión verificada, **signatura no** |
| Declaración de Principios, Principios 10 y 11 | Verbatim de reproducción del IIJ-UNAM, no del original de la OEA |
| Código Civil Arts. 1.185 y 1.196 | Secundaria |
| Ley contra el Odio — Gaceta | **Conflicto 41.274 vs. 41.276.** Sin resolver |
| Ley Resorte-ME — Gaceta y texto del Art. 27 | Secundaria (39.579/2010), reimpresión posterior sin confirmar |
| Ley contra el Fascismo | **No pude confirmar que esté en vigor** |
| *Chirinos Salamanca*, 21-08-2025 | Secundaria. Fecha y número de serie por confirmar |
| Lugar de comisión en publicaciones de internet (Art. 3 CP) | **No encontré precedente venezolano.** Argumento abierto |
| Publicación permanente y prescripción del Art. 450 | **No encontré precedente.** Incertidumbre real |
| Doctrina venezolana sobre republicación de alegaciones | **No encontré fuente directa.** §6(3) es lectura del texto legal, no cita |

---

## Lista de verificación — qué cambiar antes de correrlo sobre una persona real

Por orden de importancia. Los cinco primeros son bloqueantes.
Marcados **[HECHO]** los que el método ya resolvió por su cuenta antes de que esta revisión llegara.

**1. Reclasificar `atribuido`.** Sustituirlo por `atribuido-oficial` (alegación asentada en acto oficial o judicial). Si se conserva el tipo abierto, hacerlo inutilizable sin `estado_alegacion` y `respuesta_sujeto`. *Razón: Art. 57 CRBV + SC 1013/2001 — nombrar al tercero no traslada la responsabilidad, y el Art. 443 exige probar el hecho, no la cita.* — **[HECHO, y por la vía más fuerte: `atribuido` se registra pero no se publica.]**

**2. Aviso previo al sujeto, con plazo y constancia.** Enviar antes de publicar la lista de afirmaciones que le conciernen, con un plazo fijo, y publicar su respuesta junto al material. Registrar el envío con fecha. *Es la medida de mayor efecto por unidad de esfuerzo: satisface el «contraste previo» de la SC 1013/2001, anticipa el Art. 58 CRBV y es el estándar periodístico que el método hoy sólo cumple a posteriori.* — **pendiente, y ahora es el punto nº 1 real.**

**3. Campos nuevos obligatorios en `afirmacion.json`:** `interes_publico` (los tres elementos de Álvarez Ramos §113: `sujeto_era_funcionario`, `hecho_en_ejercicio`, `relevancia_publica`), `aviso_previo` (fecha + medio), `respuesta_sujeto`, `estado_alegacion`, `diligencia` (qué se verificó, contra qué, qué no se pudo). *Los tres elementos del §113 coinciden casi exactamente con el supuesto del Art. 443.1 CP: un solo campo sirve para la defensa doméstica y la interamericana.* — **parcial: `estado_procesal` y `respuesta_del_sujeto` ya existen; faltan `interes_publico`, `aviso_previo` y `diligencia`.**

**4. Hacer obligatorios `sha256` y `archivo_web`.** Sin copia conservada no hay prueba de la verdad y, con el Art. 443, no hay defensa. Son campos probatorios, no archivísticos. — **pendiente** (`cache_local` sí pasó a obligatorio, que cubre la copia local pero no la copia archivada públicamente).

**5. No publicar ninguna afirmación sobre una persona sin segunda copia de la fuente.** El estándar que el *issue* #2 exige para la Constitución, aplicado con más rigor a un ser humano vivo.

**6. Cerrar el desacople esquema/validador.** Añadir `cache_local` a `fuente` en `afirmacion.json`, y validar los registros **contra el esquema** en CI (`jsonschema`), además de las comprobaciones de `validar_perfil.py`. Hoy el esquema no se ejecuta nunca y la mejor comprobación del validador es código inalcanzable. — **mitad hecha:** `cache_local` ya está declarado y es obligatorio; **sigue sin validarse nada contra el esquema en CI.**

**7. Extender la validación a la prosa.** Las etapas 4 y 5 producen Markdown que ninguna herramienta revisa, y es ahí donde vive el riesgo: en la frase que une dos citas.

**8. Regla positiva contra la yuxtaposición.** Escribir qué no puede ir adyacente a qué. Mínimo: ningún `atribuido` en la síntesis ni junto al análisis de la propuesta; ninguna cita de «registro» contigua a una cita de «propuesta» sin texto intermedio que declare que el método no concluye nada de la comparación.

**9. Decidir y escribir la política para funcionarios en ejercicio.** Los Arts. 147-151 convierten el riesgo en acción pública vía Ministerio Público, sin prueba de la verdad. Si eso lleva a aplicar el método a unos sujetos y no a otros, el sesgo por omisión que el propio `METODO.md` identifica como riesgo principal se materializa por efecto del Código Penal. Elegir con los ojos abiertos y dejarlo escrito.

**10. Regla sobre terceros nombrados.** Toda persona que aparezca dentro de una cita y no sea el sujeto se anonimiza, salvo que tenga interés público propio documentado. No tienen el escudo del Art. 443.1 ni el del debate público.

**11. Declaración de responsable y vía de notificación**, visible desde el `README`: quién publica, desde dónde, qué derecho considera aplicable, cómo hacer llegar una reclamación o notificación formal. Sumar el reconocimiento expreso del **Art. 28 CRBV** (acceso, actualización y rectificación de datos personales) junto al canal de corrección existente.

**12. Advertencia explícita en `CONTRIBUYE.md`** de que contribuir a un perfil de persona viva conlleva una exposición distinta — y que quien esté en Venezuela la corre de forma distinta a quien no.

**13. Política de retirada y de fecha de publicación.** Dado el Art. 99 CP (delito continuado) y la prescripción corta del Art. 450, la fecha de cada publicación debe ser verificable y debe existir un procedimiento escrito para corregir o retirar sin borrar el historial.

**14. Cotejar el Código Penal contra el facsímil** antes de citarlo en el repositorio, y leer la dispositiva de la SC 1942/2003 en el original antes de afirmar nada sobre el alcance de los Arts. 223-226. — **la segunda mitad está hecha (addendum); la primera subió de prioridad, ver §A.3.**

**15. Replicabilidad.** Si el objetivo es público venezolano, prever espejo y exportabilidad: el escenario más probable no es la condena, es el bloqueo.

---

### Una línea de cierre

El método ya tiene la intuición correcta y la ha convertido en código, que es más de lo que hace casi nadie. El problema no es la ambición: es que **la pieza que el documento presentaba como su escudo (`atribuido`) es, según el derecho venezolano aplicable, su mayor pasivo**, mientras que la pieza que trata casi de paso (el nivel 1, la coherencia interna de la propuesta) es a la vez lo más valioso y lo más defendible. Reequilibrar hacia el nivel 1 y avisar al sujeto antes de publicar resuelve la mayor parte del riesgo sin tocar lo que el proyecto aporta.

---

## Addendum: lo que falta comprobar

Escrito después del cuerpo de la revisión, tras un segundo intento de alcanzar
la fuente que había quedado abierta.

### A.1 TSJ, Sala Constitucional, sentencia Nº 1942 del 15-07-2003 — obtenida

**Cómo.** El sitio del TSJ sigue sin responder. Se intentó con navegador real
(`ardia`), no sólo con cliente automatizado:

| Dirección | Resultado |
|---|---|
| `http://historico.tsj.gob.ve/decisiones/scon/julio/1942-150703-01-0415.HTM` | `ERR_TIMED_OUT` |
| idem, por petición HTTP directa | *timed out* |
| `http://historico.tsj.gob.ve/` | `ERR_BLOCKED_BY_CLIENT` (sin HTTPS funcional) |
| `https://www.tsj.gob.ve/` | sin respuesta en 25 s |

**El original oficial no se alcanzó.** El texto se recuperó de una
**reproducción íntegra por tercero** — el blog *Jurídicas de Interés*, de
Francisco Santana, abogado, entrada del 02-10-2016
(`franciscosantana.net/2016/10/constitucionalidad-de-los-delitos-de.html`,
recuperado 17-12-2026). Reproduce el fallo completo, libelo, motiva y
dispositiva.

> **Nivel de verificación: reproducción íntegra por tercero.** Es más que un
> resumen y menos que el original. Tres indicios de consistencia: coincide con
> el reparto que publica Acceso a la Justicia; reproduce el sumario que la
> propia sentencia ordena publicar en Gaceta; y la numeración de los artículos
> que cita es la del Código Penal de 2000, que es la que correspondía en 2003.
> **Aun así, sigue sin ser la fuente oficial.** No subir esto a nivel
> *primaria* hasta leerlo en el TSJ o en la Gaceta Oficial donde se ordenó su
> publicación.

**La dispositiva, verbatim:**

> *«DECISIÓN*
>
> *Por los razonamientos expuestos, este Tribunal Supremo de Justicia, en Sala Constitucional… declara respecto a la acción de inconstitucionalidad ejercida por el abogado RAFAEL CHAVERO GAZDIK, en contra de los artículos 141, 148, 149, 150, 151, 152, 223, 224, 225, 226, 227, 444, 445, 446, 447 y 450 del Código Penal, lo siguiente:*
>
> *1) SIN LUGAR la acción de inconstitucionalidad de los artículos 141, 148, 149, 150, 151, 152, 227, 444, 445, 446, 447 y 450 del Código Penal.*
>
> *2) PARCIALMENTE CON LUGAR la acción de inconstitucionalidad de los artículos 223, 224, 225 y 226 del Código Penal. En consecuencia, quedan delimitados en lo que a la letra se expone:*
>
> *Artículo 223. "El que **por obra** ofendiere de alguna manera el honor, la reputación o el decoro de un miembro de la Asamblea Nacional, o de algún funcionario público, será castigado del modo que sigue, si el hecho ha tenido lugar en su presencia y con motivo de sus funciones…"*
>
> *…*
>
> *Artículo 226. "El que de palabra o de obra ofendiere de alguna manera **la reputación** de algún cuerpo judicial, político o administrativo, si el delito se ha cometido en el acto de hallarse constituido, o de algún magistrado en audiencia será castigado con prisión de tres meses a dos años…"*
>
> *En virtud de la declaratoria anterior, se FIJAN los efectos de este fallo con carácter **ex nunc**… y se ordena la publicación de la misma en la Gaceta Oficial… la cual señalará en el Sumario: "DECISIÓN DE LA SALA CONSTITUCIONAL DEL TRIBUNAL SUPREMO DE JUSTICIA MEDIANTE LA CUAL SE ANULAN PARCIALMENTE LOS ARTÍCULOS 223, 224, 225 Y 226 DEL CÓDIGO PENAL, PUBLICADO EL 20 DE OCTUBRE DEL 2000 EN LA GACETA OFICIAL DE LA REPÚBLICA BOLIVARIANA DE VENEZUELA N° 5.494 EXTRAORDINARIO".»*

**El razonamiento de la nulidad parcial** (reproducción íntegra):

> *«Tal trato especial, otorgado por los artículos 223, 224 y 225 del Código Penal a los funcionarios públicos, es, a juicio de esta Sala, violatorio del numeral 1 del artículo 21 constitucional…»*
>
> *«…las normas impugnadas son parcialmente nulas, sólo en cuanto a las ofensas de palabra (oral o escrita), ya que en cuanto a la obra ofensiva… se refiere a la vía de hecho o al accionar, al ataque gestual o mímico, que ridiculiza y ofende al funcionario, la norma sigue vigente…»*

**Y sobre el sistema interamericano** (reproducción íntegra — confirma lo que el
cuerpo citaba de segunda mano):

> *«…la Sala, para el derecho interno, declara que las recomendaciones de la Comisión Interamericana de Derechos Humanos, no son obligatorias.»*
>
> *«…la Sala no considera que tengan carácter vinculante, las recomendaciones del Informe Anual de la Comisión Interamericana de los Derechos Humanos, correspondiente al año 1994 invocado por el recurrente… el Informe con recomendaciones no pasa de ser esto: un grupo de recomendaciones que los Estados acatarán o no, pero que, con respecto a esta Sala, no es vinculante, y así se declara.»*

### A.2 Lo que esto corrige de esta revisión

**Primero, la correspondencia de numeración.** La sentencia ataca el Código
Penal de **2000** (G.O. 5.494 Ext., 20-10-2000). La reforma de 2005 renumeró.
Sin esta tabla, la sentencia es inutilizable:

| Art. (2000), impugnado | Art. (2005), vigente | Materia | Resultado |
|---|---|---|---|
| 141 | ~140 | Ultraje a la bandera | SIN LUGAR |
| **148** | **147** | Ofensa al Presidente | **SIN LUGAR** |
| **149** | **148** | Ofensa a altos funcionarios | **SIN LUGAR** |
| **150** | **149** | Vilipendio a cuerpos | **SIN LUGAR** |
| 151 | 150 | Gravedad/lenidad la fija el juez | SIN LUGAR |
| **152** | **151** | Enjuiciamiento vía requerimiento al MP | **SIN LUGAR** |
| 223 | **222** | Ofensa a funcionario presente | **PARCIAL** — suprimida «de palabra» |
| 224 | 223 | Con violencia o amenaza | PARCIAL (delimitado) |
| 225 | 224 | En el momento de ejercer | PARCIAL (delimitado) |
| 226 | **225** | Ofensa a cuerpo judicial/político | **PARCIAL** — sólo «la reputación» |
| **227** | **226** | **No se admite prueba de la verdad** | **SIN LUGAR — intacto** |
| **444** | **442** | **Difamación** | **SIN LUGAR** |
| **445** | **443** | ***Exceptio veritatis*** | **SIN LUGAR** |
| **446** | **444** | **Injuria** | **SIN LUGAR** |
| 447 | 445 | Injuria a encargado de servicio público | SIN LUGAR |
| 450 | 448 | Confiscación y supresión de impresos | SIN LUGAR |

**Lo que se confirma (y ahora puede citarse, con su nivel):**

- Los **Arts. 147, 148, 149, 150 y 151** vigentes — las leyes de desacato que §2.1 identifica como el riesgo real — fueron **expresamente declarados constitucionales**. §2.1 y §2.3 se sostienen.
- El **Art. 226** vigente, el que prohíbe toda prueba de la verdad, quedó **intacto**: SIN LUGAR, sin recorte. El punto 3 de §1.5 se confirma en cuanto al 226.
- Los **Arts. 442, 443 y 444** vigentes — difamación, *exceptio veritatis* restrictiva e injuria — fueron declarados constitucionales. **La Sala Constitucional ya resolvió que el régimen que §1 describe no viola ni el Art. 57 ni el 58 constitucionales ni el Art. 13 del Pacto de San José.** No hay sorpresa que esperar por esa vía.
- La no vinculatoriedad de la CIDH era exacta.

**Lo que se corrige:**

1. **§1.5, punto 3, se matiza a favor del proyecto.** El recorte del Art. 443.1 remite a «los artículos 222 y 226». El **222** quedó reducido a la ofensa **por obra** — «vía de hecho», «ataque gestual o mímico». Si esa nulidad sigue en pie, **el recorte vía 222 no alcanza a un texto escrito**, y la excepción nº 1 de la *exceptio veritatis* queda más ancha de lo que escribí. El recorte vía **226** sigue entero, pero el 226 sólo opera sobre los supuestos de los 222-225, todos con requisito de presencia.
2. **§2.2 se refuerza.** No sólo la presencia excluye los Arts. 222-226 de un repositorio: respecto del 222 **la modalidad verbal y escrita fue anulada**. Para una publicación escrita, el bloque de desacato por presencia es prácticamente inaplicable.
3. **Aparece un argumento pro-expresión que no había visto, y es del propio TSJ.** La Sala razonó que la protección extra al funcionario es discriminatoria bajo el Art. 21.1 CRBV, y que para las ofensas de palabra los funcionarios *«pueden acudir a los tipos de los artículos 444 y 446»* como cualquiera. Es decir: **el propio TSJ sostiene que el funcionario no tiene, frente a la palabra escrita, más protección que un particular.** Eso no crea un estándar tipo *Sullivan* — §3 sigue en pie —, pero es la mejor cita doméstica disponible contra un trato agravado, y viene del tribunal que decidiría el caso.

### A.3 Y una discordancia que el cotejo pendiente destapa

Al comparar la dispositiva con el texto de 2005 que manejé aparece algo que el
proyecto debería mirar en serio:

| | Texto que la SC dejó vigente (2003) | Texto del CP de 2005 que manejé |
|---|---|---|
| Art. 222 (ex 223) | *«El que **por obra** ofendiere…»* | *«El que **de palabra u obra** ofendiere…»* |
| Art. 225 (ex 226) | *«…ofendiere de alguna manera **la reputación** de algún cuerpo judicial…»* | *«…ofendiere de alguna manera **el honor, la reputación, decoro o dignidad** de algún cuerpo judicial…»* |

**El texto de 2005 contiene las palabras que la Sala Constitucional había
anulado en 2003.** Si el cotejo contra el facsímil lo confirma, es exactamente
la especie de hallazgo que este proyecto existe para producir — y la especie que
`FUENTES-LEYES.md` ya anticipó en su pendiente nº 3: *«De el Código Penal, la
Sala Constitucional ha anulado varios artículos sin que se ordenara reimpresión.
No existe documento publicado que diga qué Código Penal rige.»*

Tres precauciones antes de convertirlo en un caso:

1. **Mi texto de 2005 es una transcripción, no el facsímil.** La discordancia
   podría ser del transcriptor. **Es la primera comprobación, y es mecánica:**
   OCR de la G.O. 5.768 y comparación de esos dos artículos.
2. **Si la discordancia es real, la consecuencia jurídica no es obvia.** Los
   efectos se fijaron *ex nunc*; una ley posterior que reproduce el texto
   anulado es un acto legislativo nuevo, no un desacato automático. Si prevalece
   la nulidad o el texto reimpreso es una cuestión abierta, y **no la resuelvo
   aquí**.
3. **La conclusión práctica no cambia mientras siga abierta:** hay que asumir
   que un tribunal podría aplicar el texto publicado, y por tanto los matices
   favorables de §A.2 son **argumentos de defensa, no garantías**.

### A.4 Lo que sigue sin comprobarse

Lo del cuadro de §7, menos la sentencia 1942/2003, y más esto:

1. **El original oficial de la SC 1942/2003.** Reproducción de tercero, no fuente oficial. Reintentar el TSJ, o localizar la Gaceta Oficial donde se ordenó publicarla.
2. **El Art. 141 del CP de 2000 y su correspondencia en 2005.** Lo doy como «~140» sin haberlo verificado. **No citar ese mapeo.**
3. **Si la nulidad parcial de 2003 sobrevive al texto de 2005.** Abierto; ver §A.3.
4. **Si hay nulidades posteriores a 2003** sobre los Arts. 442-450 o 147-151. No lo busqué. Mientras no se busque, ninguna afirmación de este documento sobre «el Código Penal vigente» está completa.
5. **Herrera Ulloa §§132-133** en el original. Sigue en 403.
