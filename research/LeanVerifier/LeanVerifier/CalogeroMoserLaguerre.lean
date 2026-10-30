import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Calogero-Moser Dynamics, Off-Line Zero Curvature, and Laguerre-Pólya Invariants

This module formalizes core algebraic identities for the de Bruijn-Newman flow (Cycle 112):
1. `offline_pair_curvature_numerator`: For complex conjugate roots with `I^2 = -1`,
   `(u^2 - y^2) + (u^2 - y^2) = 2 * (u^2 - y^2)`.
2. `offline_pair_center_negative`: Directly beneath an off-line root (`u = 0`),
   the curvature numerator `2 * (0 - y^2) = -2 * y^2 < 0` for all `y ≠ 0`.
3. `laguerre_kernel_algebraic_identity`: The double-integral kernel identity
   `(u - v)^2 * (cu * cv) + 2 * u * v * (cu * cv + su * sv) = (u^2 + v^2) * (cu * cv) + 2 * u * v * (su * sv)`.
4. `calogero_two_body_gap_identity`: For an isolated pair with gap `g = x2 - x1 ≠ 0`,
   the relative velocity is `2 / g - (2 / (-g)) = 4 / g`.
5. `calogero_three_particle_compression`: For 3 symmetric particles with gaps `g > 0`,
   the relative velocity is `3 / g < 4 / g`.
-/

variable {F : Type*} [Field F]

/-- The numerator of the rational sum for an off-line zero pair:
    `(u^2 - y^2) + (u^2 - y^2) = 2 * (u^2 - y^2)`. -/
theorem offline_pair_curvature_numerator (u y : F) :
    (u^2 - y^2) + (u^2 - y^2) = 2 * (u^2 - y^2) := by
  ring

/-- Directly beneath an off-line zero (`u = 0`), the curvature numerator is strictly negative:
    `2 * (0 - y^2) < 0` for all real `y ≠ 0`. -/
theorem offline_pair_center_negative (y : ℝ) (hy : y ≠ 0) :
    2 * (0 - y^2) < 0 := by
  have hy_sq : 0 < y^2 := sq_pos_of_ne_zero hy
  linarith

/-- Double-integral kernel algebraic identity for Laguerre's invariant W(t, z):
    Relates the symmetrized product of derivatives to the cosine difference formula. -/
theorem laguerre_kernel_algebraic_identity (u v cu cv su sv : F) :
    (u - v)^2 * (cu * cv) + 2 * u * v * (cu * cv + su * sv) =
    (u^2 + v^2) * (cu * cv) + 2 * u * v * (su * sv) := by
  ring

/-- Calogero-Moser two-body isolated gap expansion rate:
    `2 / g - 2 / (-g) = 4 / g` for any non-zero gap `g`. -/
theorem calogero_two_body_gap_identity (g : F) (_hg : g ≠ 0) :
    2 / g - 2 / (-g) = 4 / g := by
  rw [div_neg]
  ring

/-- External tidal compression:
    For 3 symmetric particles with gaps `g`, the net relative velocity is `3 / g < 4 / g`. -/
theorem calogero_three_particle_compression (g : ℝ) (hg : 0 < g) :
    (3 : ℝ) / g < 4 / g := by
  exact (div_lt_div_iff_of_pos_right hg).mpr (by norm_num)

/-- Off-line conjugate pair imaginary contraction algebraic identity:
    `y * (-1 / y - 2 * y * C) = -1 - 2 * y^2 * C` for `y ≠ 0`. -/
theorem offline_pair_imaginary_contraction_identity (y C : F) (hy : y ≠ 0) :
    y * (-1 / y - 2 * y * C) = -1 - 2 * y^2 * C := by
  have h1 : y * (-1 / y) = -1 := by
    rw [mul_div_cancel₀ _ hy]
  calc y * (-1 / y - 2 * y * C) = y * (-1 / y) - y * (2 * y * C) := by ring
       _ = -1 - 2 * y^2 * C := by rw [h1]; ring

/-- Off-line conjugate pair quadratic contraction upper bound:
    For any non-negative Coulomb background curvature `C ≥ 0`,
    `-1 - 2 * y^2 * C ≤ -1`. -/
theorem offline_pair_quadratic_decay_bound (y C : ℝ) (hC : 0 ≤ C) :
    -1 - 2 * y^2 * C ≤ -1 := by
  have h_sq : 0 ≤ y^2 := sq_nonneg y
  have h_prod : 0 ≤ 2 * y^2 * C := by positivity
  linarith

/-- Three-particle Coulomb gap evolution algebraic identity:
    The difference `(x3 - x1) - (x3 - x2)` equals the gap `x2 - x1`. -/
theorem calogero_gap_three_body_numerator_identity (x1 x2 x3 : F) :
    (x3 - x1) - (x3 - x2) = x2 - x1 := by
  ring

