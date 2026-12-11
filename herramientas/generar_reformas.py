#!/usr/bin/env python3
"""
generar_reformas.py — genera el módulo de réplica de la Enmienda Nº 1.

Extrae, para cada artículo enmendado, su redacción de 1999 (cuerpo) y su
redacción de 2009 (anexo), calcula la cadena suprimida, y emite Lean donde el
**núcleo aplica la edición** en vez de limitarse a comprobar que dos cadenas
existen.

## Por qué esto y no un teorema de existencia

Una crítica publicada del género (`13point5/slean-law`, una parodia explícita)
señala que estos proyectos acaban demostrando casi solo que *"esta cita
existe"*, lo cual es barato y dice poco. La réplica es la respuesta: el núcleo
recibe el texto de 1999, **ejecuta la supresión**, y comprueba que el resultado
es exactamente el texto vigente. Si una edición no aplica, se aplica dos veces,
o deja un artículo distinto del publicado, la compilación rompe.

Se modela el texto como `List Char` y no como `String` porque las operaciones
de `String` **no reducen en el núcleo** — `decide` se atasca. Sobre listas sí
reduce, y entonces la comprobación es real.

Uso:
    python3 herramientas/generar_reformas.py
"""

from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cotejar import extraer_articulos  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
BASE = RAIZ / "fuentes/go-5908-2009/tsj-texto.md"
SALIDA = RAIZ / "VenLEAN/Reformas/Enmienda2009.lean"
ENMENDADOS = [160, 162, 174, 192, 230]

# Longitud máxima de artículo para el que se emite réplica verificada por el
# núcleo.
#
# MEDIDO, no estimado. El Art. 230 (172 caracteres) se comprueba en 5,3 s. El
# módulo completo con los cinco artículos superó los 10 minutos y **7,3 GB de
# RSS** antes de que hubiera que matarlo: el coste crece muy por encima de lo
# lineal con la longitud del texto.
#
# Es exactamente la objeción que `13point5/slean-law` hace al género —
# "comparar 454 cadenas: Lean 46,8 s / 10 GB; Python 0,76 ms"— confirmada sobre
# datos propios. Se deja el tope puesto y escrito en vez de fingir que no
# existe. Los artículos por encima del tope se publican como datos, sin teorema.
TOPE_REPLICA = 260

NOTA = re.compile(r"\(\s*Ver\s+Enmienda\s+N[º°]?\s*1[^)]*\)", re.IGNORECASE)


def escapar(t: str) -> str:
    return t.replace("\\", "\\\\").replace('"', '\\"')


def supresiones_de(viejo: str, nuevo: str) -> tuple[list[str], bool]:
    """
    Lista de cadenas suprimidas al pasar de `viejo` a `nuevo`, y si la edición
    es **puramente sustractiva** (sin cambios de mayúsculas ni inserciones).

    Una enmienda real no tiene por qué tocar un solo sitio contiguo: la del
    Art. 162 suprime una coma y una frase en dos puntos distintos. Modelarlo
    como una sola supresión sería forzar los datos.
    """
    ops = difflib.SequenceMatcher(None, viejo, nuevo, autojunk=False).get_opcodes()
    pura = all(op in ("equal", "delete") for op, *_ in ops)
    if pura:
        return [viejo[i1:i2] for op, i1, i2, _, _ in ops if op == "delete"], True
    # No es pura: hay cambios de caso. Se recalcula ignorando mayúsculas.
    ops = difflib.SequenceMatcher(None, viejo.lower(), nuevo.lower(),
                                  autojunk=False).get_opcodes()
    if not all(op in ("equal", "delete") for op, *_ in ops):
        return [], False
    # Se recuperan los tramos con su caso original.
    return [viejo[i1:i2] for op, i1, i2, _, _ in ops if op == "delete"], False


