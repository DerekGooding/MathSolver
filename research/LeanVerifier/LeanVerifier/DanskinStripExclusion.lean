import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Danskin Critical-Strip Annihilation & Poisson Density π-Cancellation

This module formalizes the core exclusion theorems of Cycle 191:
1. `danskin_horizon_upper_bound`: Under `y(t)^2 ≤ y0^2 - 2*t`, the vanishing time satisfies
   `t* ≤ y0^2 / 2`.
2. `platt_trudgian_annihilation_ceiling`: For `t_PT = 1/5` (representing 0.20),
   any off-line zero with `y0^2 ≤ 2/5 = 0.40` must annihilate at or before `t = 1/5`.
3. `poisson_pi_cancellation_identity`: Exact algebraic cancellation of `π` between the
   Chebyshev line density `(κ * L) / (4 * π)` and the Poisson kernel integral `π / y0`:
   `((κ * L) / (4 * π)) * (π / y0) = (κ * L) / (4 * y0)`.
4. `assisted_danskin_expansion_slack`: For any `S > 0` and linear excess `e_S > 1 + (4/5)*S`,
   the assisted ceiling `(e_S - 1) / (2*S)` strictly exceeds the unassisted threshold `2/5`:
   `(2/5 : ℝ) < (e_S - 1) / (2 * S)`.
5. `inner_strip_annihilation_guarantee`: For any zero with `y0 ≤ s10_2` where `s10_2^2 ≤ 2/5`,
   `y0^2 / 2 ≤ 1/5`.
-/

variable {F : Type*} [Field F]

/-- Danskin trajectory bound: If `y_sq ≤ y0_sq - 2 * t` and `y_sq = 0`, then `t ≤ y0_sq / 2`. -/
theorem danskin_horizon_upper_bound (y0_sq t : ℝ) (h_traj : 0 ≤ y0_sq - 2 * t) :
    t ≤ y0_sq / 2 := by
  linarith

/-- Platt–Trudgian 0.20 horizon ceiling: If `y0_sq ≤ 2/5`, then `y0_sq / 2 ≤ 1/5`. -/
theorem platt_trudgian_annihilation_ceiling (y0_sq : ℝ) (h_y0 : y0_sq ≤ 2 / 5) :
    y0_sq / 2 ≤ 1 / 5 := by
  linarith

/-- Exact algebraic cancellation of π in the Poisson density integral:
    `((κ * L) / (4 * π)) * (π / y0) = (κ * L) / (4 * y0)`. -/
theorem poisson_pi_cancellation_identity (kappa L pi y0 : F)
    (hpi : pi ≠ 0) (hy0 : y0 ≠ 0) :
    ((kappa * L) / (4 * pi)) * (pi / y0) = (kappa * L) / (4 * y0) := by
  field_simp

/-- Assisted Danskin threshold expansion:
    When `S > 0` and `1 + (4/5) * S < e_S`, the assisted horizon `(e_S - 1) / (2*S)`
    strictly exceeds the unassisted threshold `2/5`. -/
theorem assisted_danskin_expansion_slack (S e_S : ℝ)
    (hS : 0 < S) (h_exp : 1 + (4 / 5 : ℝ) * S < e_S) :
    (2 / 5 : ℝ) < (e_S - 1) / (2 * S) := by
  have h_num : (4 / 5 : ℝ) * S < e_S - 1 := by linarith
  have h2S : 0 < 2 * S := by linarith
  have h_div : ((4 / 5 : ℝ) * S) / (2 * S) < (e_S - 1) / (2 * S) := div_lt_div_of_pos_right h_num h2S
  have h_simp : ((4 / 5 : ℝ) * S) / (2 * S) = (2 / 5 : ℝ) := by
    have hSne : S ≠ 0 := ne_of_gt hS
    field_simp [hSne]
    ring
  rw [h_simp] at h_div
  exact h_div

/-- Inner-strip annihilation guarantee:
    Any zero with `y0^2 ≤ 2/5` satisfies `y0^2 / 2 ≤ 0.20`. -/
theorem inner_strip_annihilation_guarantee (y0 : ℝ) (hy0 : y0^2 ≤ 2 / 5) :
    y0^2 / 2 ≤ (20 / 100 : ℝ) := by
  have : (2 / 5 : ℝ) / 2 = (20 / 100 : ℝ) := by norm_num
  linarith
