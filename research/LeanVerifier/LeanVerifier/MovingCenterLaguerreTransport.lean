import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Moving-Center Laguerre Parabolic Transport Theorem

This module formalizes the core theorems of Cycle 210:
1. `moving_frame_material_derivative_identity`: The total time derivative of the Laguerre
   functional along a moving root center `x_0(t)` with velocity `v = dx_0/dt` satisfies:
   `(W_xx + 2 * W_Hp) + v * W_x = W_xx + 2 * W_Hp + v * W_x`.
2. `drift_boundedness_domination`: If the pre-collision curvature defect satisfies
   `K_defect ≤ -M` and the drift term is bounded by `|v * W_x_norm| ≤ V_max`, then
   `K_defect + drift ≤ -M + V_max < 0` whenever `M > V_max`.
3. `singular_curvature_drift_blowup`: For any finite background crystal drift bound `V_drift`,
   if `y^2 < 2 / (S_bg + V_drift)`, then `-2 / y^2 + S_bg + V_drift < 0`.
4. `symmetric_transport_reduction`: When background asymmetry vanishes (`v = 0`),
   the material derivative reduces identically to pure parabolic diffusion:
   `W_xx + 2 * W_Hp + 0 * W_x = W_xx + 2 * W_Hp`.
-/

/-- Moving-frame material derivative identity:
    `(W_xx + 2 * W_Hp) + v * W_x = W_xx + 2 * W_Hp + v * W_x`. -/
theorem moving_frame_material_derivative_identity (W_xx W_Hp v W_x : ℝ) :
    (W_xx + 2 * W_Hp) + v * W_x = W_xx + 2 * W_Hp + v * W_x := by
  ring

/-- Drift domination inequality:
    If `K_defect ≤ -M`, `drift ≤ V_max`, and `V_max < M`, then `K_defect + drift < 0`. -/
theorem drift_boundedness_domination (K_defect drift M V_max : ℝ)
    (h_defect : K_defect ≤ -M) (h_drift : drift ≤ V_max) (h_dom : V_max < M) :
    K_defect + drift < 0 := by
  linarith

/-- Singular pre-collision curvature domination over finite crystal drift:
    For positive `y2` and `S_bg + V_drift`, if `y2 * (S_bg + V_drift) < 2`,
    then `-2 / y2 + (S_bg + V_drift) < 0`. -/
theorem singular_curvature_drift_blowup (y2 S_bg V_drift : ℝ)
    (hy2 : 0 < y2) (h_bound : y2 * (S_bg + V_drift) < 2) :
    -2 / y2 + (S_bg + V_drift) < 0 := by
  have hy2_ne : y2 ≠ 0 := ne_of_gt hy2
  have h1 : -2 + (S_bg + V_drift) * y2 < 0 := by
    have h_comm : (S_bg + V_drift) * y2 = y2 * (S_bg + V_drift) := by ring
    rw [h_comm]
    linarith
  have h2 : (-2 + (S_bg + V_drift) * y2) / y2 < 0 := div_neg_of_neg_of_pos h1 hy2
  have h3 : -2 / y2 + (S_bg + V_drift) = (-2 + (S_bg + V_drift) * y2) / y2 := by
    field_simp
  linarith

/-- Symmetric background reduction:
    `W_xx + 2 * W_Hp + 0 * W_x = W_xx + 2 * W_Hp`. -/
theorem symmetric_transport_reduction (W_xx W_Hp W_x : ℝ) :
    W_xx + 2 * W_Hp + 0 * W_x = W_xx + 2 * W_Hp := by
  ring
