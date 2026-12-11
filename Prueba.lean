/-
Archivo de prueba, desechable.

Propósito: confirmar que el núcleo (*kernel*) de Lean está instalado y acepta
demostraciones en esta máquina. Aquí **no** se codifica ningún texto
constitucional real: según la regla de fuentes, ningún artículo se formaliza
antes de poder citarse a un número y fecha de *Gaceta Oficial*.

Eliminar cuando `lake build` pase y exista la estructura real del proyecto.
-/

-- 1. ¿Hace aritmética por cómputo?
example : 2 + 2 = 4 := by rfl

-- 2. ¿Acepta una demostración con hipótesis y reescritura?
theorem periodo_unico {a b n : Nat} (ha : a = n) (hb : b = n) : a = b := by
  rw [ha, hb]

-- 3. ¿Rechaza lo que debe rechazar? Al descomentar, esto DEBE fallar.
--    Si compila, la instalación está mal.
-- example : 2 + 2 = 5 := by rfl

-- 4. ¿Corre `#eval`? (el compilador, no solo el núcleo)
#eval 350  -- artículos de la CRBV de 1999, sin contar disposiciones transitorias