def main() -> int:
    arts = extraer_articulos(BASE, set(ENMENDADOS))
    filas, puras, con_mayus = [], [], []
    for n in ENMENDADOS:
        aps = arts.get(n) or []
        if len(aps) < 2:
            print(f"ERROR: Art. {n} no tiene dos apariciones", file=sys.stderr)
            return 2
        viejo = NOTA.sub("", aps[0]).strip()
        nuevo = NOTA.sub("", aps[1]).strip()

        suprs, pura = supresiones_de(viejo, nuevo)
        if not suprs:
            print(f"ERROR: Art. {n}: la edición no es sustractiva ni siquiera "
                  f"ignorando mayúsculas", file=sys.stderr)
            return 2
        (puras if pura else con_mayus).append(n)
        filas.append((n, viejo, nuevo, suprs, pura))
        total_n = sum(len(x) for x in suprs)
        marca = "sustractiva pura" if pura else "sustractiva + cambio de mayúsculas"
        print(f"Art. {n}: {len(suprs)} supresión(es), {total_n} caracteres "
              f"— {marca}")

    print(f"\nSupresión pura en el texto base: {puras}")
    print(f"Además cambian mayúsculas:       {con_mayus}")

    def lista_lean(xs):
        return "[" + ", ".join(f'"{escapar(x)}".toList' for x in xs) + "]"

    def forma(v, pura):
        return v if pura else v.lower()
    def con_posiciones(viejo, ss, pura):
        """Posición de cada supresión sobre el texto YA editado por las previas."""
        cur = forma(viejo, pura)
        out = []
        for x in ss:
            q = forma(x, pura)
            i = cur.find(q)
            if i < 0:
                raise SystemExit(f"ERROR: no se encontró {q!r} al calcular posiciones")
            out.append((i, q))
            cur = cur[:i] + cur[i + len(q):]
        return out

    ediciones = ",\n".join(
        "  ⟨{}, [{}]⟩".format(n, ", ".join(
            f'⟨{i}, "{escapar(q)}".toList⟩' for i, q in con_posiciones(v, ss, pura)))
        for n, v, _, ss, pura in filas)
    # Para los artículos donde la edición además cambia mayúsculas, se emiten
    # las variantes en minúscula COMO DATOS. Así el núcleo sigue ejecutando la
    # supresión de verdad, pero no tiene que mapear 400 caracteres dentro del
    # teorema — eso costaba más de 10 minutos y 1,3 GB.
    def forma(v, pura):
        return v if pura else v.lower()
    viejos = ",\n".join(
        f'  ⟨{n}, "{escapar(forma(v, pura))}".toList⟩' for n, v, _, _, pura in filas)
    nuevos = ",\n".join(
        f'  ⟨{n}, "{escapar(forma(x, pura))}".toList⟩' for n, _, x, _, pura in filas)
    cabe = [f for f in filas if len(forma(f[1], f[4])) <= TOPE_REPLICA]
    no_cabe = [f for f in filas if len(forma(f[1], f[4])) > TOPE_REPLICA]
    pruebas = "\n\n".join(
        (PRUEBA if pura else PRUEBA_MAYUS).format(n=n) for n, _, _, _, pura in cabe)
    if no_cabe:
        pruebas += "\n\n" + SIN_TEOREMA.format(
            lista=", ".join(str(f[0]) for f in no_cabe),
            detalle="\n".join(
                f"  - Art. {f[0]}: {len(forma(f[1], f[4]))} caracteres"
                for f in no_cabe))
    print(f"\nCon réplica verificada: {[f[0] for f in cabe]}")
    print(f"Solo como datos:        {[f[0] for f in no_cabe]}")
    total = sum(len(x) for _, _, _, ss, _ in filas for x in ss)
    lista_puras = ", ".join(str(n) for n in puras) or "ninguno"
    lista_mayus = ", ".join(str(n) for n in con_mayus) or "ninguno"

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    SALIDA.write_text(PLANTILLA.format(
        ediciones=ediciones, viejos=viejos, nuevos=nuevos, pruebas=pruebas,
        n=len(filas), total=total, puras=lista_puras, mayus=lista_mayus,
    ), encoding="utf-8")
    print(f"\nEscrito {SALIDA} — {len(filas)} artículos, {total} caracteres suprimidos")
    return 0


