import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.longLine false

/-!
# Cycle 3/5, W4: Two-Sided Spectral-Perturbation Lemma for Weil-Form Approximants

Formalizes the elementary spectral-perturbation lemma from `research/cycle3/W4_REDUCTION.md`
(variables over `ℝ`, standard axioms only).

Given a unit vector `k = α θ + β w` (`α^2 + β^2 = 1`, `w ⊥ θ`), lowest eigenvalue `ε`,
next spectral point `lam2 > ε`, and `Q_k = α^2 ε + β^2 q_w` with `q_w ≥ lam2`:
* `weil_rayleigh_lower`: `ε ≤ Q_k`
* `weil_perturbation_bound`: `β^2 ≤ (Q_k - ε) / (lam2 - ε)`
* `weil_positivity_iff_closeness`: `β^2 * (q_w - ε) ≤ δ → Q_k - δ ≤ ε`
-/

namespace LeanVerifier.WeilFormReduction

theorem weil_rayleigh_lower {ε lam2 α β q_w Q_k : ℝ}
    (hgap : ε < lam2) (hunit : α ^ 2 + β ^ 2 = 1)
    (hQ : Q_k = α ^ 2 * ε + β ^ 2 * q_w) (hw : lam2 ≤ q_w) :
    ε ≤ Q_k := by
  have hβ : 0 ≤ β ^ 2 := sq_nonneg β
  have h1 : α ^ 2 * ε + β ^ 2 * lam2 ≤ α ^ 2 * ε + β ^ 2 * q_w := by
    linarith [mul_le_mul_of_nonneg_left hw hβ]
  have h2 : ε = α ^ 2 * ε + β ^ 2 * ε := by
    calc ε = 1 * ε := (one_mul ε).symm
    _ = (α ^ 2 + β ^ 2) * ε := by rw [hunit]
    _ = α ^ 2 * ε + β ^ 2 * ε := by ring
  have h3 : β ^ 2 * ε ≤ β ^ 2 * lam2 := mul_le_mul_of_nonneg_left hgap.le hβ
  linarith

theorem weil_perturbation_bound {ε lam2 α β q_w Q_k : ℝ}
    (hgap : ε < lam2) (hunit : α ^ 2 + β ^ 2 = 1)
    (hQ : Q_k = α ^ 2 * ε + β ^ 2 * q_w) (hw : lam2 ≤ q_w) :
    β ^ 2 ≤ (Q_k - ε) / (lam2 - ε) := by
  have hpos : 0 < lam2 - ε := sub_pos.mpr hgap
  rw [le_div_iff₀ hpos]
  have hβ : 0 ≤ β ^ 2 := sq_nonneg β
  have hα : α ^ 2 = 1 - β ^ 2 := by linarith
  have h1 : β ^ 2 * (lam2 - ε) ≤ β ^ 2 * (q_w - ε) := by
    apply mul_le_mul_of_nonneg_left _ hβ
    linarith
  have h2 : β ^ 2 * (q_w - ε) = Q_k - ε := by
    rw [hQ, hα]
    ring
  linarith

theorem weil_positivity_iff_closeness {ε α β q_w Q_k δ : ℝ}
    (hunit : α ^ 2 + β ^ 2 = 1)
    (hQ : Q_k = α ^ 2 * ε + β ^ 2 * q_w)
    (hclose : β ^ 2 * (q_w - ε) ≤ δ) :
    Q_k - δ ≤ ε := by
  have hα : α ^ 2 = 1 - β ^ 2 := by linarith
  have hdiff : Q_k - ε = β ^ 2 * (q_w - ε) := by
    rw [hQ, hα]
    ring
  linarith

