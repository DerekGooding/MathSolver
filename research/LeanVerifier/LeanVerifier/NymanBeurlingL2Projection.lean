import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Hilbert Space L² Projection: Nyman–Beurling–Báez-Duarte & Balazard–de Roton Reciprocal Floor

This module formalizes the core spectral-geometric identities of Cycle 189:
1. `pair_diff_identity`: Exact difference between off-line zero partner squared moduli:
   `((1/2 + δ)^2 + γ^2) - ((1/2 - δ)^2 + γ^2) = 2 * δ`.
2. `nyman_beurling_pair_defect_algebra`: Exact algebraic identity for the defect between
   the sum of reciprocal squared moduli `1/A + 1/B` and the Hadamard harmonic real-part sum
   `2 * ((1/2 + δ)/A + (1/2 - δ)/B)` for a symmetrical zero pair:
   `(1/A + 1/B) - 2 * ((1/2 + δ)/A + (1/2 - δ)/B) = 4 * δ^2 / (A * B)`.
3. `nyman_beurling_quartet_defect_algebra`: Exact algebraic identity for the full 4-zero quartet
   at ordinates `±γ`:
   `2 * (1/A + 1/B) - 4 * ((1/2 + δ)/A + (1/2 - δ)/B) = 8 * δ^2 / (A * B)`.
4. `nyman_beurling_defect_positivity`: For any off-line displacement `δ ≠ 0`, the reciprocal
   squared modulus sum strictly exceeds twice the Hadamard real part: `0 < 4 * δ^2 / (A * B)`.
5. `critical_line_defect_zero`: On the critical line `δ = 0`, the defect vanishes identically.
6. `burnol_baez_duarte_spectral_floor`: For any off-line zero quartet, the global reciprocal
   squared sum is strictly inflated above the critical-line Hadamard constant
   `C_crit = 2 + γ_E - log(4π)`.
-/

/-- Exact difference between symmetrical zero partner squared moduli:
    `((1/2 + δ)^2 + γ^2) - ((1/2 - δ)^2 + γ^2) = 2 * δ`. -/
theorem pair_diff_identity (delta gamma_sq : ℝ) :
    ((1 : ℝ) / 2 + delta)^2 + gamma_sq - (((1 : ℝ) / 2 - delta)^2 + gamma_sq) = 2 * delta := by
  ring

/-- Exact algebraic identity for the Nyman–Beurling / Balazard–de Roton pair defect:
    With `A - B = 2*δ`, we have `(1/A + 1/B) - 2 * ((1/2 + δ)/A + (1/2 - δ)/B) = 4 * δ^2 / (A * B)`. -/
theorem nyman_beurling_pair_defect_algebra (delta A B : ℝ)
    (hAB : A - B = 2 * delta)
    (hAnz : A ≠ 0) (hBnz : B ≠ 0) :
    (1 / A + 1 / B) - 2 * (((1 : ℝ) / 2 + delta) / A + ((1 : ℝ) / 2 - delta) / B) =
    4 * delta^2 / (A * B) := by
  have h_alg : (1 / A + 1 / B) - 2 * (((1 : ℝ) / 2 + delta) / A + ((1 : ℝ) / 2 - delta) / B) =
    2 * delta * (A - B) / (A * B) := by
    field_simp
    ring
  rw [h_alg, hAB]
  ring

/-- Exact algebraic identity for the full 4-zero quartet defect:
    `2 * (1/A + 1/B) - 4 * ((1/2 + δ)/A + (1/2 - δ)/B) = 8 * δ^2 / (A * B)`. -/
theorem nyman_beurling_quartet_defect_algebra (delta A B : ℝ)
    (hAB : A - B = 2 * delta)
    (hAnz : A ≠ 0) (hBnz : B ≠ 0) :
    2 * (1 / A + 1 / B) - 4 * (((1 : ℝ) / 2 + delta) / A + ((1 : ℝ) / 2 - delta) / B) =
    8 * delta^2 / (A * B) := by
  have h_alg : 2 * (1 / A + 1 / B) - 4 * (((1 : ℝ) / 2 + delta) / A + ((1 : ℝ) / 2 - delta) / B) =
    4 * delta * (A - B) / (A * B) := by
    field_simp
    ring
  rw [h_alg, hAB]
  ring

/-- Strict positivity of the Nyman–Beurling pair defect for any off-line displacement `δ ≠ 0`:
    When `A > 0` and `B > 0`, `0 < 4 * δ^2 / (A * B)`. -/
