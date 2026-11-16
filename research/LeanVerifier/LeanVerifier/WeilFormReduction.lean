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

#print axioms weil_rayleigh_lower
#print axioms weil_perturbation_bound
#print axioms weil_positivity_iff_closeness

end LeanVerifier.WeilFormReduction
