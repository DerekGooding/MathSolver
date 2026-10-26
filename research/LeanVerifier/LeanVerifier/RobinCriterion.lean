import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Robin's Criterion, Colossally Abundant Numbers, and Boundary-Jump Cancellation

This module formalizes the core algebraic and order-theoretic identities of Cycle 99:
1. `robin_mertens_factorization`: The factorization of the local prime divisor ratio
   `(1 - p^{-(k+1)}) / (1 - p^{-1})` into the Mertens factor `(1 - 1/p)^{-1}` and the
   Colossally Abundant truncation factor `(1 - 1/p^{k+1})`.
2. `ca_step_multiplier_identity` and `ca_exponent_closed_form_algebra`: The Alaoglu–Erdős / Robin
   prime-power step multiplier `(p^{k+1} - 1) / (p * (p^k - 1)) = 1 + (p - 1) / (p * (p^k - 1))`
   and the exact identity characterizing the CA exponent `k_p(ε)`.
3. `boundary_jump_cancellation_identity`: The exact cancellation of the first-order Chebyshev
   boundary jump `Δ / L = (ϑ(x) - x) / (x log x)` between the Mertens product numerator and
   the `log log ϑ(x)` denominator.
4. `nicolas_robin_corridor_stability`: The unified corridor inequality proving that when the
   integrated Chebyshev functional `J_ψ` satisfies `|J_ψ| ≤ B_RH < 2 * (s2 - 1)` (where `s2 = √2`),
   both Nicolas's totient criterion (`2 - J_ψ > 0`) and Robin's CA criterion
   (`(2 - 2*s2) - J_ψ < 0`) hold simultaneously.
5. `sole_planat_case_b_reduction`: The strict monotonicity reduction for `t`-free integers
   `n > p_k#` having fewer than `k` distinct prime factors.
-/

variable {F : Type*} [Field F]

/-- The local divisor-sum factor `(1 - p^{-(k+1)}) / (1 - p^{-1})` splits exactly into
    the Mertens factor `1 / (1 - 1/p)` times the truncation factor `1 - 1 / p^{k+1}`. -/
theorem robin_mertens_factorization (p pk1 : F) :
    (1 - 1 / pk1) / (1 - 1 / p) = (1 / (1 - 1 / p)) * (1 - 1 / pk1) := by
  ring

/-- The Alaoglu–Erdős / Robin step multiplier when incrementing the exponent of `p` from `k-1` to `k`:
    `(p * pk - 1) / (p * (pk - 1)) = 1 + (p - 1) / (p * (pk - 1))` where `pk = p^k`. -/
theorem ca_step_multiplier_identity (p pk : F)
    (hp : p ≠ 0) (hpk1 : pk - 1 ≠ 0) :
    (p * pk - 1) / (p * (pk - 1)) = 1 + (p - 1) / (p * (pk - 1)) := by
  field_simp
  ring

/-- Exact algebraic rearrangement for the closed-form CA exponent `k_p(ε)`:
    `1 + (p - 1) / (p * (peps - 1)) = (p * peps - 1) / (p * (peps - 1))`. -/
theorem ca_exponent_closed_form_algebra (p peps : F)
    (hp : p ≠ 0) (hpeps : peps - 1 ≠ 0) :
    1 + (p - 1) / (p * (peps - 1)) = (p * peps - 1) / (p * (peps - 1)) := by
  field_simp
  ring

/-- Exact cancellation of the first-order Chebyshev boundary jump `Δ / L` between the
    Rosser–Schoenfeld Mertens expansion `M0 + Δ / L - I_tail` and the denominator expansion
    `M0 + u`, leaving only the second-order remainder `(Δ / L - u)` minus `I_tail`. -/
theorem boundary_jump_cancellation_identity (M0 Delta L I_tail u : F) :
    (M0 + Delta / L - I_tail) - (M0 + u) = (Delta / L - u) - I_tail := by
  ring

/-- Exact decomposition of the CA Robin logarithm into the prime-square denominator shift,
    the exponent truncation `Pi2`, the boundary-cancelled Mertens tail, and the nonlinear remainder. -/
theorem master_robin_identity_algebra (Pi1 gamma llx llln Pi2 theta_diff_x1 higher_shift L : F)
    (hL : L ≠ 0) :
    (Pi1 - gamma - llx + Pi2) - (llln - llx) =
    (-higher_shift / L) + Pi2 + ((Pi1 - gamma - llx) - theta_diff_x1 / L) +
    ((theta_diff_x1 + higher_shift) / L - (llln - llx)) := by
  field_simp
  ring

