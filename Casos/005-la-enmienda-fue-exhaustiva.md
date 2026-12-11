# Caso 005 — La enmienda de 2009 agotó los límites de reelección que existían

| Campo | Valor |
|---|---|
| **Etiqueta** | **Lean** (la coincidencia de conjuntos) + **Lectura** (qué significa) |
| Código | [`VenLEAN/Const/Reeleccion.lean`](../VenLEAN/Const/Reeleccion.lean) |
| Origen | Prueba falsable propuesta en [`Analisis/ciencia-politica.md`](../Analisis/ciencia-politica.md) §6, medida en [`Analisis/matematica-informacion.md`](../Analisis/matematica-informacion.md) §5.3 |
| Fecha | 10-12-2026 |

---

## La pregunta

Un análisis de ciencia política encargado por el proyecto propuso una prueba
falsable sobre la Enmienda Nº 1:

> Si detrás de la enmienda hay un principio coherente, los cinco artículos
> enmendados deben **agotar** el conjunto de artículos del texto de 1999 que
> imponen un límite de reelección. Si queda alguno fuera, la universalidad es
> incompleta y la omisión es informativa.

Es una pregunta sobre cadenas en el texto, no sobre significado jurídico. Es
decidible, y el proyecto tenía las herramientas para decidirla.

## La respuesta

**Seis** artículos del cuerpo de 1999 mencionan reelección:

| Art. | Cargo | Régimen en 1999 | ¿Enmendado? |
|---|---|---|---|
| 160 | Gobernador o Gobernadora | con límite | **sí** |
| 162 | legisladores estadales | con límite | **sí** |
| 174 | Alcalde o Alcaldesa | con límite | **sí** |
| 192 | diputados a la Asamblea Nacional | con límite | **sí** |
| 230 | Presidente o Presidenta | con límite | **sí** |
| **273** | presidencia del Consejo Moral Republicano | **sin límite ya en 1999** | **no** |

Los cinco con límite son **exactamente** los cinco enmendados. El sexto no se
tocó porque **no tenía límite que quitar**: el Art. 273 ya decía *"pudiendo ser
reelegido o reelegida"*, sin tope, desde 1999.

```lean
theorem enmienda_exhaustiva : conLimite1999 = enmendados2009
theorem queda_uno_fuera : sinLimite1999 = [273]
theorem art273_no_enmendado : ¬ (273 ∈ enmendados2009)
```

Base axiomática: ninguna en los dos primeros.

## Por qué importa

**Descarta una lectura.** Se podía sospechar que los otros cuatro artículos eran
cobertura alrededor del 230 — que lo que importaba era la Presidencia y lo demás
acompañaba. Eso ya no se sostiene como lectura del texto: no había ningún otro
límite de reelección que dejar en pie. La enmienda no seleccionó cinco de entre
muchos candidatos; **agotó los candidatos**.

**La enmienda no inventó una redacción.** El texto resultante de los cinco
artículos converge a la fórmula que el Art. 273 **ya usaba** en el mismo
documento. No se introdujo una forma nueva de decir "reelegible sin tope": se
adoptó la que el texto de 1999 ya tenía para un cargo.

Esto encaja con otra medición: la enmienda consta de **252 caracteres borrados y
cero insertados**. No hay texto nuevo en ninguna parte de ella.

## Lo que esto NO resuelve

Hay una **segunda familia** de cláusulas que limita la permanencia en el cargo
sin usar el verbo *reelegir*, mediante la fórmula *"un único período de N años"*:

| Art. | Cargo | Fórmula |
|---|---|---|
| 264 | magistrados del TSJ | *un único período de doce años* |
| 280 | Defensoría del Pueblo | *un único período de siete años* |

**Esas siguen en pie.** La enmienda agotó una familia de cadenas y no tocó la
otra.

La frontera entre las dos familias coincide con la frontera entre **cargos de
elección popular** y **cargos designados**. Que esa coincidencia revele un
principio articulable —la soberanía del votante en las urnas, que no aplica a
cargos que el votante no elige— es **Lectura**, y una que el proyecto no va a
dictaminar.

El dato comprobable es más modesto y más firme: son dos familias de cadenas
disjuntas, la enmienda agotó una, y la frontera entre ellas coincide con la
frontera entre electos y designados.

## Nota de procedencia

Este caso existe porque dos análisis encargados a perspectivas distintas se
cruzaron: uno propuso la prueba, el otro midió el dato al hacer el censo de
menciones. Ninguno de los dos lo buscaba.

Queda registrado porque es un argumento a favor de encargar lecturas desde
disciplinas que no son la propia — y porque el mismo análisis matemático
encontró, de paso, que el proyecto llevaba seis archivos diciendo que la
supresión del Art. 230 eran "cinco palabras". Eran **once**.
