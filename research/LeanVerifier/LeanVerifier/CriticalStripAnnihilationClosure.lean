import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Critical-Strip Annihilation Closure & Upper-Corridor MTY Elimination

This module formalizes the core theorems of Cycle 194:
1. `danskin_layer_cake_inversion`: Algebraic relationship between the threshold `y0_sq ≤ (e_term - 1) / (2 * S)`
   and the logarithmic annihilation horizon `1 + 2 * S * y0_sq ≤ e_term`.
2. `assisted_threshold_positivity`: If `1 < e_term` and `0 < S`, the assisted threshold `(e_term - 1) / (2 * S)`
   is strictly positive.
3. `assisted_layer_cake_gain`: If `1 + (4/5) * S < e_term`, the assisted threshold strictly exceeds the unassisted
   threshold `2/5`: `(2/5 : ℝ) < (e_term - 1) / (2 * S)`.
4. `complete_mty_annihilation_criterion`: Transitivity of annihilation: if every zero has `y0_sq ≤ y_MTY_sq`
   and `y_MTY_sq ≤ y_crit_sq`, then every zero satisfies `y0_sq ≤ y_crit_sq`.
5. `zero_density_exponent_compression`: If `9078 / 10000 < beta_0`, then `1 - beta_0 < 922 / 10000`
   and the Ingham–Huxley density exponent `(12 / 5 : ℝ) * (1 - beta_0) < 2213 / 10000`.
-/

variable {F : Type*} [Field F]

/-- Layer-cake assisted Danskin inversion:
    If `y0_sq ≤ (e_term - 1) / (2 * S)` and `0 < S`, then `1 + 2 * S * y0_sq ≤ e_term`. -/
theorem danskin_layer_cake_inversion (y0_sq S e_term : ℝ)
    (hS : 0 < S) (h_bd : y0_sq ≤ (e_term - 1) / (2 * S)) :
    1 + 2 * S * y0_sq ≤ e_term := by
  have h2S : 0 < 2 * S := by linarith
  have h_mul := (le_div_iff₀ h2S).mp h_bd
  linarith

/-- Positivity of the assisted threshold whenever the amplification factor exceeds 1. -/
theorem assisted_threshold_positivity (S e_term : ℝ)
    (hS : 0 < S) (he : 1 < e_term) :
    0 < (e_term - 1) / (2 * S) := by
  have h_num : 0 < e_term - 1 := by linarith
  have h2S : 0 < 2 * S := by linarith
  exact div_pos h_num h2S

/-- Assisted layer-cake gain over unassisted Danskin threshold:
    When `1 + (4/5) * S < e_term`, `(2/5 : ℝ) < (e_term - 1) / (2 * S)`. -/
theorem assisted_layer_cake_gain (S e_term : ℝ)
    (hS : 0 < S) (he : 1 + (4 / 5 : ℝ) * S < e_term) :
    (2 / 5 : ℝ) < (e_term - 1) / (2 * S) := by
  have h_num : (4 / 5 : ℝ) * S < e_term - 1 := by linarith
  have h2S : 0 < 2 * S := by linarith
  have h_div : ((4 / 5 : ℝ) * S) / (2 * S) < (e_term - 1) / (2 * S) := div_lt_div_of_pos_right h_num h2S
  have h_simp : ((4 / 5 : ℝ) * S) / (2 * S) = (2 / 5 : ℝ) := by
    have hSne : S ≠ 0 := ne_of_gt hS
    field_simp [hSne]
    ring
  rw [h_simp] at h_div
  exact h_div

/-- Complete MTY strip closure criterion:
    If all zeros satisfy `y0_sq ≤ y_MTY_sq` and `y_MTY_sq ≤ y_crit_sq`,
    then all zeros satisfy `y0_sq ≤ y_crit_sq`. -/
theorem complete_mty_annihilation_criterion (y0_sq y_MTY_sq y_crit_sq : ℝ)
    (h_mty : y0_sq ≤ y_MTY_sq) (h_crit : y_MTY_sq ≤ y_crit_sq) :
    y0_sq ≤ y_crit_sq := by
  linarith

/-- Ingham–Huxley zero-density exponent compression in the surviving strip `beta_0 > 0.9078`:
    Shows that `1 - beta_0 < 0.0922` and `2.4 * (1 - beta_0) < 0.2213`. -/
theorem zero_density_exponent_compression (beta_0 : ℝ)
    (h_beta : (9078 / 10000 : ℝ) < beta_0) :
    1 - beta_0 < (922 / 10000 : ℝ) ∧ (12 / 5 : ℝ) * (1 - beta_0) < (2213 / 10000 : ℝ) := by
  have h1 : 1 - beta_0 < (922 / 10000 : ℝ) := by linarith
  have h2 : (12 / 5 : ℝ) * (1 - beta_0) < (2213 / 10000 : ℝ) := by linarith
  exact ⟨h1, h2⟩
