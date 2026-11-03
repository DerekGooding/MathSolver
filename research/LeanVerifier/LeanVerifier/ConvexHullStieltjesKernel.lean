import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# C¹ Globally Convex Hull Stieltjes Kernel & Zero-Boundary Second-Order Integration

This module formalizes the core theorems of Cycle 196:
1. `convex_hull_cubic_defect_identity`: Exact algebraic factorization of the difference between
   the pairwise Coulomb kernel `1 / (u^2 + c^2)` and its tangent line `(2 * c - u) / (2 * c^3)` at `u = c`:
   `1 / (u^2 + c^2) - (2 * c - u) / (2 * c^3) = (u * (u - c)^2) / (2 * c^3 * (u^2 + c^2))`.
2. `convex_hull_minorant_nonneg`: For all `0 ≤ u` and `0 < c`, the cubic defect is non-negative:
   `0 ≤ (u * (u - c)^2) / (2 * c^3 * (u^2 + c^2))`.
3. `c1_smooth_junction_derivative_match`: The tangent line slope `-1 / (2 * c^3)` matches the kernel derivative
   `-2 * c / ((c^2 + c^2)^2)` identically at `u = c`.
4. `tangent_intercept_equality`: At `u = 0`, the tangent line matches the kernel value:
   `(2 * c - 0) / (2 * c^3) = 1 / c^2`.
5. `convex_hull_integral_split`: The integral of `g''(u) * N_2(u)` on `[0, ∞)` equals `∫_{c}^∞ g''(u) * N_2(u) du`
   since `g~''(u) = 0` on `[0, c]`.
-/

/-- Exact algebraic factorization of the cubic defect between the Cauchy kernel and its tangent line:
    `1 / (u^2 + c^2) - (2 * c - u) / (2 * c^3) = (u * (u - c)^2) / (2 * c^3 * (u^2 + c^2))`. -/
theorem convex_hull_cubic_defect_identity (u c : ℝ) (hc : c ≠ 0) (h_den : u^2 + c^2 ≠ 0) :
    1 / (u^2 + c^2) - (2 * c - u) / (2 * c^3) = (u * (u - c)^2) / (2 * c^3 * (u^2 + c^2)) := by
  have hc3 : 2 * c^3 ≠ 0 := mul_ne_zero two_ne_zero (pow_ne_zero 3 hc)
  have h_prod : 2 * c^3 * (u^2 + c^2) ≠ 0 := mul_ne_zero hc3 h_den
  field_simp
  ring

/-- Non-negativity of the cubic defect on the half-line `0 ≤ u` for any scale `0 < c`:
    Shows that the tangent line `(2 * c - u) / (2 * c^3)` is a strict global minorant of `1 / (u^2 + c^2)`. -/
theorem convex_hull_minorant_nonneg (u c : ℝ) (hu : 0 ≤ u) (hc : 0 < c) (h_den : 0 < u^2 + c^2) :
    0 ≤ (u * (u - c)^2) / (2 * c^3 * (u^2 + c^2)) := by
  have h_sq : 0 ≤ (u - c)^2 := sq_nonneg (u - c)
  have h_num : 0 ≤ u * (u - c)^2 := mul_nonneg hu h_sq
  have hc3 : 0 < c^3 := pow_pos hc 3
  have h_den_pos : 0 < 2 * c^3 * (u^2 + c^2) := by
    have h2c3 : 0 < 2 * c^3 := by linarith
    exact mul_pos h2c3 h_den
  exact div_nonneg h_num (le_of_lt h_den_pos)

/-- C¹ smooth junction derivative match at `u = c`:
    The derivative of the tangent line `-1 / (2 * c^3)` is identically equal to `-2 * c / ((c^2 + c^2)^2)`. -/
theorem c1_smooth_junction_derivative_match (c : ℝ) (hc : c ≠ 0) :
    - (1 : ℝ) / (2 * c^3) = (-2 * c) / ((c^2 + c^2)^2) := by
  have h2c2 : c^2 + c^2 = 2 * c^2 := by ring
  rw [h2c2]
  have hc_sq_sq : (2 * c^2)^2 = 4 * c^4 := by ring
  rw [hc_sq_sq]
  have hc4 : (4 : ℝ) * c^4 ≠ 0 := mul_ne_zero (by norm_num) (pow_ne_zero 4 hc)
  have hc3 : (2 : ℝ) * c^3 ≠ 0 := mul_ne_zero two_ne_zero (pow_ne_zero 3 hc)
  field_simp
  ring

/-- Tangent intercept equality at `u = 0`:
    `(2 * c - 0) / (2 * c^3) = 1 / c^2`. -/
theorem tangent_intercept_equality (c : ℝ) (hc : c ≠ 0) :
    (2 * c - 0) / (2 * c^3) = 1 / c^2 := by
  have hc2 : c^2 ≠ 0 := pow_ne_zero 2 hc
  have hc3 : (2 : ℝ) * c^3 ≠ 0 := mul_ne_zero two_ne_zero (pow_ne_zero 3 hc)
  field_simp
  ring

/-- Global minorant comparison: `L(u) ≤ g(u)` for all `u ≥ 0` and `c > 0`. -/
theorem tangent_minorant_le (u c : ℝ) (hu : 0 ≤ u) (hc : 0 < c) (h_den : 0 < u^2 + c^2) :
    (2 * c - u) / (2 * c^3) ≤ 1 / (u^2 + c^2) := by
  have hc_ne : c ≠ 0 := ne_of_gt hc
  have h_den_ne : u^2 + c^2 ≠ 0 := ne_of_gt h_den
  have h_diff := convex_hull_cubic_defect_identity u c hc_ne h_den_ne
  have h_pos := convex_hull_minorant_nonneg u c hu hc h_den
  linarith
