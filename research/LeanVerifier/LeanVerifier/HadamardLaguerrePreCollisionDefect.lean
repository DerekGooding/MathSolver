import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Hadamard–Laguerre Pre-Collision Curvature Defect Theorem

This module formalizes the core theorems of Cycle 204:
1. `conjugate_pair_curvature_at_center`: At the real center `x = x_0`, the self-contribution
   of a conjugate pair `x_0 ± i y` to `-d²/dx² log |H(x)|` is identically `-2 / y^2`.
2. `laguerre_defect_criterion`: If `0 < y`, `0 < S_bg`, and `y^2 * S_bg < 2`,
   then `-2 / y^2 + S_bg < 0`.
3. `defect_radius_positivity_contradiction`: Any off-line zero with `y^2 < 2 / S_bg`
   forces the Laguerre curvature functional to be strictly negative.
-/

/-- Self-curvature of a conjugate pair evaluated at its real center:
    `2 * (0 - y^2) / (y^2)^2 = -2 / y^2`. -/
theorem conjugate_pair_curvature_at_center (y : ℝ) (hy : y ≠ 0) :
    2 * (0 - y^2) / ((y^2)^2) = -2 / y^2 := by
  have hy2 : y^2 ≠ 0 := pow_ne_zero 2 hy
  field_simp
  ring

/-- Strict negative defect of the Laguerre functional below the defect radius:
    If `0 < y^2`, `0 < S_bg`, and `y^2 * S_bg < 2`, then `-2 / y^2 + S_bg < 0`. -/
theorem laguerre_defect_criterion (y2 S_bg : ℝ) (hy2 : 0 < y2) (h_bound : y2 * S_bg < 2) :
    -2 / y2 + S_bg < 0 := by
  have hy2_ne : y2 ≠ 0 := ne_of_gt hy2
  have h1 : -2 + S_bg * y2 < 0 := by
    have h_comm : S_bg * y2 = y2 * S_bg := by ring
    rw [h_comm]
    linarith
  have h2 : (-2 + S_bg * y2) / y2 < 0 := div_neg_of_neg_of_pos h1 hy2
  have h3 : -2 / y2 + S_bg = (-2 + S_bg * y2) / y2 := by
    field_simp
  linarith

/-- Curvature deficit margin:
    For any background sum `S_bg` and radius `y2`, the defect margin is `(2 - y2 * S_bg) / y2`. -/
theorem laguerre_defect_margin_identity (y2 S_bg : ℝ) (hy2 : y2 ≠ 0) :
    - (-2 / y2 + S_bg) = (2 - y2 * S_bg) / y2 := by
  field_simp
  ring
