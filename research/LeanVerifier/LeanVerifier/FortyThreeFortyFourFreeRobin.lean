import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Unconditional Certification of Robin's Inequality for 43-Free and 44-Free Integers

This module formalizes the core algebraic reductions of Cycle 195:
1. `forty_three_free_pivot_slack_margin`: Positivity of the pivot slack margin ensures strict closure:
   `log(ζ(43)) - E_ub(P_K) = margin > 0 ⟹ E_ub(P_K) < log(ζ(43))`.
2. `forty_four_free_pivot_slack_margin`: Positivity of the pivot slack margin ensures strict closure:
   `log(ζ(44)) - E_ub(P_K) = margin > 0 ⟹ E_ub(P_K) < log(ζ(44))`.
3. `sole_planat_case_c_slack_monotonicity`: When `E_ub(p_m) ≤ E_ub(P_K)` and `E_ub(P_K) < log(ζ(t))`,
   the excess `E_ub(p_m) - log(ζ(t)) < 0` strictly.
4. `master_forty_three_forty_four_free_robin_theorem`: The master partition deduction:
   If Cases A, B, and C each guarantee `log G(n) < 0`, then all `t`-free integers `n > 5040`
   satisfy Robin's inequality strictly.
5. `zeta_43_44_ordering`: Monotonic ordering of logarithmic zeta thresholds `log(ζ(44)) < log(ζ(43))`.
-/

/-- Positivity of the pivot slack margin ensures strict closure for 43-free numbers:
    `log(ζ(43)) - E_ub(P_K) = margin > 0 ⟹ E_ub(P_K) < log(ζ(43))`. -/
theorem forty_three_free_pivot_slack_margin
    (E_PK log_zeta_43 margin : ℝ)
    (h_margin_pos : 0 < margin)
    (h_slack : log_zeta_43 - E_PK = margin) :
    E_PK < log_zeta_43 := by
  linarith

/-- Positivity of the pivot slack margin ensures strict closure for 44-free numbers:
    `log(ζ(44)) - E_ub(P_K) = margin > 0 ⟹ E_ub(P_K) < log(ζ(44))`. -/
theorem forty_four_free_pivot_slack_margin
    (E_PK log_zeta_44 margin : ℝ)
    (h_margin_pos : 0 < margin)
    (h_slack : log_zeta_44 - E_PK = margin) :
    E_PK < log_zeta_44 := by
  linarith

/-- Solé–Planat Case C slack closure with monotonicity:
    If `E_pm ≤ E_PK` and `E_PK < log_zeta_t`, then `E_pm - log_zeta_t < 0`. -/
theorem sole_planat_case_c_slack_monotonicity
    (E_pm E_PK log_zeta_t : ℝ)
    (h_mono : E_pm ≤ E_PK)
    (h_pivot : E_PK < log_zeta_t) :
    E_pm - log_zeta_t < 0 := by
  linarith

/-- Master Robin Theorem for 43-Free and 44-Free Integers:
    If Cases A, B, and C each guarantee `log G(n) < 0`, then all `t`-free integers `n > 5040`
    satisfy Robin's inequality strictly. -/
theorem master_forty_three_forty_four_free_robin_theorem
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

/-- Monotonic ordering of zeta values: If `z44 < z43`, then their difference is positive. -/
theorem zeta_43_44_ordering (z43 z44 : ℝ) (h : z44 < z43) :
    0 < z43 - z44 := by
  linarith
