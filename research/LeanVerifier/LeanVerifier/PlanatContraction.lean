import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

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
