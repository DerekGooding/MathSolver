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
# MidpointGapBound: Cycle 149 Formal Verification
This module formalizes:
1. `midpoint_gap_exact_identity`:
   For an isolated two-body system with gap r ≠ 0:
   8 * (r^2 / 4)^2 / (r^2 / 2) = r^2.
2. `forward_backward_gap_duality`:
   For positive attenuation factor E > 0:
   u_eq * (1 - E) ≤ u_eq * (1 - E) + u_0 * E ↔ 0 ≤ u_0.
3. `universal_midpoint_gap_lower_bound`:
   For positive W, W_0 with W ≤ W_0 and 8 * H^2 / W ≤ r_sq:
   8 * H^2 / W_0 ≤ r_sq.
-/

/-- The exact midpoint identity: 8 * H(x_mid)^2 / W(x_mid) = r^2 for isolated two zeros. -/
theorem midpoint_gap_exact_identity (r : ℝ) (hr : r ≠ 0) :
    8 * (r^2 / 4)^2 / (r^2 / 2) = r^2 := by
  have h4 : (r^2 / 4)^2 = r^4 / 16 := by ring
  rw [h4]
  field_simp
  ring

/-- Forward-backward gap duality: u(t) exceeds safe threshold iff initial gap squared u_0 ≥ 0. -/
theorem forward_backward_gap_duality (u_eq u_0 E : ℝ) (hE : 0 < E) :
    u_eq * (1 - E) ≤ u_eq * (1 - E) + u_0 * E ↔ 0 ≤ u_0 := by
  constructor
  · intro h
    have h1 : 0 ≤ u_0 * E := by linarith
    by_contra h_neg
    push Not at h_neg
    have h_pos : 0 < -u_0 := neg_pos.mpr h_neg
    have h_prod : 0 < (-u_0) * E := mul_pos h_pos hE
    have h_eq : (-u_0) * E = -(u_0 * E) := by ring
    linarith
  · intro h
    have h1 : 0 ≤ u_0 * E := mul_nonneg h (le_of_lt hE)
    linarith

/-- Universal midpoint lower bound: W(x) ≤ W_0 implies 8 * H^2 / W_0 ≤ r^2. -/
theorem universal_midpoint_gap_lower_bound (H W W_0 r_sq : ℝ)
    (hW_pos : 0 < W) (_hW0_pos : 0 < W_0) (hW_le : W ≤ W_0)
    (h_local : 8 * H^2 / W ≤ r_sq) :
    8 * H^2 / W_0 ≤ r_sq := by
  have hH2_nonneg : 0 ≤ 8 * H^2 := by
    have : 0 ≤ H^2 := sq_nonneg H
    linarith
  have h_inv : 1 / W_0 ≤ 1 / W := one_div_le_one_div_of_le hW_pos hW_le
  have h_scaled : 8 * H^2 * (1 / W_0) ≤ 8 * H^2 * (1 / W) :=
    mul_le_mul_of_nonneg_left h_inv hH2_nonneg
  have h_div0 : 8 * H^2 / W_0 = 8 * H^2 * (1 / W_0) := by ring
  have h_div : 8 * H^2 / W = 8 * H^2 * (1 / W) := by ring
  linarith

end LeanVerifier
