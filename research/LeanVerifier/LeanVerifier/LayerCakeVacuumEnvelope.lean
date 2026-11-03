import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Layer-Cake Vacuum Envelope & Universal Danskin–Karamata Attraction

This module formalizes the core theorems of Cycle 193:
1. `danskin_offline_pair_positivity`: For any zero with ordinate `0 ≤ y_k ≤ y_max` (with `0 < y_max`),
   both components of the vertical Coulomb pull on `y_max` are non-negative and their sum is strictly positive:
   `0 < (y_max - y_k) / d_minus + (y_max + y_k) / d_plus`.
2. `karamata_endpoint_majorization_identity`: Exact algebraic difference between the critical-line
   and extremal off-line symmetric pair kernel:
   `2 * y_max / (u^2 + y_max^2) - 2 * y_max / (u^2 + 4 * y_max^2) = 6 * y_max^3 / ((u^2 + y_max^2) * (u^2 + 4 * y_max^2))`.
3. `karamata_endpoint_difference_pos`: If `0 < y_max`, `0 < u^2 + y_max^2`, and `0 < u^2 + 4 * y_max^2`,
   the difference is strictly positive.
4. `layer_cake_vacuum_ratio_fourfold`: Exact algebraic identity showing that the layer-cake vacuum
   integral rate `(2 * rho_x^2) / R` is identically `4` times the two-sided cutoff optimum `rho_x^2 / (2 * R)`.
5. `layer_cake_vacuum_strict_improvement`: For positive `rho_x` and `R`, the layer-cake bound strictly exceeds
   the two-sided cutoff bound by a factor of 4.
-/

variable {F : Type*} [Field F]

/-- Danskin off-line pair positivity:
    For any off-line ordinate `0 ≤ y_k ≤ y_max` with `0 < y_max`, the net vertical force kernel
    on the maximal ordinate `y_max` is strictly positive. -/
theorem danskin_offline_pair_positivity (y_max y_k d_minus d_plus : ℝ)
    (hy_max : 0 < y_max) (hy_k_ge : 0 ≤ y_k) (hy_k_le : y_k ≤ y_max)
    (hd_minus : 0 < d_minus) (hd_plus : 0 < d_plus) :
    0 < (y_max - y_k) / d_minus + (y_max + y_k) / d_plus := by
  have h1 : 0 ≤ y_max - y_k := by linarith
  have h2 : 0 < y_max + y_k := by linarith
  have h_term1 : 0 ≤ (y_max - y_k) / d_minus := div_nonneg h1 (le_of_lt hd_minus)
  have h_term2 : 0 < (y_max + y_k) / d_plus := div_pos h2 hd_plus
  linarith

/-- Difference between the Karamata majorization denominators:
    `(u^2 + 4 * y_max^2) - (u^2 + y_max^2) = 3 * y_max^2`. -/
theorem karamata_denom_diff (y_max u : ℝ) :
    (u^2 + 4 * y_max^2) - (u^2 + y_max^2) = 3 * y_max^2 := by
  ring

/-- Karamata endpoint majorization identity:
    With `B - A = 3 * y_max^2`, we have `(2 * y_max) / A - (2 * y_max) / B = (6 * y_max^3) / (A * B)`. -/
theorem karamata_endpoint_majorization_identity (y_max A B : ℝ)
    (hBA : B - A = 3 * y_max^2)
    (hAnz : A ≠ 0) (hBnz : B ≠ 0) :
    (2 * y_max) / A - (2 * y_max) / B = (6 * y_max^3) / (A * B) := by
  have h_alg : (2 * y_max) / A - (2 * y_max) / B = 2 * y_max * (B - A) / (A * B) := by
    field_simp
  rw [h_alg, hBA]
  ring

/-- Strict positivity of the Karamata endpoint difference when `0 < y_max`. -/
theorem karamata_endpoint_difference_pos (y_max A B : ℝ)
    (hy_max : 0 < y_max)
    (hd1 : 0 < A) (hd2 : 0 < B) :
    0 < (6 * y_max^3) / (A * B) := by
  have h_num : 0 < 6 * y_max^3 := by
    have : 0 < y_max^3 := pow_pos hy_max 3
    linarith
  have h_den : 0 < A * B := mul_pos hd1 hd2
  exact div_pos h_num h_den

/-- Exact 4-fold scaling ratio between the layer-cake vacuum rate and the two-sided cutoff:
    `(2 * rho_x^2) / R = 4 * (rho_x^2 / (2 * R))`. -/
theorem layer_cake_vacuum_ratio_fourfold (rho_x R : ℝ) (hR : R ≠ 0) :
    (2 * rho_x^2) / R = 4 * (rho_x^2 / (2 * R)) := by
  have h2R : 2 * R ≠ 0 := mul_ne_zero two_ne_zero hR
  field_simp [hR, h2R]
  ring

/-- Strict improvement of the layer-cake vacuum bound over the two-sided cutoff:
    When `0 < rho_x` and `0 < R`, `rho_x^2 / (2 * R) < (2 * rho_x^2) / R`. -/
theorem layer_cake_vacuum_strict_improvement (rho_x R : ℝ)
    (hrho : 0 < rho_x) (hR : 0 < R) :
    rho_x^2 / (2 * R) < (2 * rho_x^2) / R := by
  have h_rho_sq : 0 < rho_x^2 := pow_pos hrho 2
  have h_base : 0 < rho_x^2 / (2 * R) := by
    have h2R : 0 < 2 * R := by linarith
    exact div_pos h_rho_sq h2R
  have h_id : (2 * rho_x^2) / R = 4 * (rho_x^2 / (2 * R)) := by
    have hRne : R ≠ 0 := ne_of_gt hR
    exact layer_cake_vacuum_ratio_fourfold rho_x R hRne
  rw [h_id]
  linarith
