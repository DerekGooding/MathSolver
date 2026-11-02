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
# SingularEnergyInvariant: Cycle 151 Formal Verification
This module formalizes:
1. `singular_energy_cancellation_identity`:
   For y ≠ 0: (-1 / y - 2 * y * S)^2 - 1 / (y^2) = 4 * S * (1 + y^2 * S).
2. `kinetic_surplus_positivity`:
   For S > 0 and any real y: 4 * S ≤ 4 * S * (1 + y^2 * S).
3. `kinetic_surplus_strictly_positive`:
   For S > 0 and any real y: 0 < 4 * S * (1 + y^2 * S).
4. `coulomb_two_body_lower_bound`:
   For d ≠ 0: 1 / (d / 2)^2 + 1 / (d / 2)^2 = 8 / d^2.
-/

/-- Exact algebraic cancellation: the 1/y^2 singularity cancels identically. -/
theorem singular_energy_cancellation_identity (y S : F) (hy : y ≠ 0) :
    (-1 / y - 2 * y * S)^2 - 1 / (y^2) = 4 * S * (1 + y^2 * S) := by
  field_simp
  ring

/-- The kinetic surplus exceeds the 4*S baseline for all real y. -/
theorem kinetic_surplus_positivity (y S : ℝ) (hS : 0 < S) :
    4 * S ≤ 4 * S * (1 + y^2 * S) := by
  have hy2 : 0 ≤ y^2 := sq_nonneg y
  have hy2S : 0 ≤ y^2 * S := mul_nonneg hy2 (le_of_lt hS)
  have h1 : 1 ≤ 1 + y^2 * S := by linarith
  have h4S : 0 ≤ 4 * S := by linarith
  have h_scaled : 4 * S * 1 ≤ 4 * S * (1 + y^2 * S) := mul_le_mul_of_nonneg_left h1 h4S
  linarith

/-- The kinetic surplus is strictly positive for all real y and S > 0. -/
theorem kinetic_surplus_strictly_positive (y S : ℝ) (hS : 0 < S) :
    0 < 4 * S * (1 + y^2 * S) := by
  have h_base : 0 < 4 * S := by linarith
  have h_le : 4 * S ≤ 4 * S * (1 + y^2 * S) := kinetic_surplus_positivity y S hS
  exact lt_of_lt_of_le h_base h_le

/-- Symmetric two-body Coulomb midpoint identity: 2 / (d/2)^2 = 8 / d^2. -/
theorem coulomb_two_body_lower_bound (d : F) (hd : d ≠ 0) :
    1 / (d / 2)^2 + 1 / (d / 2)^2 = 8 / d^2 := by
  field_simp
  ring

end LeanVerifier
