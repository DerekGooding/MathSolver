import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false
set_option linter.unusedVariables false

namespace LeanVerifier

variable {F : Type*} [Field F]

/-!
# LaguerreThreePointPositivity: Cycle 152 Formal Verification
This module formalizes:
1. `laguerre_at_zero`:
   If H = 0, then (H')^2 - H * H'' = (H')^2.
2. `laguerre_at_extremum`:
   If H' = 0, then (H')^2 - H * H'' = -H * H''.
3. `laguerre_at_inflection`:
   If H'' = 0, then (H')^2 - H * H'' = (H')^2.
4. `extremum_positivity_of_opposite_signs`:
   If H > 0 and H'' < 0, then 0 < -H * H''.
5. `minimum_positivity_of_opposite_signs`:
   If H < 0 and H'' > 0, then 0 < -H * H''.
6. `inflection_positivity_of_nonzero_deriv`:
   If H' ≠ 0, then 0 < (H')^2.
-/

/-- At any zero of H, Laguerre's invariant reduces to (H')^2. -/
theorem laguerre_at_zero (H Hp Hpp : F) (hH : H = 0) :
    Hp^2 - H * Hpp = Hp^2 := by
  rw [hH]
  ring

/-- At any critical point (extremum) where H' = 0, Laguerre's invariant reduces to -H * H''. -/
theorem laguerre_at_extremum (H Hp Hpp : F) (hHp : Hp = 0) :
    Hp^2 - H * Hpp = -H * Hpp := by
  rw [hHp]
  ring

/-- At any inflection point where H'' = 0, Laguerre's invariant reduces to (H')^2. -/
theorem laguerre_at_inflection (H Hp Hpp : F) (hHpp : Hpp = 0) :
    Hp^2 - H * Hpp = Hp^2 := by
  rw [hHpp]
  ring

/-- At a local maximum (H > 0 and H'' < 0), Laguerre's invariant is strictly positive. -/
theorem extremum_positivity_of_opposite_signs (H Hpp : ℝ) (hH : 0 < H) (hHpp : Hpp < 0) :
    0 < -H * Hpp := by
  have h_neg : 0 < -Hpp := neg_pos.mpr hHpp
  have h_prod : 0 < H * (-Hpp) := mul_pos hH h_neg
  have h_eq : H * (-Hpp) = -H * Hpp := by ring
  linarith

/-- At a local minimum (H < 0 and H'' > 0), Laguerre's invariant is strictly positive. -/
theorem minimum_positivity_of_opposite_signs (H Hpp : ℝ) (hH : H < 0) (hHpp : 0 < Hpp) :
    0 < -H * Hpp := by
  have h_pos : 0 < -H := neg_pos.mpr hH
  have h_prod : 0 < (-H) * Hpp := mul_pos h_pos hHpp
  have h_eq : (-H) * Hpp = -H * Hpp := by ring
  linarith

/-- At any inflection point with non-vanishing derivative, Laguerre's invariant is strictly positive. -/
theorem inflection_positivity_of_nonzero_deriv (Hp : ℝ) (hHp : Hp ≠ 0) :
    0 < Hp^2 := by
  exact sq_pos_of_ne_zero hHp

end LeanVerifier