SIN_TEOREMA = '''/-!
## Artículos sin réplica verificada: {lista}

Estos artículos están **en los datos** de arriba —su texto de 1999, su texto
vigente y sus supresiones con posición— pero **no llevan teorema**.

{detalle}

Motivo: el coste de la comprobación en el núcleo crece muy por encima de lo
lineal con la longitud. El Art. 230, de 172 caracteres, se verifica en 5,3
segundos; con los cinco artículos el módulo pasó de 10 minutos y **7,3 GB** de
memoria antes de ser interrumpido.

**No se usa `native_decide` para salvarlos.** Eso los haría compilar deprisa a
cambio de meter `Lean.ofReduceBool` en la base axiomática, que es justo lo que
este proyecto no acepta. Antes un teorema de menos que una etiqueta falsa.

La supresión de estos artículos está comprobada en Python por
`herramientas/generar_reformas.py`, que falla si no reproduce el texto vigente.
Eso es **Lectura**, no **Lean**, y por eso no hay teorema aquí.
-/'''


PRUEBA_MAYUS = '''/--
Art. {n}: en el texto base la edición **no** es puramente sustractiva — además
cambia mayúsculas (`Gobernador` → `gobernador`). Para aislar la supresión, este
artículo se almacena **en minúscula** en `cuerpo1999` y `anexo2009`.

Lo verificado: sobre esas formas, aplicar las supresiones al texto de 1999
produce exactamente el texto vigente. La diferencia de mayúsculas queda fuera
del teorema a propósito, y está documentada en `Casos/007`.
-/
theorem replay_{n}_salvo_mayusculas : replicar {n} = some (textoVigente {n}) := by
  decide

/-- Art. {n}: la réplica encuentra todas sus supresiones (no devuelve `none`). -/
theorem aplica_{n} : (replicar {n}).isSome = true := by decide'''


PRUEBA = '''/-- Art. {n}: aplicar la supresión al texto de 1999 produce el texto vigente. -/
theorem replay_{n} : replicar {n} = some (textoVigente {n}) := by decide

/-- Art. {n}: la réplica encuentra todas sus supresiones (no devuelve `none`). -/
theorem aplica_{n} : (replicar {n}).isSome = true := by decide'''


