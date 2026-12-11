# Caso 001 — La reelección indefinida es la supresión de once palabras

| Campo | Valor |
|---|---|
| **Etiqueta** | **Lean** (lo verificado por el núcleo) + **Lectura** (lo demás) |
| Artículo | 230 |
| Instrumento | Enmienda Nº 1, G.O. 5.908 Extraordinario, 19-02-2009 |
| Código | [`VenLEAN/Const/Articulo230.lean`](../VenLEAN/Const/Articulo230.lean) |
| Cotejo | [`fuentes/go-5908-2009/COTEJO.md`](../fuentes/go-5908-2009/COTEJO.md) |
| Fecha | 10-12-2026 |

---

## El hallazgo

La Enmienda Nº 1 de 2009 no reescribió el Artículo 230. Le quitó **once palabras**:

| | Texto |
|---|---|
| **1999** | El período presidencial es de seis años. El Presidente o Presidenta de la República puede ser reelegido o reelegida**, de inmediato y por una sola vez, para un nuevo período**. |
| **2009** | El período presidencial es de seis años. El Presidente o Presidenta de la República puede ser reelegido o reelegida. |

Eso es, textualmente, toda la reelección presidencial indefinida: **11 palabras,
56 caracteres**, de un documento de 220.582.

El **período de seis años no cambió**. Lo único que se tocó fue el límite al
número de reelecciones.

---

## Qué verificó el núcleo — grado **Lean**

```lean
theorem descomposicion_1999 : texto1999 = prefijo ++ suprimido ++ sufijo := by rfl
theorem descomposicion_2009 : texto2009 = prefijo ++ sufijo          := by rfl
theorem la_enmienda_cambia_el_texto : texto1999 ≠ texto2009
theorem hubo_supresion : suprimido ≠ ""
```

Tomadas juntas: las dos redacciones comparten **exactamente** el mismo prefijo y
el mismo sufijo, y difieren **exactamente** en `suprimido` — 11 palabras, 56 caracteres. No es un parecido
aproximado ni una comparación por similitud — es igualdad de cadenas comprobada
por el núcleo de Lean.

Que el prefijo sea el mismo identificador en ambos enunciados es lo que hace
verificable la afirmación "el período de seis años no cambió".

**Base axiomática:** solo `propext`, `Classical.choice` y `Quot.sound`. Sin
`sorryAx` (nada admitido sin probar) y sin `Lean.ofReduceBool` (nada delegado al
compilador). `lake build` lo imprime en cada compilación.

## Qué NO verificó el núcleo — grado **Lectura**

1. **Que esas cadenas sean el Artículo 230.** Las transcribió un humano desde los
   documentos. Están cotejadas entre dos ediciones oficiales, carácter por
   carácter, pero la correspondencia entre documento y cadena es juicio humano.
2. **Que el anexo de 2009 derogue el cuerpo de 1999.** Es una lectura del
   Artículo 2 de la Enmienda. Una lectura segura — el Artículo 2 es explícito —
   pero lectura.
3. **Que el artículo se cumpla.** Fuera de alcance, por diseño.

---

## Procedencia

Las cadenas coinciden **exactamente** en dos ediciones oficiales independientes
entre sí en composición tipográfica:

- `cebm-reproduccion.pdf` (CEBM, MD5 `bb3651ed…`)
- `tsj-edicion.pdf` (TSJ, MD5 `2061c4e5…`)

⚠ **Ninguna de las dos es un facsímil de la Gaceta impresa** (issue #5). Son
reproducciones tipográficas oficiales. Para el Art. 230 eso basta porque ambas
coinciden; para los otros cuatro artículos enmendados **no** basta, porque
discrepan.

⚠ La transcripción de Wikisource **omite "o reelegida"** en este mismo artículo.
Es el error de transcripción más grave encontrado en el cotejo, y afecta
justamente al artículo más citado del texto. Sirve de recordatorio de por qué el
cotejo no es opcional.

---

## Por qué este caso vale algo

Porque la afirmación "la enmienda de 2009 estableció la reelección indefinida"
circula constantemente **sin que casi nadie haya visto el cambio**. Aquí está, a
nivel de carácter, con su cita de Gaceta y con la parte comprobable separada de
la interpretable.

Y porque demuestra la mecánica que justifica todo el proyecto: el documento
oficial contiene **dos Artículos 230**, y es el lector quien debe resolver cuál
rige. Esa resolución, hecha a mano, es exactamente donde se cuelan los errores.
