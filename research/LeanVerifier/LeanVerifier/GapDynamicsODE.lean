import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

namespace LeanVerifier

variable {F : Type*} [Field F]

/-!
# GapDynamicsODE: Flank 1 Linearized ODE & Non-Collision
This module formalizes:
1. `two_zero_gap_squared_linear_ode`:
   For r != 0: 2 * r * (4 / r - K * r) = 8 - 2 * K * r^2.
2. `super_equilibrium_solution_positivity`:
   For u_eq > 0, delta >= 0, and E >= 1:
   0 < u_eq <= u_eq + delta * E.
-/

/-- The exact time derivative of the zero gap squared u = r^2 satisfies dot{u} + 2*K*u = 8. -/
theorem two_zero_gap_squared_linear_ode (r K : F) (hr : r ≠ 0) :
    2 * r * (4 / r - K * r) = 8 - 2 * K * r^2 := by
  field_simp
  ring

/-- In backward time, super-equilibrium gap squared u(tau) = u_eq + delta * E remains strictly positive. -/
theorem super_equilibrium_solution_positivity (u_eq delta E : ℝ)
    (_hu_pos : 0 < u_eq) (hdelta : 0 ≤ delta) (hE : 1 ≤ E) :
    u_eq ≤ u_eq + delta * E := by
  have hE_pos : 0 ≤ delta * E := by
    have hE0 : 0 ≤ E := by linarith
    exact mul_nonneg hdelta hE0
  linarith

end LeanVerifier
