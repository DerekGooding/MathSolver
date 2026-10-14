import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

variable {F : Type*} [LinearOrderedField F]

/-- Maximal imaginary height property: if y > 0 and y_k satisfies y_k ≤ y,
    then the numerator y - y_k is non-negative. -/
theorem maximal_height_diff_nonneg (y y_k : F) (h_max : y_k ≤ y) :
    0 ≤ y - y_k := by
  linarith

/-- Conjugate pair contraction contribution: for the conjugate zero w = x - i*y,
    the numerator is y - (-y) = 2*y and denominator is (2*y)^2 = 4*y^2.
    The contraction force is 2 * (2*y) / (4*y^2) = 1/y. -/
theorem conjugate_zero_contraction (y : F) (hy : y ≠ 0) :
    2 * (2 * y) / (4 * y^2) = 1 / y := by
  field_simp
  ring

/-- Positivity of the collective contraction summand:
    For any zero z_k with y_k ≤ y, if the squared Euclidean distance D = (x - x_k)^2 + (y - y_k)^2 is positive,
    then (y - y_k) / D ≥ 0. -/
theorem collective_summand_nonneg (y y_k D : F) (h_max : y_k ≤ y) (hD : 0 < D) :
    0 ≤ (y - y_k) / D := by
  have h_num : 0 ≤ y - y_k := by linarith
  exact div_nonneg h_num (le_of_lt hD)

/-- Strict contraction bound: If y > 0 and collective sum C ≥ 0,
    then 2 * y * (- (1/y) - C) ≤ -2. -/
theorem collective_contraction_derivative_bound (y C : F) (hy : 0 < y) (hC : 0 ≤ C) :
    2 * y * (- (1 / y) - C) ≤ -2 := by
  have hy_ne : y ≠ 0 := ne_of_gt hy
  have h_alg : 2 * y * (- (1 / y) - C) = -2 - 2 * y * C := by
    field_simp
    ring
  rw [h_alg]
  have h_pos : 0 ≤ 2 * y * C := by
    have h2y : 0 ≤ 2 * y := by linarith
    exact mul_nonneg h2y hC
  linarith
