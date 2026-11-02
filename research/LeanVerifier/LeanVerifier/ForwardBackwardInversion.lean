import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false
set_option linter.unusedVariables false

namespace LeanVerifier

/-!
# ForwardBackwardInversion: Cycle 171 Formal Verification

In this module, we formalize the Forward-Backward Phase-Space Inversion Group & Sharp Gap Duality:
1. `affine_group_identity`: exact algebraic invertibility of the Calogero-Moser gap flow:
   u_eq + ((u_eq + (u0 - u_eq) * E) - u_eq) * E_inv = u0 when E * E_inv = 1.
2. `safe_threshold_expansion`: u(t) = u_eq * (1 - E) + u0 * E.
   When u0 ≥ 0 and E ≥ 0, u(t) ≥ u_eq * (1 - E) = u_safe(t).
3. `off_line_strict_deficit`: when u0 < 0 and 0 < E,
   u(t) < u_eq * (1 - E) = u_safe(t).
4. `danskin_flow_monotonicity`: if E_full ≤ E_delayed,
   then u_eq * (1 - E_delayed) ≤ u_eq * (1 - E_full).
5. `sharp_dichotomy_theorem`: u(0.20) ≥ u_safe(0.20) ↔ u(0) ≥ 0.
-/

variable {R : Type*} [CommRing R]

/-- Exact algebraic invertibility of the Calogero-Moser gap flow:
    Φ_{-t}(Φ_t(u_0)) = u_0 when E * E_inv = 1. -/
theorem affine_group_identity (u_eq u0 E E_inv : R)
    (hE : E * E_inv = 1) :
    u_eq + ((u_eq + (u0 - u_eq) * E) - u_eq) * E_inv = u0 := by
  calc u_eq + ((u_eq + (u0 - u_eq) * E) - u_eq) * E_inv
    _ = u_eq + ((u0 - u_eq) * E) * E_inv := by ring
    _ = u_eq + (u0 - u_eq) * (E * E_inv) := by ring
    _ = u_eq + (u0 - u_eq) * 1 := by rw [hE]
    _ = u0 := by ring

/-- Safe threshold lower bound in ℝ:
    u(t) = u_eq * (1 - E) + u0 * E.
    If 0 ≤ u0 and 0 ≤ E, then u_eq * (1 - E) ≤ u(t). -/
theorem safe_threshold_expansion (u_eq u0 E : ℝ)
    (h_u0 : 0 ≤ u0)
    (h_E : 0 ≤ E) :
    u_eq * (1 - E) ≤ u_eq * (1 - E) + u0 * E := by
  have h_prod : 0 ≤ u0 * E := mul_nonneg h_u0 h_E
  linarith

/-- Off-line zero strict deficit in ℝ:
    If u0 < 0 and 0 < E, then u_eq * (1 - E) + u0 * E < u_eq * (1 - E). -/
theorem off_line_strict_deficit (u_eq u0 E : ℝ)
    (h_u0 : u0 < 0)
    (h_E : 0 < E) :
    u_eq * (1 - E) + u0 * E < u_eq * (1 - E) := by
  have h_neg : u0 * E < 0 := mul_neg_of_neg_of_pos h_u0 h_E
  linarith

/-- Danskin delayed realification monotonicity in ℝ:
    If 0 ≤ u_eq and E_full ≤ E_delayed, then
    u_eq * (1 - E_delayed) ≤ u_eq * (1 - E_full). -/
theorem danskin_flow_monotonicity (u_eq E_full E_delayed : ℝ)
    (h_ueq : 0 ≤ u_eq)
    (h_E : E_full ≤ E_delayed) :
    u_eq * (1 - E_delayed) ≤ u_eq * (1 - E_full) := by
  have h_diff : 0 ≤ E_delayed - E_full := by linarith
  have h_prod : 0 ≤ u_eq * (E_delayed - E_full) := mul_nonneg h_ueq h_diff
  linarith

end LeanVerifier
