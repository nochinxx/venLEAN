# Caso 004 — Una reforma rechazada también es procedencia

| Campo | Valor |
|---|---|
| **Etiqueta** | **Lean** (la cadena y la reproducción) + **Lectura** (que la cadena esté completa) |
| Código | [`VenLEAN/Reformas/Cadena.lean`](../VenLEAN/Reformas/Cadena.lean) |
| Fecha | 10-12-2026 |

---

## La idea

El texto vigente no se **afirma**: se **deriva** del texto de 1999 más la cadena
de ediciones. Y en esa cadena hay un paso que no cambió nada.

```lean
def cadena : List Edicion :=
  [ { nombre := "Reforma constitucional", anio := 2007
    , fundamento := .referendo "2007-12-02" false
    , aplicada := false }                              -- ← no-edición
  , { nombre := "Enmienda Nº 1", anio := 2009
    , fundamento := .gaceta "5.908 Extraordinario" "2009-02-19"
    , afecta := [160, 162, 174, 192, 230]
    , aplicada := true } ]
```

Un corpus normal omitiría la reforma de 2007, porque no modificó nada. Aquí
ocupa un lugar.

**"Lo que se propuso y se rechazó" es parte de la procedencia.** Quien pregunte
por qué el Art. 230 dice lo que dice merece ver que hubo un intento anterior y
que fracasó. Omitirlo deja la historia incompleta de una forma que favorece a
quien quiera contarla de otro modo.

## La asimetría de las citas

Esto obliga a un detalle de diseño que resultó ser el más revelador del
proyecto:

| Tipo de paso | Qué puede citar |
|---|---|
| Edición aplicada | *Gaceta Oficial*: número y fecha |
| **No-edición** | **Nada de eso.** Nunca se publicó como ley |

Una reforma rechazada solo puede acreditarse con el **resultado electoral** que
la detuvo. Por eso `Fundamento` tiene dos constructores y no uno:

```lean
inductive Fundamento where
  | gaceta (numero : String) (fecha : String)
  | referendo (fecha : String) (aprobado : Bool)
```

No es decoración de tipos. **Es la forma del problema**: la evidencia de que
algo *no* ocurrió es de distinta naturaleza que la evidencia de que ocurrió, y
un sistema que solo sepa citar Gacetas no puede representar un rechazo.

## Qué verificó el núcleo — grado **Lean**

```lean
theorem una_sola_edicion_aplicada : aplicadas.length = 1
theorem reforma_2007_registrada_sin_aplicar :
    cadena.any (fun e => e.anio == 2007 && !e.aplicada) = true
theorem la_cadena_conserva_el_rechazo : cadena.length > aplicadas.length
theorem la_enmienda_afecta_cinco : aplicadas.map (·.afecta.length) = [5]
```

Y la reproducción propiamente dicha:

```lean
theorem replay_articulo_230 :
    aplicarSupresion prefijo suprimido sufijo = texto2009
```

**El texto vigente del Art. 230 se deriva**, no se afirma: sale del texto de
1999 al aplicarle la supresión de la Enmienda. Es la cadena funcionando sobre un
artículo real.

Base axiomática: ninguna en los cuatro primeros; `propext` en la reproducción.

## Qué NO está verificado — grado **Lectura**

- **Que la cadena esté completa.** Que no exista un instrumento posterior sin
  registrar es una afirmación sobre el mundo, no sobre estos datos. En concreto,
  los decretos de la Constituyente de **2017 están sin investigar**
  ([issue #3](https://github.com/nochinxx/venLEAN/issues/3)).
- **Que la reforma de 2007 fuera rechazada.** Se apoya en resultados del CNE
  según prensa: fuentes secundarias.
- **Que el anexo de 2009 derogue el cuerpo de 1999.** Lectura del Artículo 2.

El primero es el más importante y el que menos se puede cerrar desde un
computador. Una cadena incompleta produce un "texto vigente" incorrecto con
todas las apariencias de estar verificado — y el núcleo no tiene forma de
notarlo.
