import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Joint (S, S₁) Moment Conservation & Displaced-Zero Restoration Theorem

This module formalizes the core theorems of Cycle 197:
1. `crossover_difference_identity`: For `Phi_0(u) = rho_x * u^2 - 2 * (R + 1) * u + rho_x * H^2`
   and `Phi_1(u) = rho_x * u^2 - 2 * u - M_1`, their difference satisfies:
   `Phi_1(u) - Phi_0(u) = 2 * R * u - (rho_x * H^2 + M_1)`.
2. `crossover_equality_identity`: At `u_cross = (rho_x * H^2 + M_1) / (2 * R)`, the two envelopes coincide:
   `Phi_1(u_cross) - Phi_0(u_cross) = 0`.
3. `displaced_zero_slope_jump_identity`: The derivative difference `Phi_1'(u) - Phi_0'(u)` identically equals
   the exact evacuated zero count `2 * R`:
   `(2 * rho_x * u - 2) - (2 * rho_x * u - 2 * (R + 1)) = 2 * R`.
4. `crossover_exceeds_vacuum_bound`: If `2 * R * H ≤ rho_x * H^2 + M_1`, then `H ≤ u_cross`.
5. `joint_envelope_restoration_bonus_pos`: For positive `R` and denominator `0 < u_cross^2 + c^2`,
   the discrete restoration bonus `2 * R / (u_cross^2 + c^2)` is strictly positive.
-/

/-- Difference between the second-order S₁ envelope and the first-order S vacuum floor:
    `Phi_1(u) - Phi_0(u) = 2 * R * u - (rho_x * H^2 + M_1)`. -/
theorem crossover_difference_identity (rho_x R H M_1 u : ℝ) :
    (rho_x * u^2 - 2 * u - M_1) - (rho_x * u^2 - 2 * (R + 1) * u + rho_x * H^2) =
    2 * R * u - (rho_x * H^2 + M_1) := by
  ring

/-- Crossover equality identity:
    At `u_cross = (rho_x * H^2 + M_1) / (2 * R)`, `Phi_1(u_cross) = Phi_0(u_cross)`. -/
theorem crossover_equality_identity (rho_x R H M_1 : ℝ) (hR : R ≠ 0) :
    let u_cross := (rho_x * H^2 + M_1) / (2 * R)
    (rho_x * u_cross^2 - 2 * u_cross - M_1) - (rho_x * u_cross^2 - 2 * (R + 1) * u_cross + rho_x * H^2) = 0 := by
  intro u_cross
  have h_diff := crossover_difference_identity rho_x R H M_1 u_cross
  rw [h_diff]
  dsimp [u_cross]
  have h2R : 2 * R ≠ 0 := mul_ne_zero two_ne_zero hR
  field_simp
  ring

/-- Displaced-zero slope jump identity:
    The derivative jump `Phi_1'(u) - Phi_0'(u)` is identically `2 * R` for all `u`. -/
theorem displaced_zero_slope_jump_identity (rho_x R u : ℝ) :
    (2 * rho_x * u - 2) - (2 * rho_x * u - 2 * (R + 1)) = 2 * R := by
  ring

/-- Vacuum crossing criterion:
    If `2 * R * H ≤ rho_x * H^2 + M_1` and `0 < R`, then `H ≤ (rho_x * H^2 + M_1) / (2 * R)`. -/
theorem crossover_exceeds_vacuum_bound (rho_x R H M_1 : ℝ)
    (hR : 0 < R) (h_bound : 2 * R * H ≤ rho_x * H^2 + M_1) :
    H ≤ (rho_x * H^2 + M_1) / (2 * R) := by
  have h2R : 0 < 2 * R := by linarith
  have h_bound' : H * (2 * R) ≤ rho_x * H^2 + M_1 := by
    have h_comm : H * (2 * R) = 2 * R * H := by ring
    rw [h_comm]
    exact h_bound
  exact (le_div_iff₀ h2R).mpr h_bound'

/-- Positivity of the displaced-zero restoration bonus:
    `0 < 2 * R / (u_cross^2 + c^2)` whenever `0 < R` and `0 < u_cross^2 + c^2`. -/
theorem joint_envelope_restoration_bonus_pos (R u_cross c : ℝ)
    (hR : 0 < R) (h_den : 0 < u_cross^2 + c^2) :
    0 < (2 * R) / (u_cross^2 + c^2) := by
  have h_num : 0 < 2 * R := by linarith
  exact div_pos h_num h_den