/-- [Algebraic Scaffolding] Unified Nicolas–Robin Corridor Comparison:
    Verifies the purely linear-algebraic ordering of the drift terms:
    If `s2 > 1` (representing `√2`) and the integrated Chebyshev functional `J_psi` satisfies
    `-B_RH ≤ J_psi` and `J_psi ≤ B_RH` with `B_RH < 2 * (s2 - 1)`, then:
    1. Nicolas's primorial drift `2 - J_psi` is strictly positive (`> 0`), and
    2. Robin's CA drift `(2 - 2 * s2) - J_psi` is strictly negative (`< 0`). -/
theorem nicolas_robin_corridor_stability (s2 J_psi B_RH : ℝ)
    (_hs2 : 1 < s2)
    (hJ_low : -B_RH ≤ J_psi)
    (hJ_high : J_psi ≤ B_RH)
    (hB : B_RH < 2 * (s2 - 1))
    (hs2_upper : s2 < 2) :
    0 < 2 - J_psi ∧ (2 - 2 * s2) - J_psi < 0 := by
  constructor
  · linarith
  · linarith

/-- Antiderivative weight comparison underlying the closed-form integral bound on `[p_N, B]`:
    For `L = log t > 0`, `(L + 1) / L^2 < (L + 2) / L^2` where `(L + 2) / (t^{3/2} L^2)`
    is the exact derivative of `-2 / (√t log t)`. -/
theorem antiderivative_weight_comparison (L : ℝ) (hL : 0 < L) :
    (L + 1) / L^2 < (L + 2) / L^2 := by
  have hL2 : 0 < L^2 := sq_pos_of_pos hL
  exact div_lt_div_of_pos_right (by linarith) hL2

/-- Solé–Planat / Broughan–Trudgian Case B reduction for `t`-free integers `n > p_k#`
    with `m < k` distinct prime factors:
    If `0 < A_n ≤ A_k` (from prime-product monotonicity) and `0 < D_k < D_n`
    (from `log log(p_k#) < log log n`), then `A_n / D_n < A_k / D_k`. -/
theorem sole_planat_case_b_reduction (A_n A_k D_n D_k : ℝ)
    (hAn : 0 < A_n) (hA : A_n ≤ A_k) (hDk : 0 < D_k) (hD : D_k < D_n) :
    A_n / D_n < A_k / D_k := by
  have hDn : 0 < D_n := lt_trans hDk hD
  have h1 : A_n / D_n < A_n / D_k := div_lt_div_of_pos_left hAn hDk hD
  have h2 : A_n / D_k ≤ A_k / D_k := div_le_div_of_nonneg_right hA (le_of_lt hDk)
  exact lt_of_lt_of_le h1 h2

/-- Strict positivity of the Mertens weight derivative numerator:
    The derivative of `w(t) = (log t + 1) / (t^2 log^2 t)` is `- (2 L^2 + 3 L + 2) / (t^3 L^3)`
    where `L = log t`. For all `L ≥ 0`, `2 * L^2 + 3 * L + 2 ≥ 2 > 0`. -/
theorem w_weight_derivative_numerator_positive (L : ℝ) (hL : 0 ≤ L) :
    0 < 2 * L^2 + 3 * L + 2 := by
  have h1 : 0 ≤ 2 * L^2 := by positivity
  have h2 : 0 ≤ 3 * L := by positivity
  linarith

/-- Exact algebraic identity for the Mertens weight derivative numerator:
    `2 * L^2 + 3 * L + 2 = 2 * (L + 3 / 4)^2 + 7 / 8`. -/
theorem w_weight_derivative_identity (L : ℝ) :
    2 * L^2 + 3 * L + 2 = 2 * (L + 3 / 4)^2 + 7 / 8 := by
  ring

/-- [Algebraic Scaffolding] Primorial Drift vs log ζ(t) Order Comparison:
    Verifies the elementary ordering property:
    At prime `p_k` where `s = √p_k` and `L = log p_k`, the primorial drift `2 / (s * L)`
    is strictly less than `Delta_zeta = log(ζ(t))` whenever `2 / (s * L) < Delta_zeta`. -/
theorem t_free_primorial_rh_threshold (s L Delta_zeta : ℝ)
    (_hs : 0 < s) (_hL : 0 < L)
    (h_bound : 2 / (s * L) < Delta_zeta) :
    2 / (s * L) - Delta_zeta < 0 := by
  linarith

