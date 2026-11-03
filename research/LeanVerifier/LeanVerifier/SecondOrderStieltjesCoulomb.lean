import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Infinite Exterior Coulomb Integral & Second-Order Stieltjes Integration by Parts

This module formalizes the core analytical identities of Cycle 190:
1. `coulomb_kernel_diff_algebra`: Exact difference identity for the regularized Coulomb kernel:
   `((u^2 + y0^2) - ((u + h)^2 + y0^2)) / h = -2 * u - h`.
2. `coulomb_kernel_second_deriv_numerator_algebra`: Exact algebraic identity for the second
   derivative numerator of `g(u) = 1 / (u^2 + y0^2)`:
   `-2 * (u^2 + y0^2) - (-2 * u) * (4 * u) = 6 * u^2 - 2 * y0^2`.
3. `stieltjes_ibp_two_step_boundary`: Exact algebraic composition of two-step Stieltjes boundary terms:
   `-gH * RH + gp_H * R1_H = -(gH * RH - gp_H * R1_H)`.
4. `optimal_exterior_cutoff_floor`: Exact evaluation of the exterior floor `f(H) = A/H - B/H^2`
   at the critical point `H = 2*B/A`:
   `A / (2*B/A) - B / (2*B/A)^2 = A^2 / (4*B)`.
5. `exterior_floor_positivity`: Positivity of the optimized exterior Coulomb floor `A^2 / (4*B) > 0`
   when `A > 0` and `B > 0`.
6. `stieltjes_second_order_convexity_sign`: For `3 * u^2 ≥ y0^2`, the second derivative numerator
   is non-negative: `0 ≤ 6 * u^2 - 2 * y0^2`.
-/

variable {F : Type*} [Field F]

/-- Exact algebraic identity for the difference quotient numerator of `1 / (u^2 + y0^2)`:
    `((u^2 + y0^2) - ((u + h)^2 + y0^2)) / h = -2 * u - h`. -/
theorem coulomb_kernel_diff_algebra (u y0 h : F) (hh : h ≠ 0) :
    ((u^2 + y0^2) - ((u + h)^2 + y0^2)) / h = -2 * u - h := by
  field_simp
  ring

/-- Exact algebraic identity for the second derivative numerator of `1 / (u^2 + y0^2)`:
    `-2 * (u^2 + y0^2) - (-2 * u) * (4 * u) = 6 * u^2 - 2 * y0^2`. -/
theorem coulomb_kernel_second_deriv_numerator_algebra (u y0 : F) :
    -2 * (u^2 + y0^2) - (-2 * u) * (4 * u) = 6 * u^2 - 2 * y0^2 := by
  ring

/-- Two-step Stieltjes boundary algebraic composition:
    `-gH * RH + gp_H * R1_H = -(gH * RH - gp_H * R1_H)`. -/
theorem stieltjes_ibp_two_step_boundary (gH RH gp_H R1_H : F) :
    -gH * RH + gp_H * R1_H = -(gH * RH - gp_H * R1_H) := by
  ring

/-- Exact evaluation of the exterior Coulomb floor `f(H) = A/H - B/H^2` at `H = 2*B/A`:
    `A / (2*B/A) - B / (2*B/A)^2 = A^2 / (4*B)`. -/
theorem optimal_exterior_cutoff_floor (A B : F) (hA : A ≠ 0) (hB : B ≠ 0) :
    A / (2 * B / A) - B / (2 * B / A)^2 = A^2 / (4 * B) := by
  field_simp
  ring

/-- Positivity of the optimized exterior Coulomb floor:
    When `A > 0` and `B > 0`, `0 < A^2 / (4*B)`. -/
theorem exterior_floor_positivity (A B : ℝ) (hA : 0 < A) (hB : 0 < B) :
    0 < A^2 / (4 * B) := by
  have hA2 : 0 < A^2 := sq_pos_of_pos hA
  have h4B : 0 < 4 * B := by linarith
  exact div_pos hA2 h4B

/-- The second derivative of the Coulomb kernel is non-negative outside the inflection radius:
    If `y0^2 ≤ 3 * u^2`, then `0 ≤ 6 * u^2 - 2 * y0^2`. -/
theorem stieltjes_second_order_convexity_sign (u y0 : ℝ) (h_inflection : y0^2 ≤ 3 * u^2) :
    0 ≤ 6 * u^2 - 2 * y0^2 := by
  linarith
