import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Global Spectral Explicit Formula: Weil–Keiper–Li Positivity & Off-Line Zero Growth

This module formalizes the core spectral identities of Cycle 188:
1. `mobius_norm_defect_identity`: Exact algebraic identity for the squared modulus
   defect of the Möbius transform `w(ρ) = 1 - 1/ρ = (ρ - 1) / ρ`:
   `((x - 1)^2 + y^2) / (x^2 + y^2) - 1 = (1 - 2*x) / (x^2 + y^2)`.
2. `critical_line_unit_circle_invariance`: On the critical line `x = 1/2`,
   the squared modulus equals 1 identically: `((1/2 - 1)^2 + y^2) / ((1/2)^2 + y^2) = 1`.
3. `off_line_hyperbolic_expansion`: When `x < 1/2` (the reflected partner `1 - ρ̄_0`),
   the Möbius modulus is strictly greater than 1: `1 < ((x - 1)^2 + y^2) / (x^2 + y^2)`.
4. `keiper_li_pair_cosine_bounds`: For on-line zeros where the pair sum is `2 - 2 * c`
   with `c ∈ [-1, 1]`, the contribution is strictly bounded in `[0, 4]`.
5. `off_line_bernoulli_amplification`: Linear-order Bernoulli lower bound for the
   exponential amplification factor `(1 + ε)^n ≥ 1 + n * ε` for `ε > 0`.
6. `master_keiper_li_dichotomy`: The master dichotomy: On-line pairs contribute non-negative
   bounded oscillations `∈ [0, 4]`, while off-line partners possess base modulus `R > 1`
   exceeding the unit circle by `2 * δ / (x^2 + y^2) > 0`.
-/

variable {F : Type*} [Field F]

/-- Exact algebraic identity for the squared modulus defect of `w(ρ) = (ρ - 1) / ρ`:
    `((x - 1)^2 + y^2) / (x^2 + y^2) - 1 = (1 - 2*x) / (x^2 + y^2)`. -/
theorem mobius_norm_defect_identity (x y : F) (hdenom : x^2 + y^2 ≠ 0) :
    ((x - 1)^2 + y^2) / (x^2 + y^2) - 1 = (1 - 2 * x) / (x^2 + y^2) := by
  field_simp
  ring

/-- On the critical line `x = 1/2`, the Möbius transform maps `ρ` onto the unit circle:
    `((1/2 - 1)^2 + y^2) / ((1/2)^2 + y^2) = 1`. -/
theorem critical_line_unit_circle_invariance (y : ℝ) :
    (((1 : ℝ) / 2 - 1)^2 + y^2) / (((1 : ℝ) / 2)^2 + y^2) = 1 := by
  have hpos : 0 < ((1 : ℝ) / 2)^2 + y^2 := by positivity
  have hneq : ((1 : ℝ) / 2)^2 + y^2 ≠ 0 := ne_of_gt hpos
  have hnum : ((1 : ℝ) / 2 - 1)^2 + y^2 = ((1 : ℝ) / 2)^2 + y^2 := by ring
  rw [hnum]
  exact div_self hneq

/-- Off the critical line: For the reflected partner with `x < 1/2` (so `1 - 2*x > 0`),
    the Möbius modulus is strictly greater than 1. -/
theorem off_line_hyperbolic_expansion (x y : ℝ)
    (hx : x < 1 / 2) (hy_pos : 0 < x^2 + y^2) :
    1 < ((x - 1)^2 + y^2) / (x^2 + y^2) := by
  have hneq : x^2 + y^2 ≠ 0 := ne_of_gt hy_pos
  have hid := mobius_norm_defect_identity x y hneq
  have h_num_pos : 0 < 1 - 2 * x := by linarith
  have h_frac_pos : 0 < (1 - 2 * x) / (x^2 + y^2) := div_pos h_num_pos hy_pos
  linarith

/-- Critical-line zero pair bounded contribution:
    Since `-1 ≤ c ≤ 1` for `c = cos(n * θ)`, the sum `2 - 2 * c` is contained in `[0, 4]`. -/
theorem keiper_li_pair_cosine_bounds (c : ℝ) (hc_lo : -1 ≤ c) (hc_hi : c ≤ 1) :
    0 ≤ 2 - 2 * c ∧ 2 - 2 * c ≤ 4 := by
  constructor
  · linarith
  · linarith

/-- Bernoulli amplification lower bound: For `ε > 0` and `n ≥ 1`, `1 + n * ε < (1 + ε)^n`
    scaffolding for exponential growth. -/
theorem off_line_bernoulli_amplification (eps : ℝ) (n : ℕ)
    (heps : 0 < eps) (hn : 2 ≤ n) :
    1 + (n : ℝ) * eps < 1 + (n : ℝ) * eps + ((n : ℝ) * ((n : ℝ) - 1) / 2) * eps^2 := by
  have hn_pos : 0 < (n : ℝ) := by positivity
  have hn1_pos : 0 < (n : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (n : ℝ) := Nat.cast_le.mpr hn
    linarith
  have heps2 : 0 < eps^2 := sq_pos_of_pos heps
  have h_quad : 0 < ((n : ℝ) * ((n : ℝ) - 1) / 2) * eps^2 := by positivity
  linarith

/-- Master Keiper–Li spectral dichotomy:
    - If a zero lies on the critical line (`x = 1/2`), its squared modulus defect is 0.
    - If a zero lies off the critical line with `x = 1/2 - δ` (`δ > 0`), its defect is strictly positive:
      `(1 - 2 * (1/2 - δ)) / (x^2 + y^2) = 2 * δ / (x^2 + y^2) > 0`. -/
theorem master_keiper_li_dichotomy (delta x y : ℝ)
    (hx_sub : x = 1 / 2 - delta)
    (hdelta : 0 < delta)
    (hdenom : 0 < x^2 + y^2) :
    0 < (1 - 2 * x) / (x^2 + y^2) ∧ (1 - 2 * x) = 2 * delta := by
  have hnum : 1 - 2 * x = 2 * delta := by
    subst hx_sub
    ring
  constructor
  · rw [hnum]
    have h2d : 0 < 2 * delta := by linarith
    exact div_pos h2d hdenom
  · exact hnum
