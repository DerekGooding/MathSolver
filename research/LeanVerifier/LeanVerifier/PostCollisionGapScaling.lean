import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false
set_option linter.unusedVariables false

namespace LeanVerifier

variable {F : Type*} [Field F]

/-!
# PostCollisionGapScaling: Cycle 150 Formal Verification
This module formalizes:
1. `post_collision_linearized_ode_identity`:
   For K ≠ 0: 8 - 2 * K * ((4 / K) * (1 - E)) = 8 * E.
2. `post_collision_gap_positivity`:
   For K > 0 and E < 1: 0 < (4 / K) * (1 - E).
3. `post_collision_repulsion_velocity_positivity`:
   For K > 0 and r^2 < 4 / K: 0 < 8 - 2 * K * r^2.
4. `post_collision_gap_scaling_lower_bound`:
   For K > 0 and (1 - E) ≥ 2 * K * dt * E:
   8 * dt * E ≤ (4 / K) * (1 - E).
-/

/-- The exact post-collision ODE residual identity: 8 - 2*K*u = 8*E for u = (4/K)*(1-E). -/
theorem post_collision_linearized_ode_identity (K E : F) (hK : K ≠ 0) :
    8 - 2 * K * ((4 / K) * (1 - E)) = 8 * E := by
  field_simp
  ring

/-- The post-collision gap squared is strictly positive for any positive elapsed time (E < 1). -/
theorem post_collision_gap_positivity (K E : ℝ) (hK : 0 < K) (hE : E < 1) :
    0 < (4 / K) * (1 - E) := by
  have h_num : 0 < (4 : ℝ) := by norm_num
  have h_div : 0 < (4 : ℝ) / K := div_pos h_num hK
  have h_factor : 0 < 1 - E := by linarith
  exact mul_pos h_div h_factor

/-- Singular repulsion velocity is strictly positive for all sub-equilibrium gaps r^2 < 4/K. -/
theorem post_collision_repulsion_velocity_positivity (K r_sq : ℝ) (hK : 0 < K) (hr : r_sq < 4 / K) :
    0 < 8 - 2 * K * r_sq := by
  have hK_ne : K ≠ 0 := ne_of_gt hK
  have h_cancel : K * (4 / K) = 4 := mul_div_cancel₀ 4 hK_ne
  have h_lt : K * r_sq < K * (4 / K) := mul_lt_mul_of_pos_left hr hK
  rw [h_cancel] at h_lt
  linarith

/-- Post-collision gap lower bound from exponential convexity. -/
theorem post_collision_gap_scaling_lower_bound (K dt E : ℝ) (hK : 0 < K)
    (h_convex : 2 * K * dt * E ≤ 1 - E) :
    8 * dt * E ≤ (4 / K) * (1 - E) := by
  have hK_pos : 0 < 4 / K := by
    have : (0 : ℝ) < 4 := by norm_num
    exact div_pos this hK
  have h_scaled : (4 / K) * (2 * K * dt * E) ≤ (4 / K) * (1 - E) :=
    mul_le_mul_of_nonneg_left h_convex (le_of_lt hK_pos)
  have h_simp : (4 / K) * (2 * K * dt * E) = 8 * dt * E := by
    have hK_ne : K ≠ 0 := ne_of_gt hK
    field_simp
    ring
  linarith

end LeanVerifier
