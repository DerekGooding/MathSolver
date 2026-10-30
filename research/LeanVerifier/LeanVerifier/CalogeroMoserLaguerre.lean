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
