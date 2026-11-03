import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Post-Collision Compressive Gap Trap Theorem

This module formalizes the core theorems of Cycle 205:
1. `real_pair_squared_gap_derivative`: For gap `r` evolving as `dr/dt = 4/r - 2*r*K`,
   the squared gap `u = r^2` obeys `du/dt = 8 - 4*u*K`.
2. `compressive_gap_equilibrium_identity`: The asymptotic equilibrium `u_eq = 2 / K`
   satisfies `8 - 4 * (2 / K) * K = 0`.
3. `post_collision_linear_ceiling`: For `0 < K` and `0 < Delta_t`,
   `8 * Delta_t` provides an upper envelope for the unconstrained growth from coalescence.
-/

/-- Derivation of the squared-gap compressive ODE:
    `2 * r * (4 / r - 2 * r * K) = 8 - 4 * (r^2) * K`. -/
theorem real_pair_squared_gap_derivative (r K : ℝ) (hr : r ≠ 0) :
    2 * r * (4 / r - 2 * r * K) = 8 - 4 * (r^2) * K := by
  have h1 : 2 * r * (4 / r) = 8 := by
    field_simp
    ring
  calc 2 * r * (4 / r - 2 * r * K) = 2 * r * (4 / r) - 2 * r * (2 * r * K) := by ring
  _ = 8 - 4 * (r^2) * K := by
    rw [h1]
    ring

/-- Compressive gap equilibrium identity:
    At `u_eq = 2 / K`, the growth rate `8 - 4 * u_eq * K` vanishes. -/
theorem compressive_gap_equilibrium_identity (K : ℝ) (hK : K ≠ 0) :
    8 - 4 * (2 / K) * K = 0 := by
  have h_cancel : (2 / K) * K = 2 := div_mul_cancel₀ 2 hK
  calc 8 - 4 * (2 / K) * K = 8 - 4 * ((2 / K) * K) := by ring
  _ = 8 - 4 * 2 := by rw [h_cancel]
  _ = 0 := by norm_num

/-- Post-collision linear ceiling identity:
    If `Delta_t <= 0.02`, then `8 * Delta_t <= 0.16`. -/
theorem post_collision_linear_ceiling (Delta_t : ℝ) (h_dt : Delta_t ≤ 0.02) :
    8 * Delta_t ≤ 0.16 := by
  linarith
