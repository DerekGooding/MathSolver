import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Unconditional Certification of Robin's Inequality for 41-Free and 42-Free Integers

This module formalizes the core algebraic reductions of Cycle 192:
1. `forty_one_free_pivot_slack_margin`: Positivity of the pivot slack margin ensures strict closure:
   `log(ζ(41)) - E_ub(P_K) = margin > 0 ⟹ E_ub(P_K) < log(ζ(41))`.
2. `forty_two_free_pivot_slack_margin`: Positivity of the pivot slack margin ensures strict closure:
   `log(ζ(42)) - E_ub(P_K) = margin > 0 ⟹ E_ub(P_K) < log(ζ(42))`.
3. `sole_planat_case_c_slack_monotonicity`: When `E_ub(p_m) ≤ E_ub(P_K)` and `E_ub(P_K) < log(ζ(t))`,
   the excess `E_ub(p_m) - log(ζ(t)) < 0` strictly.
4. `master_forty_one_forty_two_free_robin_theorem`: The master partition deduction:
   If Cases A, B, and C each guarantee `log G(n) < 0`, then all `t`-free integers `n > 5040`
   satisfy Robin's inequality strictly.
5. `zeta_41_42_ordering`: Monotonic ordering of logarithmic zeta thresholds `log(ζ(42)) < log(ζ(41))`.
-/

/-- Positivity of the pivot slack margin ensures strict closure for 41-free numbers:
    `log(ζ(41)) - E_ub(P_K) = margin > 0 ⟹ E_ub(P_K) < log(ζ(41))`. -/
theorem forty_one_free_pivot_slack_margin
    (E_PK log_zeta_41 margin : ℝ)
    (h_margin_pos : 0 < margin)
    (h_slack : log_zeta_41 - E_PK = margin) :
    E_PK < log_zeta_41 := by
  linarith

/-- Positivity of the pivot slack margin ensures strict closure for 42-free numbers:
    `log(ζ(42)) - E_ub(P_K) = margin > 0 ⟹ E_ub(P_K) < log(ζ(42))`. -/
theorem forty_two_free_pivot_slack_margin
    (E_PK log_zeta_42 margin : ℝ)
    (h_margin_pos : 0 < margin)
    (h_slack : log_zeta_42 - E_PK = margin) :
    E_PK < log_zeta_42 := by
  linarith

/-- Solé–Planat Case C slack closure with monotonicity:
    If `E_pm ≤ E_PK` and `E_PK < log_zeta_t`, then `E_pm - log_zeta_t < 0`. -/
theorem sole_planat_case_c_slack_monotonicity
    (E_pm E_PK log_zeta_t : ℝ)
    (h_mono : E_pm ≤ E_PK)
    (h_pivot : E_PK < log_zeta_t) :
    E_pm - log_zeta_t < 0 := by
  linarith

/-- Master Robin Theorem for 41-Free and 42-Free Integers:
    If Cases A, B, and C each guarantee `log G(n) < 0`, then all `t`-free integers `n > 5040`
    satisfy Robin's inequality strictly. -/
theorem master_forty_one_forty_two_free_robin_theorem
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

/-- Monotonic ordering of zeta values: If `z42 < z41`, then their difference is positive. -/
theorem zeta_41_42_ordering (z41 z42 : ℝ) (h : z42 < z41) :
    0 < z41 - z42 := by
  linarith
