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
# QuarticSourceExplosion: Cycle 166 Formal Verification

In this module, we formalize the Quartic Source Explosion Theorem:
1. `critical_point_source_laguerre_relation`: at any critical point where H_1 = 0,
   2 * W^2 ≡ H_0^2 * S.
2. `two_body_curvature_identity`: exact polynomial sum-of-squares decomposition
   r^2 * (r - s)^2 + r^2 * s^2 - 8 * s^2 * (r - s)^2 = (r - 2 * s)^2 * (r^2 + 2 * s * (r - s)).
3. `two_body_curvature_nonneg`: in ℝ, for 0 ≤ s and 0 ≤ r - s, the numerator is non-negative.
4. `quartic_source_lower_bound_scaling`: in ℝ, if |H_2| ≥ (8 / r^2) * |H_0|,
   then S = 2 H_2^2 ≥ (128 / r^4) * H_0^2.
5. `critical_point_source_formula`: S = 2 H_2^2 at H_1 = 0.
-/

variable {R : Type*} [CommRing R]

/-- Fundamental relation between parabolic source S and Laguerre invariant W at a critical point (H_1 = 0):
    2 * W^2 = H_0^2 * S
    where W = - H_0 H_2 and S = 2 H_2^2. -/
theorem critical_point_source_laguerre_relation (H0 H2 : R) :
    2 * (- H0 * H2)^2 = H0^2 * (2 * H2^2) := by
  ring

/-- Exact polynomial identity for the two-body Coulomb curvature lower bound:
    r^2 (r - s)^2 + r^2 s^2 - 8 s^2 (r - s)^2 = (r - 2s)^2 * (r^2 + 2s (r - s)). -/
theorem two_body_curvature_identity (r s : R) :
    r^2 * (r - s)^2 + r^2 * s^2 - 8 * s^2 * (r - s)^2 =
    (r - 2 * s)^2 * (r^2 + 2 * s * (r - s)) := by
  ring

/-- At a critical point H_1 = 0, source S = 2 (H_2^2 - H_1 H_3) simplifies to 2 H_2^2. -/
theorem critical_point_source_formula (H2 H3 : R) :
    2 * (H2^2 - (0 : R) * H3) = 2 * H2^2 := by
  ring

/-- In ℝ, the Coulomb curvature numerator is non-negative on [0, r]:
    For 0 ≤ s and 0 ≤ r - s, (r - 2s)^2 * (r^2 + 2s(r - s)) ≥ 0. -/
theorem two_body_curvature_nonneg (r s : ℝ)
    (hs : 0 ≤ s)
    (hrs : 0 ≤ r - s) :
    0 ≤ (r - 2 * s)^2 * (r^2 + 2 * s * (r - s)) := by
  have h_sq : 0 ≤ (r - 2 * s)^2 := sq_nonneg (r - 2 * s)
  have h_r_sq : 0 ≤ r^2 := sq_nonneg r
  have h_prod : 0 ≤ 2 * s * (r - s) := by
    have h2s : 0 ≤ 2 * s := by linarith
    exact mul_nonneg h2s hrs
  have h_bracket : 0 ≤ r^2 + 2 * s * (r - s) := by linarith
  exact mul_nonneg h_sq h_bracket

/-- In ℝ, the quartic source lower bound:
    If (64 / r^4) * H_0^2 ≤ H_2^2, then (128 / r^4) * H_0^2 ≤ 2 * H_2^2. -/
theorem quartic_source_lower_bound_scaling (H0 H2 r : ℝ)
    (h_curv : (64 / r^4) * H0^2 ≤ H2^2) :
    (128 / r^4) * H0^2 ≤ 2 * H2^2 := by
  have h_eq : (128 / r^4) * H0^2 = 2 * ((64 / r^4) * H0^2) := by ring
  rw [h_eq]
  linarith

end LeanVerifier