/-- External Coulomb restoring positivity:
    If `x1 < x2 < x3` and `g = x2 - x1 > 0`, the denominator `(x3 - x2) * (x3 - x1) > 0`. -/
theorem calogero_external_restoring_positivity (x1 x2 x3 : ℝ)
    (h12 : x1 < x2)
    (h23 : x2 < x3) :
    0 < (x3 - x2) * (x3 - x1) := by
  have h1 : 0 < x3 - x2 := sub_pos.mpr h23
  have h2 : 0 < x3 - x1 := sub_pos.mpr (lt_trans h12 h23)
  exact mul_pos h1 h2

/-- Curvature polynomial difference identity over ℝ:
    `((1/2) + 2 * u^2) - 8 * ((1/16) - (1/2) * u^2 + u^4) = 6 * u^2 - 8 * u^4`. -/
theorem curvature_polynomial_identity (u : ℝ) :
    ((1/2 : ℝ) + 2 * u^2) - 8 * ((1/16 : ℝ) - (1/2 : ℝ) * u^2 + u^4) = 6 * u^2 - 8 * u^4 := by
  ring

/-- Curvature polynomial factorization identity over ℝ:
    `6 * u^2 - 8 * u^4 = 2 * u^2 * (3 - 4 * u^2)`. -/
theorem curvature_polynomial_factorization (u : ℝ) :
    (6 : ℝ) * u^2 - 8 * u^4 = 2 * u^2 * (3 - 4 * u^2) := by
  ring

/-- Curvature polynomial non-negativity inside the interval `u^2 ≤ 1/4`:
    If `u^2 ≤ 1/4`, then `0 ≤ 2 * u^2 * (3 - 4 * u^2)`. -/
theorem curvature_polynomial_nonneg (u : ℝ) (hu : u^2 ≤ 1/4) :
    0 ≤ 2 * u^2 * (3 - 4 * u^2) := by
  have h_sq : 0 ≤ u^2 := sq_nonneg u
  have h_term : 0 ≤ 3 - 4 * u^2 := by linarith
  have h_prod : 0 ≤ u^2 * (3 - 4 * u^2) := mul_nonneg h_sq h_term
  linarith

/-- Cycle 117 — Coulomb Two-Body Action Dissipation Identity:
    Gradient flow dissipation `grad1 * v1 + grad2 * v2 = - (v1^2 + v2^2)`
    when `v = -grad V`. -/
theorem coulomb_two_body_action_identity (v1 v2 g1 g2 : ℝ)
    (h1 : v1 = -g1) (h2 : v2 = -g2) :
    g1 * v1 + g2 * v2 = - (v1^2 + v2^2) := by
  subst h1 h2
  ring

/-- Cycle 117 — Coulomb Three-Body Action Dissipation Identity:
    Dissipation rate `g1 * v1 + g2 * v2 + g3 * v3 = - (v1^2 + v2^2 + v3^2)`
    under gradient dynamics `v = -grad V`. -/
theorem coulomb_three_body_action_identity (v1 v2 v3 g1 g2 g3 : ℝ)
    (h1 : v1 = -g1) (h2 : v2 = -g2) (h3 : v3 = -g3) :
    g1 * v1 + g2 * v2 + g3 * v3 = - (v1^2 + v2^2 + v3^2) := by
  subst h1 h2 h3
  ring

/-- Cycle 118 — Gap Curvature Lower Bound Positivity:
    For any zero gap `g > 0`, the universal two-body curvature floor `8 / g^2` is strictly positive. -/
theorem log_concave_two_body_curvature_positivity (g : ℝ) (hg : 0 < g) :
    0 < 8 / g^2 := by
  positivity

/-- Cycle 118 — Laguerre Invariant Strict Positivity Between Roots:
    If `H(x) ≠ 0` and the curvature `Q(x) > 0`, then `W = (H')^2 + H^2 * Q > 0`. -/
theorem laguerre_invariant_w_positivity (H' H Q : ℝ) (hH : H ≠ 0) (hQ : 0 < Q) :
    0 < (H')^2 + H^2 * Q := by
  have hH2 : 0 < H^2 := sq_pos_of_ne_zero hH
  have hProd : 0 < H^2 * Q := mul_pos hH2 hQ
  have hSq : 0 ≤ (H')^2 := sq_nonneg H'
  linarith

/-- Cycle 118 — Laguerre Invariant Strict Positivity At Simple Roots:
    If `H(x) = 0` and `H'(x) ≠ 0` (simple zero), then `W = (H')^2 + H^2 * Q = (H')^2 > 0`. -/
theorem laguerre_invariant_at_simple_root (H' H Q : ℝ) (hH : H = 0) (hH' : H' ≠ 0) :
    0 < (H')^2 + H^2 * Q := by
  subst hH
  have hSq : 0 < (H')^2 := sq_pos_of_ne_zero hH'
  linarith