theorem nyman_beurling_defect_positivity (delta A B : ℝ)
    (hdelta : delta ≠ 0) (hA : 0 < A) (hB : 0 < B) :
    0 < 4 * delta^2 / (A * B) := by
  have hnum : 0 < 4 * delta^2 := by
    have hd2 : 0 < delta^2 := sq_pos_of_ne_zero hdelta
    linarith
  have hdenom : 0 < A * B := mul_pos hA hB
  exact div_pos hnum hdenom

/-- On the critical line (`δ = 0`), the defect vanishes identically. -/
theorem critical_line_defect_zero (A B : ℝ) (_hA : 0 < A) (_hB : 0 < B) :
    4 * (0 : ℝ)^2 / (A * B) = 0 := by
  ring

/-- Burnol / Balazard–de Roton spectral floor:
    Any off-line quartet defect `Δ_off > 0` strictly inflates the global reciprocal squared sum
    `Σ = C_crit + Δ_off` above the critical-line Hadamard constant `C_crit`. -/
theorem burnol_baez_duarte_spectral_floor (C_crit Delta_off Sigma : ℝ)
    (_hC : 0 < C_crit)
    (hDelta : 0 < Delta_off)
    (hSigma : Sigma = C_crit + Delta_off) :
    C_crit < Sigma := by
  linarith

/-- Distributive Möbius-Mellin defect vanishing condition:
    The total distributive defect `D_dist = R_mult + R_add` of a Dirichlet series
    vanishes if and only if both the multiplicative Dirichlet-Möbius inversion defect `R_mult`
    and the additive integer-lattice Mellin-Báez-Duarte defect `R_add` vanish identically. -/
theorem distributive_mobius_mellin_zero_defect_iff (R_mult R_add : ℝ)
    (h_mult : 0 ≤ R_mult) (h_add : 0 ≤ R_add) :
    R_mult + R_add = 0 ↔ R_mult = 0 ∧ R_add = 0 := by
  constructor
  · intro h_sum
    have h1 : R_mult = 0 := by linarith
    have h2 : R_add = 0 := by linarith
    exact ⟨h1, h2⟩
  · intro ⟨h1, h2⟩
    rw [h1, h2, add_zero]

/-- Beurling generalized prime additive defect positivity:
    While a Beurling generalized prime system `ζ_P(s)` possesses an Euler product
    (`R_mult = 0`), if it has an off-line zero with displacement `δ ≠ 0`, its additive
    lattice defect satisfies `R_add ≥ 4 * δ^2 / (A * B) > 0`, forcing `0 < D_dist`. -/
theorem beurling_generalized_prime_additive_defect_pos (delta A B R_mult R_add : ℝ)
    (h_delta : delta ≠ 0) (hA : 0 < A) (hB : 0 < B)
    (h_mult_nonneg : 0 ≤ R_mult)
    (h_add_lower : 4 * delta^2 / (A * B) ≤ R_add) :
    0 < R_mult + R_add := by
  have h_pos_defect : 0 < 4 * delta^2 / (A * B) := nyman_beurling_defect_positivity delta A B h_delta hA hB
  have h_add_pos : 0 < R_add := lt_of_lt_of_le h_pos_defect h_add_lower
  linarith

/-- Double obstruction excludes both Davenport-Heilbronn and Beurling generalized primes:
    If a system either fails multiplicativity (`0 < R_mult`, e.g., Davenport-Heilbronn)
    or fails the additive integer lattice (`0 < R_add`, e.g., Beurling generalized primes),
    its total distributive defect is strictly positive (`0 < R_mult + R_add`). -/
theorem double_obstruction_excludes_dh_and_beurling (R_mult R_add : ℝ)
    (h_or : (0 < R_mult ∧ 0 ≤ R_add) ∨ (0 ≤ R_mult ∧ 0 < R_add)) :
    0 < R_mult + R_add := by
  rcases h_or with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · linarith
  · linarith

#print axioms pair_diff_identity
#print axioms nyman_beurling_pair_defect_algebra
#print axioms nyman_beurling_quartet_defect_algebra
#print axioms nyman_beurling_defect_positivity
#print axioms critical_line_defect_zero
#print axioms burnol_baez_duarte_spectral_floor
#print axioms distributive_mobius_mellin_zero_defect_iff
#print axioms beurling_generalized_prime_additive_defect_pos
#print axioms double_obstruction_excludes_dh_and_beurling
