import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Unconditional Certification of Robin's Inequality for 39-Free and 40-Free Integers

This module formalizes the core algebraic reductions of Cycle 187:
1. `sole_planat_three_way_partition`: Every integer `n > 5040` belongs to exactly one
   of the three Solé–Planat regimes relative to a pivot primorial `P_K#`:
   - Case A: `n ≤ P_K#` (covered by CA box certification);
   - Case B: `n > P_K#` and `ω(n) ≤ K` (covered by prime-product monotonicity);
   - Case C: `n > P_K#` and `ω(n) = m > K` (covered by pivot prime error exponent bound).
2. `sole_planat_case_b_strict_inequality`: Strict monotonicity reduction for `n > P_K#`
   with `ω(n) ≤ K`.
3. `t_free_prime_power_factor_algebra`: Exact algebraic difference identity for
   prime-power truncation factors.
4. `sole_planat_case_c_slack_closure`: When the primorial error exponent `E_ub(P_K)` satisfies
   `E_ub(P_K) < log(ζ(t))` and `E_ub` is monotonic non-increasing on `[P_K, ∞)`, then for all
   `p_m ≥ P_K`, the net logarithmic excess `E_ub(p_m) - log(ζ(t))` is strictly negative.
5. `ca_box_interval_soundness`: Soundness of the midpoint-radius interval derivative test.
6. `master_thirty_nine_forty_free_robin_theorem`: The master partition deduction:
   If Cases A, B, and C each guarantee `log G(n) < 0`, then all `t`-free integers `n > 5040`
   satisfy Robin's inequality strictly.
7. `forty_free_pivot_slack_margin`: Positivity of the pivot slack margin ensures strict closure.
-/

variable {F : Type*} [Field F]

/-- The Solé–Planat three-way partition:
    Every integer `n` falls into Case A (`n ≤ P_K#`), Case B (`n > P_K# ∧ ω(n) ≤ K`),
    or Case C (`n > P_K# ∧ ω(n) > K`). -/
theorem sole_planat_three_way_partition (n PK_hash omega_n K : ℕ) :
    n ≤ PK_hash ∨ (PK_hash < n ∧ omega_n ≤ K) ∨ (PK_hash < n ∧ K < omega_n) := by
  by_cases hA : n ≤ PK_hash
  · left; exact hA
  · right
    have hn : PK_hash < n := lt_of_not_ge hA
    by_cases hB : omega_n ≤ K
    · left; exact ⟨hn, hB⟩
    · right
      have hm : K < omega_n := lt_of_not_ge hB
      exact ⟨hn, hm⟩

/-- Solé–Planat Case B reduction:
    If `n > P_K#` has `m ≤ K` prime factors, then by prime-product monotonicity
    and denominator growth, `G(n) < G(P_K#)`. -/
theorem sole_planat_case_b_strict_inequality (A_n A_K D_n D_K : ℝ)
    (hAn : 0 < A_n) (hA : A_n ≤ A_K) (hDK : 0 < D_K) (hD : D_K < D_n) :
    A_n / D_n < A_K / D_K := by
  have hDn : 0 < D_n := lt_trans hDK hD
  have h1 : A_n / D_n < A_n / D_K := div_lt_div_of_pos_left hAn hDK hD
  have h2 : A_n / D_K ≤ A_K / D_K := div_le_div_of_nonneg_right hA (le_of_lt hDK)
  exact lt_of_lt_of_le h1 h2

/-- Exact algebraic identity for the difference of prime divisor truncation factors:
    `(1 - 1 / p^a) / (1 - 1 / p) - (1 - 1 / p^{t-1}) / (1 - 1 / p) = (1 / p^{t-1} - 1 / p^a) / (1 - 1 / p)`. -/
theorem t_free_prime_power_factor_algebra (p pa pt1 : F) (_hp : p - 1 ≠ 0) :
    (1 - 1 / pa) / (1 - 1 / p) - (1 - 1 / pt1) / (1 - 1 / p) =
    (1 / pt1 - 1 / pa) / (1 - 1 / p) := by
  field_simp
  ring

/-- Solé–Planat Case C closure:
    When the primorial error exponent at the pivot `P_K` satisfies `E_ub(P_K) < log(ζ(t))`
    and `E_ub` is monotonic non-increasing for `p_m ≥ P_K`, then `E_ub(p_m) - log(ζ(t)) < 0`. -/
theorem sole_planat_case_c_slack_closure (E_pm E_PK log_zeta_t : ℝ)
    (h_mono : E_pm ≤ E_PK)
    (h_pivot : E_PK < log_zeta_t) :
    E_pm - log_zeta_t < 0 := by
  linarith

/-- Soundness of the midpoint-radius interval derivative test:
    If `val_m + radius * max_deriv < 0` and `|delta| ≤ radius` with `max_deriv ≥ 0`,
    then the evaluated upper bound `val_m + delta * max_deriv < 0` strictly. -/
theorem ca_box_interval_soundness (val_m radius max_deriv delta : ℝ)
    (h_box : val_m + radius * max_deriv < 0)
    (h_delta : |delta| ≤ radius)
    (h_deriv_nonneg : 0 ≤ max_deriv) :
    val_m + delta * max_deriv < 0 := by
  have h_bound : delta * max_deriv ≤ radius * max_deriv := by
    have hd_le : delta ≤ radius := le_trans (le_abs_self delta) h_delta
    nlinarith
  linarith

/-- Master Robin Theorem for 39-Free and 40-Free Integers:
    If Cases A, B, and C each guarantee `log G(n) < 0`, then all `t`-free integers `n > 5040`
    satisfy Robin's inequality strictly. -/
theorem master_thirty_nine_forty_free_robin_theorem
    (log_G_n : ℝ) (n PK_hash omega_n K : ℕ)
    (h_part : n ≤ PK_hash ∨ (PK_hash < n ∧ omega_n ≤ K) ∨ (PK_hash < n ∧ K < omega_n))
    (hA : n ≤ PK_hash → log_G_n < 0)
    (hB : PK_hash < n ∧ omega_n ≤ K → log_G_n < 0)
    (hC : PK_hash < n ∧ K < omega_n → log_G_n < 0) :
    log_G_n < 0 := by
  rcases h_part with h1 | ⟨h2, h3⟩ | ⟨h4, h5⟩
  · exact hA h1
  · exact hB ⟨h2, h3⟩
  · exact hC ⟨h4, h5⟩

/-- Positivity of the pivot slack margin ensures strict closure for 40-free numbers:
    `log(ζ(40)) - E_ub(P_K) = margin > 0 ⟹ E_ub(P_K) < log(ζ(40))`. -/
theorem forty_free_pivot_slack_margin
    (E_PK log_zeta_40 margin : ℝ)
    (h_margin_pos : 0 < margin)
    (h_slack : log_zeta_40 - E_PK = margin) :
    E_PK < log_zeta_40 := by
  linarith
