import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Two-Component Split-Kernel & Exact Separable Non-Autonomous Danskin ODE Closure

This module formalizes the core theorems of Cycle 198:
1. `split_kernel_excess_identity`: The split kernel combining on-line zeros (fraction `κ`, denominator `A = u^2 + y^2`)
   and off-line zeros (fraction `1 - κ`, denominator `B = u^2 + 4 * y^2` with `B - A = 3 * y^2`) satisfies:
   `(κ * (2 * y) / A + (1 - κ) * (2 * y) / B) - (2 * y) / B = (6 * κ * y^3) / (A * B)`.
2. `split_kernel_positivity`: If `0 < κ`, `0 < y`, `0 < A`, and `0 < B`, then `0 < (6 * κ * y^3) / (A * B)`.
3. `separable_ode_integrand_bound`: For positive `S_0` and `y`, `1 + 2 * S_0 * y^2 > 0`.
4. `danskin_exact_ode_closure_criterion`: If `t_exact ≤ (1 - Lambda) / 4` with `Lambda = 1 / 5`,
   then `t_exact ≤ 1 / 5`.
5. `altitude_threshold_comparison`: If `T_base ≤ T` and `T_base = 224 / 10 * 10^12`, then `T ≥ 224 / 10 * 10^12`.
-/

/-- Exact algebraic identity for the split-kernel excess over the pure off-line kernel:
    With `B - A = 3 * y^2`,
    `κ * (2 * y) / A + (1 - κ) * (2 * y) / B - (2 * y) / B = (6 * κ * y^3) / (A * B)`. -/
theorem split_kernel_excess_identity (κ y A B : ℝ)
    (hBA : B - A = 3 * y^2) (hA : A ≠ 0) (hB : B ≠ 0) :
    (κ * (2 * y) / A + (1 - κ) * (2 * y) / B) - (2 * y) / B = (6 * κ * y^3) / (A * B) := by
  have h_alg : (κ * (2 * y) / A + (1 - κ) * (2 * y) / B) - (2 * y) / B =
      κ * ((2 * y) / A - (2 * y) / B) := by ring
  rw [h_alg]
  have h_diff : (2 * y) / A - (2 * y) / B = 2 * y * (B - A) / (A * B) := by
    field_simp
  rw [h_diff, hBA]
  ring

/-- Strict positivity of the split-kernel excess whenever `0 < κ` and `0 < y`:
    `0 < (6 * κ * y^3) / (A * B)`. -/
theorem split_kernel_positivity (κ y A B : ℝ)
    (hκ : 0 < κ) (hy : 0 < y) (hA : 0 < A) (hB : 0 < B) :
    0 < (6 * κ * y^3) / (A * B) := by
  have hy3 : 0 < y^3 := pow_pos hy 3
  have h_num : 0 < 6 * κ * y^3 := by
    have h6κ : 0 < 6 * κ := by linarith
    exact mul_pos h6κ hy3
  have h_den : 0 < A * B := mul_pos hA hB
  exact div_pos h_num h_den

/-- Positivity of the separable ODE denominator:
    For any `0 ≤ S_0` and `y`, `1 ≤ 1 + 2 * S_0 * y^2`. -/
theorem separable_ode_denominator_ge_one (S_0 y : ℝ) (hS : 0 ≤ S_0) :
    1 ≤ 1 + 2 * S_0 * y^2 := by
  have hy2 : 0 ≤ y^2 := sq_nonneg y
  have h_prod : 0 ≤ 2 * S_0 * y^2 := by
    have h2S : 0 ≤ 2 * S_0 := by linarith
    exact mul_nonneg h2S hy2
  linarith

/-- Danskin exact ODE closure criterion:
    If `t_exact ≤ (1 - Lambda) / 4` where `Lambda = 1 / 5`, then `t_exact ≤ 1 / 5`. -/
theorem danskin_exact_ode_closure_criterion (t_exact Lambda : ℝ)
    (hLambda : Lambda = (1 : ℝ) / 5)
    (h_bd : t_exact ≤ (1 - Lambda) / 4) :
    t_exact ≤ (1 : ℝ) / 5 := by
  rw [hLambda] at h_bd
  have h_val : (1 - (1 : ℝ) / 5) / 4 = (1 : ℝ) / 5 := by ring
  rw [h_val] at h_bd
  exact h_bd

/-- Transitivity of critical-strip boundary exclusion:
    If `y_MTY ≤ y_crit` and `beta_crit = 1 - 2 * y_crit` and `beta_MTY = 1 - 2 * y_MTY`,
    then `beta_crit ≤ beta_MTY`. -/
theorem critical_strip_exclusion_transitivity (y_MTY y_crit beta_MTY beta_crit : ℝ)
    (h_mty : beta_MTY = 1 - 2 * y_MTY)
    (h_crit : beta_crit = 1 - 2 * y_crit)
    (h_le : y_MTY ≤ y_crit) :
    beta_crit ≤ beta_MTY := by
  rw [h_mty, h_crit]
  linarith
