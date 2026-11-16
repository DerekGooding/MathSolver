import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.Harmonic.EulerMascheroni
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Complex.ExponentialBounds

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

/-- **Robin (1984), Proposition 1 (Convexity Interpolation):**
If `N₁, N₂ ≥ 3` satisfy `RobinHolds`, `log n = (1 - θ) log N₁ + θ log N₂` for `θ ∈ [0, 1]`,
and `n` is dominated by the `ε`-maximizer envelope at `N₁` and `N₂`, then `RobinHolds n` holds.
Uses Mathlib's `Real.strictConcaveOn_log_Ioi` for concavity of `log ∘ log`. -/
theorem robinHolds_of_chord_bound {N₁ N₂ n : ℕ} (hN₁ : 3 ≤ N₁) (hN₂ : 3 ≤ N₂) (hn : 3 ≤ n)
    (hR₁ : RobinHolds N₁) (hR₂ : RobinHolds N₂)
    {θ ε : ℝ} (hθ0 : 0 ≤ θ) (hθ1 : θ ≤ 1)
    (hlog : Real.log n = (1 - θ) * Real.log N₁ + θ * Real.log N₂)
    (hmax₁ : Real.log ((σ 1 n : ℝ) / n) - ε * Real.log n
      ≤ Real.log ((σ 1 N₁ : ℝ) / N₁) - ε * Real.log N₁)
    (hmax₂ : Real.log ((σ 1 n : ℝ) / n) - ε * Real.log n
      ≤ Real.log ((σ 1 N₂ : ℝ) / N₂) - ε * Real.log N₂) :
    RobinHolds n := by
  have h1 : (1 : ℝ) < N₁ := by exact_mod_cast (by omega : 1 < N₁)
  have h2 : (1 : ℝ) < N₂ := by exact_mod_cast (by omega : 1 < N₂)
  have h3 : (1 : ℝ) < n := by exact_mod_cast (by omega : 1 < n)
  have hN₁pos : (0 : ℝ) < N₁ := by positivity
  have hN₂pos : (0 : ℝ) < N₂ := by positivity
  have hnpos : (0 : ℝ) < n := by positivity
  have hexp1_lt_3 : Real.exp 1 < 3 := lt_trans Real.exp_one_lt_d9 (by norm_num)
  have hlog3 : 1 < Real.log (3 : ℝ) := by
    rw [← Real.log_exp 1]
    exact Real.log_lt_log (Real.exp_pos 1) hexp1_lt_3
  have hlN₁_gt1 : 1 < Real.log N₁ := lt_of_lt_of_le hlog3 (Real.log_le_log (by norm_num) (by exact_mod_cast hN₁))
  have hlN₂_gt1 : 1 < Real.log N₂ := lt_of_lt_of_le hlog3 (Real.log_le_log (by norm_num) (by exact_mod_cast hN₂))
  have hln_gt1 : 1 < Real.log n := lt_of_lt_of_le hlog3 (Real.log_le_log (by norm_num) (by exact_mod_cast hn))
  have hlN₁ : 0 < Real.log N₁ := by linarith
  have hlN₂ : 0 < Real.log N₂ := by linarith
  have hln : 0 < Real.log n := by linarith
  have hllN₁ : 0 < Real.log (Real.log N₁) := Real.log_pos hlN₁_gt1
  have hllN₂ : 0 < Real.log (Real.log N₂) := Real.log_pos hlN₂_gt1
  have hlln : 0 < Real.log (Real.log n) := Real.log_pos hln_gt1
  have hs1pos : (0 : ℝ) < (σ 1 N₁ : ℝ) / N₁ := by
    have : 0 < σ 1 N₁ := ArithmeticFunction.sigma_pos 1 N₁ (by omega)
    positivity
  have hs2pos : (0 : ℝ) < (σ 1 N₂ : ℝ) / N₂ := by
    have : 0 < σ 1 N₂ := ArithmeticFunction.sigma_pos 1 N₂ (by omega)
    positivity
  have hsnpos : (0 : ℝ) < (σ 1 n : ℝ) / n := by
    have : 0 < σ 1 n := ArithmeticFunction.sigma_pos 1 n (by omega)
    positivity
  -- Combine the two ε-maximizer inequalities with weights (1 - θ) and θ
  have hcomb : Real.log ((σ 1 n : ℝ) / n)
      ≤ (1 - θ) * Real.log ((σ 1 N₁ : ℝ) / N₁) + θ * Real.log ((σ 1 N₂ : ℝ) / N₂) := by
    have ha := mul_le_mul_of_nonneg_left hmax₁ (by linarith : 0 ≤ 1 - θ)
    have hb := mul_le_mul_of_nonneg_left hmax₂ hθ0
    have hsum := add_le_add ha hb
    have hid1 : (1 - θ) * (Real.log ((σ 1 n : ℝ) / n) - ε * Real.log n) +
        θ * (Real.log ((σ 1 n : ℝ) / n) - ε * Real.log n) =
        Real.log ((σ 1 n : ℝ) / n) - ε * Real.log n := by ring
    have hid2 : (1 - θ) * (Real.log ((σ 1 N₁ : ℝ) / N₁) - ε * Real.log N₁) +
        θ * (Real.log ((σ 1 N₂ : ℝ) / N₂) - ε * Real.log N₂) =
        (1 - θ) * Real.log ((σ 1 N₁ : ℝ) / N₁) + θ * Real.log ((σ 1 N₂ : ℝ) / N₂) -
        ε * ((1 - θ) * Real.log N₁ + θ * Real.log N₂) := by ring
    rw [hid1, hid2, ← hlog] at hsum
    linarith
  -- Helper: concavity of Real.log on (0, ∞) from log(t) ≤ t - 1
  have jensen_log : ∀ {a b t : ℝ}, 0 < a → 0 < b → 0 ≤ t → t ≤ 1 →
      (1 - t) * Real.log a + t * Real.log b ≤ Real.log ((1 - t) * a + t * b) := by
    intro a b t ha hb ht0 ht1
    have hm : 0 < (1 - t) * a + t * b := by
      by_cases htz : t = 0
      · subst htz; simpa using ha
      · have htp : 0 < t := lt_of_le_of_ne ht0 (Ne.symm htz)
        nlinarith
    have ha_le : Real.log (a / ((1 - t) * a + t * b)) ≤ a / ((1 - t) * a + t * b) - 1 :=
      Real.log_le_sub_one_of_pos (div_pos ha hm)
    have hb_le : Real.log (b / ((1 - t) * a + t * b)) ≤ b / ((1 - t) * a + t * b) - 1 :=
      Real.log_le_sub_one_of_pos (div_pos hb hm)
    rw [Real.log_div ha.ne' hm.ne'] at ha_le
    rw [Real.log_div hb.ne' hm.ne'] at hb_le
    have h1m : 0 ≤ 1 - t := by linarith
    have hc := add_le_add (mul_le_mul_of_nonneg_left ha_le h1m) (mul_le_mul_of_nonneg_left hb_le ht0)
    have hsum : (1 - t) * (a / ((1 - t) * a + t * b) - 1) + t * (b / ((1 - t) * a + t * b) - 1) = 0 := by
      field_simp [hm.ne']
      ring
    linarith
  -- Convert RobinHolds N₁, N₂ into log inequalities
  have hR₁_log : Real.log ((σ 1 N₁ : ℝ) / N₁)
      < Real.eulerMascheroniConstant + Real.log (Real.log (Real.log N₁)) := by
    unfold RobinHolds at hR₁
    have hdiv : (σ 1 N₁ : ℝ) / N₁ < Real.exp Real.eulerMascheroniConstant * Real.log (Real.log N₁) := by
      rw [div_lt_iff₀ hN₁pos]
      linarith [show Real.exp Real.eulerMascheroniConstant * Real.log (Real.log N₁) * N₁ =
        Real.exp Real.eulerMascheroniConstant * N₁ * Real.log (Real.log N₁) by ring]
    have hlog_lt := Real.log_lt_log hs1pos hdiv
    rw [Real.log_mul (Real.exp_pos _).ne' hllN₁.ne', Real.log_exp] at hlog_lt
    exact hlog_lt
  have hR₂_log : Real.log ((σ 1 N₂ : ℝ) / N₂)
      < Real.eulerMascheroniConstant + Real.log (Real.log (Real.log N₂)) := by
    unfold RobinHolds at hR₂
    have hdiv : (σ 1 N₂ : ℝ) / N₂ < Real.exp Real.eulerMascheroniConstant * Real.log (Real.log N₂) := by
      rw [div_lt_iff₀ hN₂pos]
      linarith [show Real.exp Real.eulerMascheroniConstant * Real.log (Real.log N₂) * N₂ =
        Real.exp Real.eulerMascheroniConstant * N₂ * Real.log (Real.log N₂) by ring]
    have hlog_lt := Real.log_lt_log hs2pos hdiv
    rw [Real.log_mul (Real.exp_pos _).ne' hllN₂.ne', Real.log_exp] at hlog_lt
    exact hlog_lt
  -- Weighted average of strict inequalities (since (1-θ) + θ = 1 and both ≥ 0)
  have hstrict : (1 - θ) * Real.log ((σ 1 N₁ : ℝ) / N₁) + θ * Real.log ((σ 1 N₂ : ℝ) / N₂)
      < Real.eulerMascheroniConstant
        + ((1 - θ) * Real.log (Real.log (Real.log N₁)) + θ * Real.log (Real.log (Real.log N₂))) := by
    by_cases hθzero : θ = 0
    · subst hθzero; simp [hR₁_log]
    · have hθpos : 0 < θ := lt_of_le_of_ne hθ0 (Ne.symm hθzero)
      have ha := mul_le_mul_of_nonneg_left hR₁_log.le (by linarith : 0 ≤ 1 - θ)
      have hb := mul_lt_mul_of_pos_left hR₂_log hθpos
      linarith
  -- Concavity of log ∘ log on (1, ∞)
  have hconc1 : (1 - θ) * Real.log (Real.log N₁) + θ * Real.log (Real.log N₂)
      ≤ Real.log (Real.log n) := by
    simpa [← hlog] using jensen_log hlN₁ hlN₂ hθ0 hθ1
  have hconc2 : (1 - θ) * Real.log (Real.log (Real.log N₁)) + θ * Real.log (Real.log (Real.log N₂))
      ≤ Real.log ((1 - θ) * Real.log (Real.log N₁) + θ * Real.log (Real.log N₂)) :=
    jensen_log hllN₁ hllN₂ hθ0 hθ1
  have hconc3 : Real.log ((1 - θ) * Real.log (Real.log N₁) + θ * Real.log (Real.log N₂))
      ≤ Real.log (Real.log (Real.log n)) := by
    have hpos_mid : 0 < (1 - θ) * Real.log (Real.log N₁) + θ * Real.log (Real.log N₂) := by
      by_cases htz : θ = 0
      · subst htz; simpa using hllN₁
      · have htp : 0 < θ := lt_of_le_of_ne hθ0 (Ne.symm htz)
        nlinarith
    exact Real.log_le_log hpos_mid hconc1
  -- Exponentiate back to RobinHolds n
  have hfinal_log : Real.log ((σ 1 n : ℝ) / n)
      < Real.log (Real.exp Real.eulerMascheroniConstant * Real.log (Real.log n)) := by
    rw [Real.log_mul (Real.exp_pos _).ne' hlln.ne', Real.log_exp]
    linarith
  have hfinal_div : (σ 1 n : ℝ) / n < Real.exp Real.eulerMascheroniConstant * Real.log (Real.log n) :=
    (Real.log_lt_log_iff hsnpos (mul_pos (Real.exp_pos _) hlln)).mp hfinal_log
  unfold RobinHolds
  rw [div_lt_iff₀ hnpos] at hfinal_div
  linarith [show Real.exp Real.eulerMascheroniConstant * Real.log (Real.log n) * n =
    Real.exp Real.eulerMascheroniConstant * n * Real.log (Real.log n) by ring]

/-- **t-CA Partition Lemma:**
For `t`-free `n ≠ 0` whose prime factors `> x₂` all have exponent `≤ 1`,
`σ₁(n)/n` splits into the `t`-truncated product on `p ≤ x₂` and `(1 + p⁻¹)` on `p > x₂`. -/
theorem tca_layer_split {t n x₂ : ℕ} (hn : n ≠ 0) (ht : TFree t n)
    (h1 : ∀ p ∈ n.primeFactors, x₂ < p → n.factorization p ≤ 1) :
    (σ 1 n : ℝ) / n ≤
      (∏ p ∈ n.primeFactors.filter (· ≤ x₂), ∑ i ∈ range t, ((p : ℝ)⁻¹) ^ i) *
      (∏ p ∈ n.primeFactors.filter (x₂ < ·), (1 + (p : ℝ)⁻¹)) := by
  have hsig : (σ 1 n : ℝ) = ∏ p ∈ n.primeFactors, (σ 1 (p ^ n.factorization p) : ℝ) := by
    rw [isMultiplicative_sigma.multiplicative_factorization (σ 1) hn, Finsupp.prod,
      Nat.support_factorization]
    push_cast; rfl
  have hnat : (n : ℝ) = ∏ p ∈ n.primeFactors, ((p : ℝ) ^ n.factorization p) := by
    conv_lhs => rw [← Nat.prod_factorization_pow_eq_self hn]
    rw [Finsupp.prod, Nat.support_factorization]
    push_cast; rfl
  rw [hsig, hnat, ← Finset.prod_div_distrib]
  have hsplit : n.primeFactors = n.primeFactors.filter (· ≤ x₂) ∪ n.primeFactors.filter (x₂ < ·) := by
    ext p
    simp only [Finset.mem_union, Finset.mem_filter]
    constructor
    · intro hp
      by_cases hle : p ≤ x₂
      · exact Or.inl ⟨hp, hle⟩
      · exact Or.inr ⟨hp, Nat.lt_of_not_le hle⟩
    · rintro (⟨hp, _⟩ | ⟨hp, _⟩) <;> exact hp
  have hdisj : Disjoint (n.primeFactors.filter (· ≤ x₂)) (n.primeFactors.filter (x₂ < ·)) := by
    rw [Finset.disjoint_left]
    intro p hp1 hp2
    simp only [Finset.mem_filter] at hp1 hp2
    omega
  conv_lhs => rw [hsplit, Finset.prod_union hdisj]
  apply mul_le_mul
  · apply Finset.prod_le_prod₀
    · intro p hp
      have hpp := Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1
      have : (0 : ℝ) < (p : ℝ) ^ n.factorization p := by
        have : (0 : ℝ) < p := by exact_mod_cast hpp.pos
        positivity
      positivity
    · intro p hp
      have hp' := (Finset.mem_filter.mp hp).1
      have hpp := Nat.prime_of_mem_primeFactors hp'
      rw [sigma_prime_pow_div hpp]
      apply sum_inv_pow_mono
      by_contra hlt; rw [not_le] at hlt
      exact ht p hpp ((hpp.pow_dvd_iff_le_factorization hn).mpr (by omega))
  · apply Finset.prod_le_prod₀
    · intro p hp
      have hpp := Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1
      have : (0 : ℝ) < (p : ℝ) ^ n.factorization p := by
        have : (0 : ℝ) < p := by exact_mod_cast hpp.pos
        positivity
      positivity
    · intro p hp
      have hp' := (Finset.mem_filter.mp hp).1
      have hgt : x₂ < p := (Finset.mem_filter.mp hp).2
      have hpp := Nat.prime_of_mem_primeFactors hp'
      rw [sigma_prime_pow_div hpp]
      have hexp := h1 p hp' hgt
      have hsub := sum_inv_pow_mono (p := p) (show n.factorization p + 1 ≤ 2 by omega)
      have htwo : ∑ i ∈ range 2, ((p : ℝ)⁻¹) ^ i = 1 + (p : ℝ)⁻¹ := by
        simp [Finset.sum_range_succ]
      linarith
  · apply Finset.prod_nonneg
    intro p hp
    have hpp := Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1
    have : (0 : ℝ) < (p : ℝ) ^ n.factorization p := by
      have : (0 : ℝ) < p := by exact_mod_cast hpp.pos
      positivity
    positivity
  · apply Finset.prod_nonneg
    intro p _
    positivity

/-- **Three-Layer t-CA Partition Lemma (Cycle 6):**
For `t`-free `n ≠ 0` and thresholds `x₃ ≤ x₂`, if prime factors in `(x₃, x₂]` have exponent `≤ 2`
and prime factors `> x₂` have exponent `≤ 1`, then `σ₁(n)/n` splits into three bounded layer products. -/
theorem tca_three_layer_split {t n x₃ x₂ : ℕ} (hn : n ≠ 0) (ht : TFree t n) (hx : x₃ ≤ x₂)
    (h2 : ∀ p ∈ n.primeFactors, x₃ < p → p ≤ x₂ → n.factorization p ≤ 2)
    (h1 : ∀ p ∈ n.primeFactors, x₂ < p → n.factorization p ≤ 1) :
    (σ 1 n : ℝ) / n ≤
      (∏ p ∈ n.primeFactors.filter (· ≤ x₃), ∑ i ∈ range t, ((p : ℝ)⁻¹) ^ i) *
      (∏ p ∈ n.primeFactors.filter (fun p => x₃ < p ∧ p ≤ x₂),
        (1 + (p : ℝ)⁻¹ + ((p : ℝ)⁻¹) ^ 2)) *
      (∏ p ∈ n.primeFactors.filter (x₂ < ·), (1 + (p : ℝ)⁻¹)) := by
  have hsig : (σ 1 n : ℝ) = ∏ p ∈ n.primeFactors, (σ 1 (p ^ n.factorization p) : ℝ) := by
    rw [isMultiplicative_sigma.multiplicative_factorization (σ 1) hn, Finsupp.prod,
      Nat.support_factorization]
    push_cast; rfl
  have hnat : (n : ℝ) = ∏ p ∈ n.primeFactors, ((p : ℝ) ^ n.factorization p) := by
    conv_lhs => rw [← Nat.prod_factorization_pow_eq_self hn]
    rw [Finsupp.prod, Nat.support_factorization]
    push_cast; rfl
  rw [hsig, hnat, ← Finset.prod_div_distrib]
  set A := n.primeFactors.filter (· ≤ x₃)
  set B := n.primeFactors.filter (fun p => x₃ < p ∧ p ≤ x₂)
  set C := n.primeFactors.filter (x₂ < ·)
  have hsplit1 : n.primeFactors = (A ∪ B) ∪ C := by
    ext p
    simp only [A, B, C, Finset.mem_union, Finset.mem_filter]
    constructor
    · intro hp
      by_cases hle3 : p ≤ x₃
      · exact Or.inl (Or.inl ⟨hp, hle3⟩)
      · by_cases hle2 : p ≤ x₂
        · exact Or.inl (Or.inr ⟨hp, Nat.lt_of_not_le hle3, hle2⟩)
        · exact Or.inr ⟨hp, Nat.lt_of_not_le hle2⟩
    · rintro ((⟨hp, _⟩ | ⟨hp, _⟩) | ⟨hp, _⟩) <;> exact hp
  have hdisjAB : Disjoint A B := by
    rw [Finset.disjoint_left]
    intro p hp1 hp2
    simp only [A, B, Finset.mem_filter] at hp1 hp2
    omega
  have hdisjABC : Disjoint (A ∪ B) C := by
    rw [Finset.disjoint_left]
    intro p hp1 hp2
    simp only [A, B, C, Finset.mem_union, Finset.mem_filter] at hp1 hp2
    rcases hp1 with ⟨_, _⟩ | ⟨_, _, _⟩ <;> omega
  conv_lhs => rw [hsplit1, Finset.prod_union hdisjABC, Finset.prod_union hdisjAB]
  have hterm_nonneg : ∀ S : Finset ℕ, S ⊆ n.primeFactors →
      0 ≤ ∏ p ∈ S, (σ 1 (p ^ n.factorization p) : ℝ) / (p : ℝ) ^ n.factorization p := by
    intro S hS
    apply Finset.prod_nonneg
    intro p hp
    have hpp := Nat.prime_of_mem_primeFactors (hS hp)
    have : (0 : ℝ) < (p : ℝ) ^ n.factorization p := by
      have : (0 : ℝ) < p := by exact_mod_cast hpp.pos
      positivity
    positivity
  apply mul_le_mul
  · apply mul_le_mul
    · apply Finset.prod_le_prod₀
      · intro p hp
        have hpp := Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1
        have : (0 : ℝ) < (p : ℝ) ^ n.factorization p := by
          have : (0 : ℝ) < p := by exact_mod_cast hpp.pos
          positivity
        positivity
      · intro p hp
        have hp' := (Finset.mem_filter.mp hp).1
        have hpp := Nat.prime_of_mem_primeFactors hp'
        rw [sigma_prime_pow_div hpp]
        apply sum_inv_pow_mono
        by_contra hlt; rw [not_le] at hlt
        exact ht p hpp ((hpp.pow_dvd_iff_le_factorization hn).mpr (by omega))
    · apply Finset.prod_le_prod₀
      · intro p hp
        have hpp := Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1
        have : (0 : ℝ) < (p : ℝ) ^ n.factorization p := by
          have : (0 : ℝ) < p := by exact_mod_cast hpp.pos
          positivity
        positivity
      · intro p hp
        have hp' := (Finset.mem_filter.mp hp).1
        have hgt : x₃ < p := (Finset.mem_filter.mp hp).2.1
        have hle : p ≤ x₂ := (Finset.mem_filter.mp hp).2.2
        have hpp := Nat.prime_of_mem_primeFactors hp'
        rw [sigma_prime_pow_div hpp]
        have hexp := h2 p hp' hgt hle
        have hsub := sum_inv_pow_mono (p := p) (show n.factorization p + 1 ≤ 3 by omega)
        have hthree : ∑ i ∈ range 3, ((p : ℝ)⁻¹) ^ i = 1 + (p : ℝ)⁻¹ + ((p : ℝ)⁻¹) ^ 2 := by
          simp [Finset.sum_range_succ, add_assoc]
        linarith
    · exact hterm_nonneg B (Finset.filter_subset _ _)
    · apply Finset.prod_nonneg
      intro p _
      positivity
  · apply Finset.prod_le_prod₀
    · intro p hp
      have hpp := Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1
      have : (0 : ℝ) < (p : ℝ) ^ n.factorization p := by
        have : (0 : ℝ) < p := by exact_mod_cast hpp.pos
        positivity
      positivity
    · intro p hp
      have hp' := (Finset.mem_filter.mp hp).1
      have hgt : x₂ < p := (Finset.mem_filter.mp hp).2
      have hpp := Nat.prime_of_mem_primeFactors hp'
      rw [sigma_prime_pow_div hpp]
      have hexp := h1 p hp' hgt
      have hsub := sum_inv_pow_mono (p := p) (show n.factorization p + 1 ≤ 2 by omega)
      have htwo : ∑ i ∈ range 2, ((p : ℝ)⁻¹) ^ i = 1 + (p : ℝ)⁻¹ := by
        simp [Finset.sum_range_succ]
      linarith
  · exact hterm_nonneg C (Finset.filter_subset _ _)
  · apply mul_nonneg <;> apply Finset.prod_nonneg <;> intro q _ <;> positivity

#print axioms sigma_prime_pow_div
#print axioms sigma_div_le_of_tfree
#print axioms robinHolds_of_tfree_bound
#print axioms robinHolds_of_chord_bound
#print axioms tca_layer_split
#print axioms tca_three_layer_split

end LeanVerifier.RobinKFree
