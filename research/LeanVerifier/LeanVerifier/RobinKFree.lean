import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.Harmonic.EulerMascheroni
import Mathlib.Analysis.SpecialFunctions.Log.Basic

set_option linter.style.header false
set_option linter.style.longLine false

/-!
# Robin's inequality for t-free integers: the elementary (Solé–Planat) step

Everything here is stated against Mathlib's own `ArithmeticFunction.sigma` and
`Real.eulerMascheroniConstant`. Nothing analytic is assumed.

What is proved:
* `sigma_prime_pow_div`: `σ₁(p^a)/p^a = ∑_{i ≤ a} p^{-i}`.
* `sigma_div_le_of_tfree`: if no prime `p` has `p^t ∣ n`, then
  `σ₁(n)/n ≤ ∏_{p ∣ n} ∑_{i < t} p^{-i}` (this is `Ψ_t(n)/n` of Solé–Planat).
* `robinHolds_of_tfree_bound`: for a `t`-free `n`, Robin's inequality follows from the single
  analytic inequality `∏_{p ∣ n} ∑_{i<t} p^{-i} < e^γ log log n`.

What is NOT proved here: that analytic inequality. In the project it is the content of the
informal proof and interval certificates (`robin_tfree_independent_audit.py`,
`robin_ca_height_cert.py`). This file is the formal reduction step, not the theorem.
-/

namespace LeanVerifier.RobinKFree

open ArithmeticFunction Finset
open scoped ArithmeticFunction.sigma

/-- Robin's inequality at `n`, stated with Mathlib's `σ` and Euler–Mascheroni constant. -/
def RobinHolds (n : ℕ) : Prop :=
  (σ 1 n : ℝ) < Real.exp Real.eulerMascheroniConstant * n * Real.log (Real.log n)

/-- `n` is `t`-free: no prime power `p^t` divides `n`. -/
def TFree (t n : ℕ) : Prop := ∀ p : ℕ, p.Prime → ¬ p ^ t ∣ n

theorem sigma_prime_pow_div {p : ℕ} (hp : p.Prime) (a : ℕ) :
    (σ 1 (p ^ a) : ℝ) / (p : ℝ) ^ a = ∑ i ∈ range (a + 1), ((p : ℝ)⁻¹) ^ i := by
  have hp0 : (p : ℝ) ≠ 0 := by exact_mod_cast hp.ne_zero
  rw [sigma_one_apply_prime_pow hp, div_eq_iff (pow_ne_zero _ hp0)]
  push_cast
  rw [Finset.sum_mul]
  rw [← Finset.sum_range_reflect (fun k => (p : ℝ) ^ k) (a + 1)]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hia : i ≤ a := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
  rw [inv_pow, show a + 1 - 1 - i = a - i by omega, pow_sub₀ _ hp0 hia]
  ring

theorem sum_inv_pow_mono {p : ℕ} {m n : ℕ} (hmn : m ≤ n) :
    ∑ i ∈ range m, ((p : ℝ)⁻¹) ^ i ≤ ∑ i ∈ range n, ((p : ℝ)⁻¹) ^ i := by
  apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.mpr hmn)
  intro i _ _
  positivity

theorem sigma_div_le_of_tfree {t n : ℕ} (hn : n ≠ 0) (ht : TFree t n) :
    (σ 1 n : ℝ) / n ≤ ∏ p ∈ n.primeFactors, ∑ i ∈ range t, ((p : ℝ)⁻¹) ^ i := by
  have hsig : (σ 1 n : ℝ) = ∏ p ∈ n.primeFactors, (σ 1 (p ^ n.factorization p) : ℝ) := by
    rw [isMultiplicative_sigma.multiplicative_factorization (σ 1) hn, Finsupp.prod,
      Nat.support_factorization]
    push_cast
    rfl
  have hnat : (n : ℝ) = ∏ p ∈ n.primeFactors, ((p : ℝ) ^ n.factorization p) := by
    conv_lhs => rw [← Nat.prod_factorization_pow_eq_self hn]
    rw [Finsupp.prod, Nat.support_factorization]
    push_cast
    rfl
  rw [hsig, hnat, ← Finset.prod_div_distrib]
  apply Finset.prod_le_prod₀
  · intro p hp
    have hpp : p.Prime := Nat.prime_of_mem_primeFactors hp
    have : (0 : ℝ) < (p : ℝ) ^ n.factorization p := by
      have : (0 : ℝ) < p := by exact_mod_cast hpp.pos
      positivity
    positivity
  · intro p hp
    have hpp : p.Prime := Nat.prime_of_mem_primeFactors hp
    rw [sigma_prime_pow_div hpp]
    apply sum_inv_pow_mono
    -- the exponent of `p` in `n` is `< t`, because `p ^ t ∤ n`
    by_contra hlt
    rw [not_le] at hlt
    exact ht p hpp ((hpp.pow_dvd_iff_le_factorization hn).mpr (by omega))

/-- The formal reduction: for `t`-free `n ≥ 3`, Robin's inequality follows from the single
analytic bound on `Ψ_t(n)/n`. The bound itself is not proved here. -/
theorem robinHolds_of_tfree_bound {t n : ℕ} (hn : 3 ≤ n) (ht : TFree t n)
    (hbound : ∏ p ∈ n.primeFactors, ∑ i ∈ range t, ((p : ℝ)⁻¹) ^ i
      < Real.exp Real.eulerMascheroniConstant * Real.log (Real.log n)) :
    RobinHolds n := by
  have hn0 : n ≠ 0 := by omega
  have hnpos : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have h := lt_of_le_of_lt (sigma_div_le_of_tfree hn0 ht) hbound
  unfold RobinHolds
  rw [div_lt_iff₀ hnpos] at h
  linarith [h]

#print axioms sigma_prime_pow_div
#print axioms sigma_div_le_of_tfree
#print axioms robinHolds_of_tfree_bound

end LeanVerifier.RobinKFree
