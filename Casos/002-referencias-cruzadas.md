# Caso 002 — La Constitución de 1999 casi no se cita a sí misma

| Campo | Valor |
|---|---|
| **Etiqueta** | **Lean** (las propiedades) + **Lectura** (que el dato sea el texto) |
| Alcance | Los 350 artículos del cuerpo de 1999 |
| Código | [`VenLEAN/Const/Referencias.lean`](../VenLEAN/Const/Referencias.lean) |
| Herramienta | [`herramientas/referencias.py`](../herramientas/referencias.py) |
| Fecha | 10-12-2026 |

---

## El hallazgo

**Cero referencias cruzadas rotas.** Y la razón es más interesante que el dato:

| | |
|---|---|
| Referencias numéricas en todo el texto | **17** |
| …dentro de artículos numerados | **3** |
| …en las Disposiciones Transitorias | **14** |
| Referencias rotas | **0** |

Tres referencias numéricas en 350 artículos. La CRBV de 1999 **evita citar
números de artículo**: dice "de esta Constitución" y "la ley" donde otros textos
dirían "el artículo 258".

Las tres son:

| Desde | Hacia | Materia |
|---|---|---|
| Art. 36 | Art. 33 | renuncia a la nacionalidad |
| Art. 37 | Art. 33 | naturalización |
| Art. 74 | Art. 236 | materias excluidas del referendo |

El artículo más citado de todo el texto es el **33** (nacionalidad), con 3 citas.

## Por qué un resultado negativo vale

Buscábamos el modo de fallo que chiLEAN documentó en Chile: referencias que
apuntan a artículos inexistentes. **Aquí no lo hay, y no por suerte.** El texto
está escrito de forma que ese fallo es casi imposible: si casi nunca cita
números, casi nunca puede citarlos mal.

En este eje concreto, y solo en este, el texto venezolano está mejor construido
de lo que cabría esperar. Decirlo importa tanto como denunciar lo que falla —
**un proyecto que solo encuentra defectos no está midiendo, está acusando.**

## Cobertura: por qué el cero es creíble

Un "cero referencias rotas" solo vale si se buscaron todas. Comprobación:

```
ocurrencias de 'artículo <n>' en prosa (minúscula)  : 17
encabezados 'Artículo <n>' (mayúscula)              : 357
referencias encontradas por la herramienta          : 17
```

**17 de 17.** La separación mayúscula/minúscula distingue encabezados de
referencias: el texto escribe `**_Artículo 33._**` al encabezar y
`...del artículo 33 de esta Constitución` al citar.

## Qué verificó el núcleo — grado **Lean**

```lean
theorem ninguna_referencia_rota : todas.all resuelve = true
theorem hay_diecisiete_referencias : todas.length = 17
theorem solo_tres_en_articulos : refsEnArticulos.length = 3
theorem art33_citado_tres_veces : (todas.filter (·.hacia == 33)).length = 3
```

**Base axiomática: ninguna.** `#print axioms` informa *"does not depend on any
axioms"* — son cómputos puros, el caso más fuerte posible.

## Qué NO verificó el núcleo — grado **Lectura**

Que esa lista **sea** la del texto constitucional. La cadena de confianza:

| Paso | Quién responde |
|---|---|
| PDF → texto | `pdf-to-md.py` — puede fallar |
| texto → cotejo | `cotejar.py` — contrastado contra 2ª edición |
| texto → referencias | `referencias.py` — cobertura 17/17 comprobada |
| referencias → Lean | transcripción a mano — **Lectura** |
| propiedades | núcleo de Lean — **Lean** |

Decir *"Lean demostró que la Constitución no tiene referencias rotas"* sería
**falso**. Lo correcto: *"la extracción encontró 17 referencias con cobertura
comprobada, y el núcleo verifica que las 17 apuntan dentro del rango existente."*

## Nota de método: la primera versión estaba mal

La primera pasada de `cotejar.py` reportó **113 artículos con diferencias
sustantivas** entre las dos ediciones. Era falso, y el error era de la
herramienta:

1. El patrón de encabezado no exigía negrita, así que una referencia en prosa
   corrida —`...del artículo 1º del Estatuto de Funcionamiento...`— se tomaba
   por encabezado y **se tragaba 42.751 caracteres** hasta el siguiente.
2. Los marcadores de encabezado de Markdown (`###`) y un punto suelto se colaban
   en el cuerpo de los artículos.

Corregido, las discrepancias bajaron de 113 a 47, y las revisadas a mano
resultaron también artefactos (el último artículo absorbe el pie del documento).

**Queda registrado porque es el riesgo central del proyecto hecho visible.** Una
herramienta con un error produce cifras con aspecto de hallazgo. Si esas 113 se
hubieran publicado como "las ediciones oficiales difieren en un tercio del
texto", habría sido una acusación grave construida sobre una expresión regular
mal escrita.
