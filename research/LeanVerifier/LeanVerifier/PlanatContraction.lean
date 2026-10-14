import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false

/-!
# Maximal-Height Zero-Motion and Planat Contraction Bridge Identities

This module formalizes:
1. The conjugate-pair contraction contribution to the imaginary zero velocity:
   dy/dt = -1/y - C.
2. The collective contraction algebraic rate for y^2:
   d/dt(y^2) = -2 - 2*y*C.
3. The rational kernel bridge identity and positivity for Planat's logarithmic
   derivative bound:
   P(X) = X^2 + (c^2 + 1 - 6*u)*X + (c^2 - u)*(1 - u) ≥ 0
   for X ≥ 0, 0 ≤ u ≤ 1, and c^2 ≥ 5 (where c = η/y ≥ √5).
-/

variable {F : Type*} [Field F]

/-- Conjugate pair contraction contribution: for the conjugate zero w = x - i*y,
    the numerator is y - (-y) = 2*y and denominator is (2*y)^2 = 4*y^2.
    The contraction force is 2 * (2*y) / (4*y^2) = 1/y. -/
theorem conjugate_zero_contraction (y : F) (h4 : (4 : F) ≠ 0) (hy : y ≠ 0) :
    2 * (2 * y) / (4 * y^2) = 1 / y := by
  field_simp
  ring

/-- The exact rate of change of y(t)^2 under the maximal imaginary height flow:
    2 * y * (- (1/y) - C) = -2 - 2 * y * C.
    When C ≥ 0 and y > 0, the term - 2*y*C is non-positive, so d/dt(y^2) ≤ -2. -/
theorem collective_contraction_algebra (y C : F) (hy : y ≠ 0) :
    2 * y * (- (1 / y) - C) = -2 - 2 * y * C := by
  field_simp

/-- The exact polynomial expansion of the Planat bridge numerator:
    X^2 + (c2 + 1 - 6*u)*X + (c2 - u)*(1 - u) =
    X^2 + (c2 - 5)*X + 6*(1 - u)*X + (c2 - u)*(1 - u). -/
theorem planat_bridge_identity (X c2 u : F) :
    X^2 + (c2 + 1 - 6 * u) * X + (c2 - u) * (1 - u) =
    X^2 + (c2 - 5) * X + 6 * (1 - u) * X + (c2 - u) * (1 - u) := by
  ring

/-- The Planat bridge numerator is non-negative when X ≥ 0, 0 ≤ u ≤ 1, and c2 ≥ 5. -/
theorem planat_bridge_nonneg (X c2 u : ℝ)
    (hX : 0 ≤ X)
    (hc2 : 5 ≤ c2)
    (_hu0 : 0 ≤ u)
    (hu1 : u ≤ 1) :
    0 ≤ X^2 + (c2 + 1 - 6 * u) * X + (c2 - u) * (1 - u) := by
  have h_id : X^2 + (c2 + 1 - 6 * u) * X + (c2 - u) * (1 - u) =
      X^2 + (c2 - 5) * X + 6 * (1 - u) * X + (c2 - u) * (1 - u) := by ring
  rw [h_id]
  have hX2 : 0 ≤ X^2 := sq_nonneg X
  have hc : 0 ≤ c2 - 5 := sub_nonneg.mpr hc2
  have h_term1 : 0 ≤ (c2 - 5) * X := mul_nonneg hc hX
  have hu : 0 ≤ 1 - u := sub_nonneg.mpr hu1
  have h6 : (0 : ℝ) ≤ 6 := by linarith
  have h6u : 0 ≤ 6 * (1 - u) := mul_nonneg h6 hu
  have h_term2 : 0 ≤ 6 * (1 - u) * X := mul_nonneg h6u hX
  have hc2_ge_1 : 1 ≤ c2 := by linarith
  have hc2_u : 0 ≤ c2 - u := sub_nonneg.mpr (le_trans hu1 hc2_ge_1)
  have h_term3 : 0 ≤ (c2 - u) * (1 - u) := mul_nonneg hc2_u hu
  linarith