/-- **Three-Block Feshbach–Schur Complement Lower Bound (Cycle 6):**
For a unit vector `(u, v, w)` (`u^2 + v^2 + w^2 = 1`) in a three-block decomposition
with lowest block `λ₀`, intermediate block `λ₁ > λ₀`, tail block `M_N`, and couplings `ρ_N, β_N`,
if the intermediate Schur complement `D₂ = M_N - λ₀ - β_N^2 / (λ₁ - λ₀) > 0`, then:
`λ₀ - ρ_N^2 / D₂ ≤ λ₀ u^2 + λ₁ v^2 + M_N w^2 - 2 ρ_N u w - 2 β_N v w`. -/
theorem schur_three_block_lower_bound {lam0 lam1 M_N ρ_N β_N u v w : ℝ}
    (hunit : u ^ 2 + v ^ 2 + w ^ 2 = 1)
    (hgap1 : lam0 < lam1)
    (hschur1 : 0 < M_N - lam0 - β_N ^ 2 / (lam1 - lam0)) :
    lam0 - ρ_N ^ 2 / (M_N - lam0 - β_N ^ 2 / (lam1 - lam0)) ≤
      lam0 * u ^ 2 + lam1 * v ^ 2 + M_N * w ^ 2 - 2 * ρ_N * u * w - 2 * β_N * v * w := by
  set D₁ := lam1 - lam0
  set D₂ := M_N - lam0 - β_N ^ 2 / D₁
  have hD₁ : 0 < D₁ := sub_pos.mpr hgap1
  have hD₂ : 0 < D₂ := hschur1
  have h_id :
      (lam0 * u ^ 2 + lam1 * v ^ 2 + M_N * w ^ 2 - 2 * ρ_N * u * w - 2 * β_N * v * w) -
        (lam0 - ρ_N ^ 2 * u ^ 2 / D₂) =
        D₁ * (v - β_N / D₁ * w) ^ 2 + D₂ * (w - ρ_N * u / D₂) ^ 2 := by
    have hlam0 : lam0 = lam0 * (u ^ 2 + v ^ 2 + w ^ 2) := by rw [hunit, mul_one]
    have hlam1 : lam1 = lam0 + D₁ := by dsimp [D₁]; ring
    have hMN : M_N = lam0 + D₂ + β_N ^ 2 / D₁ := by dsimp [D₂]; ring
    rw [hlam1, hMN]
    have h1 : (lam0 * u ^ 2 + (lam0 + D₁) * v ^ 2 + (lam0 + D₂ + β_N ^ 2 / D₁) * w ^ 2 -
        2 * ρ_N * u * w - 2 * β_N * v * w) - (lam0 - ρ_N ^ 2 * u ^ 2 / D₂) =
        (lam0 * u ^ 2 + (lam0 + D₁) * v ^ 2 + (lam0 + D₂ + β_N ^ 2 / D₁) * w ^ 2 -
        2 * ρ_N * u * w - 2 * β_N * v * w) - (lam0 * (u ^ 2 + v ^ 2 + w ^ 2) - ρ_N ^ 2 * u ^ 2 / D₂) := by
      rw [← hlam0]
    rw [h1]
    field_simp [hD₁.ne', hD₂.ne']
    ring
  have hsq1 : 0 ≤ D₁ * (v - β_N / D₁ * w) ^ 2 := mul_nonneg hD₁.le (sq_nonneg _)
  have hsq2 : 0 ≤ D₂ * (w - ρ_N * u / D₂) ^ 2 := mul_nonneg hD₂.le (sq_nonneg _)
  have hu2 : u ^ 2 ≤ 1 := by nlinarith [sq_nonneg v, sq_nonneg w]
  have htail : ρ_N ^ 2 * u ^ 2 / D₂ ≤ ρ_N ^ 2 / D₂ := by
    apply div_le_div_of_nonneg_right _ hD₂.le
    nlinarith [sq_nonneg ρ_N]
  linarith

#print axioms weil_rayleigh_lower
#print axioms weil_perturbation_bound
#print axioms weil_positivity_iff_closeness
#print axioms schur_three_block_lower_bound

end LeanVerifier.WeilFormReduction
