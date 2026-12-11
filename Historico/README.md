# El corpus histórico — 26 constituciones, 1811–1999

> **Etiqueta: Medición.** Nada de esta carpeta está verificado por el núcleo de
> Lean, y no puede estarlo: ninguno de estos textos está vigente, así que no hay
> cadena de ediciones que reproducir. Son mediciones sobre transcripciones.
>
> **Las fuentes son transcripciones, no facsímiles.** CIDEP declara sus textos
> no oficiales, con "cambios menores de forma en pro de la uniformidad". Eso los
> hace citables como transcripción y nunca como prueba de qué decía la Gaceta.

---

## Qué hay

Las 26 constituciones de Venezuela descargadas de
[CIDEP](https://cidep.online/constituciones), con **SHA-256 de cada PDF** en
[`../fuentes/historico/manifiesto.json`](../fuentes/historico/manifiesto.json)
y el texto extraído en `../fuentes/historico/texto/`.

Los PDF no se versionan — son ~26 MB y se reproducen desde el manifiesto. Quien
quiera comprobar la extracción baja el PDF y compara el hash.

| Década | Textos |
|---|---|
| 1810-1830 | 1811, 1819, 1821, 1830 |
| 1850-1890 | 1857, 1858, 1864, 1874, 1881, 1891, 1893 |
| 1900-1930 | 1901, 1904, 1909, 1914, 1922, 1925, 1928, 1929, 1931 |
| 1936-1961 | 1936, 1945, 1947, 1953, 1961 |
| vigente | 1999 |

Extracción: `herramientas/descargar_cidep.py` y `herramientas/extraer_historico.py`.
Los PDF van a dos columnas con guionado duro de fin de línea (`Vene-\nzuela`) y
cabecera repetida; ambos se deshacen antes de medir nada. Sin eso, cualquier
comparación produce discrepancias falsas.

---

## Primer hallazgo: "26 constituciones" cuenta documentos, no rupturas

La cifra que circula sobre Venezuela —más constituciones que casi cualquier
país— trata los 26 textos como 26 rupturas. **La medición dice otra cosa.**

Continuidad textual entre textos consecutivos, medida como la fracción de
unidades del texto nuevo que reproducen una unidad del anterior con similitud de
Jaccard ≥ 0,6 sobre 5-gramas de palabras:

| Par | Continuidad | Par | Continuidad |
|---|---|---|---|
| 1864→1874 | 37,0 % | 1925→1928 | **55,5 %** |
| 1874→1881 | 16,5 % | 1928→1929 | **77,5 %** |
| 1881→1891 | **70,1 %** | 1929→1931 | **60,8 %** |
| 1891→1893 | 7,4 % | 1931→1936 | 13,1 % |
| 1893→1901 | 11,8 % | 1936→1945 | **66,3 %** |
| 1901→1904 | 11,1 % | 1945→1947 | **0,3 %** |
| 1904→1909 | 18,5 % | 1947→1953 | **1,4 %** |
| 1909→1914 | 18,1 % | 1953→1961 | **0,0 %** |
| 1914→1922 | **62,3 %** | 1961→1999 | **0,0 %** |

Se separan dos poblaciones, y no se solapan:

**Reimpresiones con retoques — 55 % a 78 % de continuidad.** 1914→1922,
1925→1928, 1928→1929, 1929→1931, 1936→1945, y antes 1881→1891. Las cuatro del
centro caen dentro del período gomecista. Llamar "constitución nueva" a un texto
que reproduce entre la mitad y tres cuartas partes del anterior es una decisión
de codificación, no una observación.

**Rupturas reales — por debajo del 1,5 %.** 1945→1947, 1947→1953, 1953→1961 y
1961→1999. Son textos escritos de nuevo, no reformados.

El patrón **es robusto al umbral**. Bajándolo a 0,45 y a 0,30 las magnitudes
suben pero la separación se mantiene: la era gomecista sigue entre 71 % y 94 %,
y las rupturas del siglo XX siguen por debajo del 9 %. No es un artefacto de
dónde se puso el corte.

### Qué se puede y qué no se puede concluir

**Se puede:** el recuento de 26 **mezcla dos cosas distintas** — redacciones
nuevas y repromulgaciones con cambios. Cualquier uso de la cifra como índice de
inestabilidad institucional debería declarar su regla de conteo, porque reglas
distintas dan totales muy distintos. Eso ya lo había señalado el análisis de
ciencia política como pregunta abierta; aquí hay una medición que la ataca.

**No se puede:** esto mide reutilización **literal o casi literal** de unidades
de texto. Un artículo reescrito que conserve la misma norma no cuenta como
continuidad. Así que estas cifras son una cota inferior de la continuidad
**conceptual**, y no dicen nada sobre ella.

**Tampoco se puede** concluir nada sobre la práctica, como en todo el proyecto.

---

## Pendiente

- **Cláusulas que sobreviven dos siglos.** El índice de coincidencia exacta ya
  está calculado (`linaje.json`); falta leerlo y separar las fórmulas
  administrativas de las cláusulas sustantivas.
- **Valores que nunca cambian.** Qué afirma cada texto sobre soberanía,
  territorio, religión y sufragio, y cuáles de esas afirmaciones aparecen en los
  26.
- **Amplitud del sufragio como dato del texto.** Las restricciones censitarias,
  de alfabetización y de sexo están escritas en los propios textos del siglo XIX.
  Es un *proxy* documental de inclusión al nacer, y se puede codificar.
- **Duración frente a especificidad.** Artículos y palabras por texto contra años
  de vigencia. Es un panel intra-país: controla por tradición jurídica, lengua y
  técnica legislativa, cosa que ninguna regresión entre países puede hacer.
- **Cotejo contra una segunda transcripción.** Wikisource tiene 9 de los 26.
  Hoy el corpus histórico es de **fuente única**, que es exactamente lo que el
  resto del proyecto se niega a aceptar para el texto vigente.