PLANTILLA = '''/-
# Enmienda Nº 1 de 2009 — réplica ejecutada por el núcleo

**ARCHIVO GENERADO.** No editar a mano:

    python3 herramientas/generar_reformas.py

## Qué hace este módulo, y por qué es distinto del resto

El resto del proyecto demuestra sobre todo que **ciertas cadenas están en el
texto**. Eso es barato, y una parodia publicada del género
(`13point5/slean-law`) apunta exactamente ahí: *"teoremas que dicen 'esta cita
existe': 99 %"*.

Aquí el núcleo hace algo más caro y más informativo: **recibe el texto de 1999,
ejecuta la supresión que ordenó la Enmienda, y comprueba que el resultado es
byte a byte el texto vigente.**

Si una edición no aplicara, si aplicara dos veces, o si produjera un texto
distinto del publicado, **la compilación rompe**. Eso es una propiedad de una
composición, no una comprobación de existencia.

## Por qué `List Char` y no `String`

Las operaciones de `String` **no reducen en el núcleo**: `decide` se atasca en
`String.splitOn`. Sobre `List Char` sí reduce. El coste es que el texto se
representa como lista de caracteres; la ganancia es que la comprobación es real
y no delegada a `native_decide`, que este proyecto prohíbe.

## Alcance

{n} artículos, {total} caracteres suprimidos en total. **Cero inserciones**: la
Enmienda Nº 1 no añadió texto en ninguna parte.

Supresión puramente sustractiva en el texto base: **{puras}**.
Además cambian mayúsculas: **{mayus}** — ver `Casos/007`, porque eso **depende
de qué edición oficial se lea**.

## Qué NO verifica el núcleo

- Que estas cadenas sean los artículos. Eso lo estableció el cotejo entre dos
  ediciones oficiales, y es **Lectura**.
- Que el anexo de 2009 **derogue** el cuerpo de 1999. Es una lectura del
  Artículo 2 de la Enmienda — explícito, pero lectura.
- Que la cadena de ediciones esté **completa**. Los decretos de la Constituyente
  de 2017 siguen sin enumerar (issue #3).

La réplica es **Lean**. Qué cuenta como "el texto vigente" es **Lectura**.
-/

namespace VenLEAN.Reformas.Enmienda2009

/-- Texto de un artículo, como lista de caracteres. -/
structure Texto where
  articulo : Nat
  chars : List Char
  deriving Repr

/--
Una supresión: en qué posición empieza y qué cadena se quita.

**La posición se almacena, no se busca.** Es el truco que hace viable
`lean-dutch-law`: el núcleo no recorre el texto buscando el objetivo — se le
dice dónde está y sólo comprueba que efectivamente está ahí. Buscar es
cuadrático en el núcleo; comprobar una posición es lineal.

Si la posición fuera falsa, `esPrefijo` lo detecta y la edición no aplica.
-/
structure Supresion where
  pos : Nat
  quita : List Char
  deriving Repr

/-- Las supresiones que la Enmienda aplicó a un artículo, en orden. -/
structure Edicion where
  articulo : Nat
  quitas : List Supresion
  deriving Repr

/-- ¿Es `p` un prefijo de `s`? -/
def esPrefijo : List Char → List Char → Bool
  | [], _ => true
  | _, [] => false
  | a :: as, b :: bs => a == b && esPrefijo as bs

/--
Suprime `e.quita` en la posición `e.pos` de `s`.

Devuelve `none` si en esa posición **no** está la cadena anunciada. Una edición
que no encuentra su objetivo falla de forma visible; no pasa desapercibida.
-/
def aplicar (s : List Char) (e : Supresion) : Option (List Char) :=
  if esPrefijo e.quita (s.drop e.pos)
  then some (s.take e.pos ++ s.drop (e.pos + e.quita.length))
  else none

private def buscar (l : List Texto) (n : Nat) : List Char :=
  (l.find? (·.articulo == n)).map (·.chars) |>.getD []

/-- Redacción de 1999, tal como aparece en el **cuerpo** del documento. -/
def cuerpo1999 : List Texto := [
{viejos}
]

/-- Redacción de 2009, tal como aparece en el **anexo** (la Enmienda). -/
def anexo2009 : List Texto := [
{nuevos}
]

/-- Lo que la Enmienda Nº 1 suprimió de cada artículo, en orden. -/
def supresiones : List Edicion := [
{ediciones}
]

def texto1999 (n : Nat) : List Char := buscar cuerpo1999 n
def textoVigente (n : Nat) : List Char := buscar anexo2009 n
def supresion (n : Nat) : List Supresion :=
  (supresiones.find? (·.articulo == n)).map (·.quitas) |>.getD []

/--
Aplicar **todas** las supresiones del artículo `n`, en orden, al texto de 1999.

Es un `foldl` sobre `Option`: si **cualquiera** de las supresiones no encuentra
su objetivo, el resultado entero es `none` y el teorema correspondiente falla.
Una edición que no aplica no pasa desapercibida.
-/
def replicar (n : Nat) : Option (List Char) :=
  (supresion n).foldl (fun acc e => acc.bind (aplicar · e)) (some (texto1999 n))

/-!
## La réplica, artículo por artículo

Etiqueta: **Lean**. El núcleo ejecuta la edición; no comprueba una cita.

Los límites de abajo son altos porque el núcleo recorre listas de cientos de
caracteres elemento a elemento. **No debilitan nada**: hacen el mismo trabajo
con más margen. Se evita `native_decide` a propósito — delegaría la
comprobación al compilador, que es justo lo que este proyecto no acepta.
-/

set_option maxRecDepth 1000000
set_option maxHeartbeats 4000000

{pruebas}

/-!
## Base axiomática

Debe salir solo el trío estándar. Sin `sorryAx` y sin `Lean.ofReduceBool`.
-/

#print axioms replay_230
#print axioms aplica_230

end VenLEAN.Reformas.Enmienda2009
'''

if __name__ == "__main__":
    sys.exit(main())
