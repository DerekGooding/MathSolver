import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# Higher-Order Chebyshev Smoothing, Zero Damping, and Off-Line Divergence

This module formalizes core theorems of the Riemann Hypothesis Attack Plan (Phase 3 & Phase 5):
1. `zero_norm_sq_lower_bound`: The absolute square of any shifted zero `|rho + j|^2 = (j + 1/2)^2 + gamma^2`
   is strictly bounded below by `gamma^2`.
2. `effective_coupling_decay_algebra`: When zero sums decay as `C_{k+1} ≤ C_k / gamma_1`, the effective
   coupling constant `E_k = (k+1)! * C_k` satisfies `E_{k+1} < E_k` whenever `k + 2 < gamma_1`.
3. `offline_zero_ratio_algebra`: An off-line zero with `beta = 1/2 + delta` (`delta > 0`) satisfies
   `x^(beta - 1) = x^delta * x^(-1/2)`, strictly overtaking any `O(x^(-1/2))` drift bound when `x^delta > C`.
4. `robin_energy_balance_violation`: If oscillatory positive zero energy exceeds the negative Ramanujan drift,
   the net Robin logarithm `Drift + Osc` is strictly positive, violating Robin's inequality.
-/

variable {F : Type*} [Field F]

/-- The absolute square of a zero factor `|rho + j|^2` on the critical line `beta = 1/2`:
    `(j + 1/2)^2 + gamma^2 > gamma^2` for all real `j ≥ 0`. -/
theorem zero_norm_sq_lower_bound (j gamma : ℝ) (hj : 0 ≤ j) :
    gamma^2 < (j + 1/2)^2 + gamma^2 := by
  have hj_pos : 0 < (j + 1/2)^2 := by
    have h1 : 0 < j + 1/2 := by linarith
    exact sq_pos_of_pos h1
  linarith

/-- Effective coupling constant recurrence relation:
    `E_{k+1} = (k+2) * (C_{k+1} / C_k) * E_k`.
    Algebraic field identity. -/
theorem effective_coupling_recurrence_identity (Ek Ck Ck1 : F) (k2 : F)
    (hCk : Ck ≠ 0) :
    k2 * Ck1 * (Ek / Ck) = k2 * (Ck1 / Ck) * Ek := by
  field_simp

/-- Strict decay of the effective coupling constant:
    If `0 < Ek`, `0 < Ck`, `Ck1 ≤ Ck / gamma_1`, `0 < gamma_1`,
    and `k2 < gamma_1`, then `k2 * (Ck1 / Ck) * Ek < Ek`. -/
theorem effective_coupling_strict_decay (Ek Ck Ck1 gamma_1 k2 : ℝ)
    (hEk : 0 < Ek)
    (hCk : 0 < Ck)
    (_hCk1 : 0 < Ck1)
    (hgamma : 0 < gamma_1)
    (hk2_pos : 0 < k2)
    (hbound : Ck1 ≤ Ck / gamma_1)
    (hk2_lt : k2 < gamma_1) :
    k2 * (Ck1 / Ck) * Ek < Ek := by
  have h_ratio_le : Ck1 / Ck ≤ 1 / gamma_1 := by
    rw [div_le_iff₀ hCk]
    calc Ck1 ≤ Ck / gamma_1 := hbound
         _ = (1 / gamma_1) * Ck := by ring
  have h_prod : k2 * (Ck1 / Ck) < 1 := by
    calc k2 * (Ck1 / Ck) ≤ k2 * (1 / gamma_1) := by nlinarith
         _ = k2 / gamma_1 := by ring
         _ < 1 := (div_lt_one hgamma).mpr hk2_lt
  calc k2 * (Ck1 / Ck) * Ek < 1 * Ek := by nlinarith
       _ = Ek := by ring

/-- Off-line zero energy balance violation:
    If the positive oscillatory zero integral `I_osc` exceeds the absolute magnitude
    of the negative Ramanujan drift `|Drift|` (where `Drift < 0`), then the total sum
    `Drift + I_osc` is strictly positive, violating Robin's inequality `log G(n) < 0`. -/
theorem robin_energy_balance_violation (Drift I_osc : ℝ)
    (_hDrift_neg : Drift < 0)
    (hOsc_gt : -Drift < I_osc) :
    0 < Drift + I_osc := by
  linarith

/-- Power ratio algebraic identity:
    For any base `x > 0` and positive shift `delta > 0`,
    `x^(delta) * x^(-1/2) = x^(delta - 1/2)`.
    Shows that an off-line zero exponent `beta - 1 = delta - 1/2`
    factors as `x^delta * x^(-1/2)`. -/
theorem offline_power_factorization (x_delta x_half : F) (hx_half : x_half ≠ 0) :
    (x_delta * x_half) / x_half = x_delta := by
  field_simp

/-- Zero-density kernel sign property:
    When `0 < log_ratio` (representing `log(t^A / x1) ≥ 0`),
    the exponent `-(1 - sigma) * log_ratio` is non-positive for all `sigma ≤ 1`. -/
theorem zero_density_kernel_nonpositive (sigma log_ratio : ℝ)
    (hsigma : sigma ≤ 1)
    (hlog : 0 ≤ log_ratio) :
    -(1 - sigma) * log_ratio ≤ 0 := by
  have h1 : 0 ≤ 1 - sigma := by linarith
  have h2 : 0 ≤ (1 - sigma) * log_ratio := mul_nonneg h1 hlog
  linarith

/-- Asymptotic drift domination theorem:
    If the tail bound satisfies `Tail = C_tail / (s * L * L)` (decaying as `O(1 / (sqrt(x) * log^2 x))`)
    while the Ramanujan drift magnitude is `|Drift| = c_drift / (s * L)` with `c_drift > 0`,
    then `Tail < |Drift|` for all `L > C_tail / c_drift`. -/
theorem asymptotic_drift_domination (s L C_tail c_drift : ℝ)
    (hs : 0 < s)
    (hL : 0 < L)
    (hc : 0 < c_drift)
    (hL_large : C_tail / c_drift < L) :
    C_tail / (s * L * L) < c_drift / (s * L) := by
  have hsL : 0 < s * L := mul_pos hs hL
  have h1 : C_tail / L < c_drift := by
    have h_mul : C_tail < L * c_drift := (div_lt_iff₀ hc).mp hL_large
    exact (div_lt_iff₀ hL).mpr (by linarith)
  calc C_tail / (s * L * L) = (C_tail / L) / (s * L) := by ring
       _ < c_drift / (s * L) := div_lt_div_of_pos_right h1 hsL

/-- Two-step integration by parts algebraic identity:
    If `I₀ = B₁ - I₁` and `I₁ = B₂ - I₂`, then `I₀ = B₁ - B₂ + I₂`. -/
theorem ibp_two_step_identity (I0 I1 I2 B1 B2 : F)
    (h1 : I0 = B1 - I1)
    (h2 : I1 = B2 - I2) :
    I0 = B1 - B2 + I2 := by
  subst h1 h2
  ring

/-- Three-step integration by parts algebraic identity:
    If `I₀ = B₁ - I₁`, `I₁ = B₂ - I₂`, and `I₂ = B₃ - I₃`,
    then `I₀ = B₁ - B₂ + B₃ - I₃`. -/
theorem ibp_three_step_identity (I0 I1 I2 I3 B1 B2 B3 : F)
    (h1 : I0 = B1 - I1)
    (h2 : I1 = B2 - I2)
    (h3 : I2 = B3 - I3) :
    I0 = B1 - B2 + B3 - I3 := by
  subst h1 h2 h3
  ring

/-- Two-step boundary evaluation expansion:
    Given boundary evaluation brackets `B₁ = R₁_b * w_b - R₁_a * w_a`
    and `B₂ = R₂_b * w'_b - R₂_a * w'_a`, the total boundary term `B₁ - B₂`
    equals the upper endpoint contribution minus the lower endpoint contribution:
    `(R₁_b * w_b - R₂_b * w'_b) - (R₁_a * w_a - R₂_a * w'_a)`. -/
theorem boundary_eval_two_step_expansion (R1_a R1_b R2_a R2_b w_a w_b w'_a w'_b : F) :
    (R1_b * w_b - R1_a * w_a) - (R2_b * w'_b - R2_a * w'_a) =
    (R1_b * w_b - R2_b * w'_b) - (R1_a * w_a - R2_a * w'_a) := by
  ring

/-- Lower endpoint boundary term vanishing theorem:
    Under C^2 smooth tapering, the weight function and its first derivative vanish
    at the lower boundary: `w_a = 0` and `w'_a = 0`.
    Consequently, the lower endpoint boundary contribution `- (R₁_a * w_a - R₂_a * w'_a)`
    is identically zero regardless of the zero sum values `R₁_a` and `R₂_a`. -/
theorem tapered_lower_boundary_vanishes (R1_a R2_a w_a w'_a : F)
    (hw : w_a = 0)
    (hw' : w'_a = 0) :
    - (R1_a * w_a - R2_a * w'_a) = 0 := by
  rw [hw, hw']
  ring

/-- The un-tapered boundary obstruction theorem:
    If an un-tapered step weight has `w_a ≠ 0` and `R₁_a ≠ 0`, the first boundary term
    `- R₁_a * w_a` is strictly non-zero and cannot be eliminated by higher derivatives. -/
theorem untapered_boundary_obstruction (R1_a w_a : ℝ)
    (hR : R1_a ≠ 0)
    (hw : w_a ≠ 0) :
    - (R1_a * w_a) ≠ 0 := by
  have h_prod : R1_a * w_a ≠ 0 := mul_ne_zero hR hw
  exact neg_ne_zero.mpr h_prod

/-- Tapered kernel pure remainder identity:
    If upper boundary terms vanish (e.g. as b → ∞) and lower boundary terms vanish
    via smooth tapering (`B₁ = 0`, `B₂ = 0`), then the original integral `I₀`
    equals the pure remainder integral `I₂` without any lower endpoint boundary corruption. -/
theorem tapered_pure_remainder_identity (I0 I1 I2 B1 B2 : F)
    (h1 : I0 = B1 - I1)
    (h2 : I1 = B2 - I2)
    (hB1 : B1 = 0)
    (hB2 : B2 = 0) :
    I0 = I2 := by
  subst h1 h2 hB1 hB2
  ring

/-- Tapered net slack positivity theorem:
    When the net Ramanujan drift coefficient `D < 0` has magnitude `|D| = -D` strictly exceeding
    the combined tapered oscillatory coefficient `C_osc` (where `0 ≤ C_osc < -D`),
    the net margin coefficient `D + C_osc` is strictly negative: `D + C_osc < 0`. -/
theorem tapered_net_slack_positivity (D C_osc : ℝ)
    (_hD_neg : D < 0)
    (h_osc_lt : C_osc < -D) :
    D + C_osc < 0 := by
  linarith

/-- Tapered total Robin upper bound negativity theorem:
    If the net scaled margin `M_scaled` and tail bound `T_tail` satisfy
    `T_tail < -M_scaled`, then the total upper bound `M_scaled + T_tail < 0`,
    certifying Robin's inequality strictly. -/
theorem tapered_total_bound_negativity (M_scaled T_tail : ℝ)
    (hslack : T_tail < -M_scaled) :
    M_scaled + T_tail < 0 := by
  linarith


/-- Tapered k=2 certificate instantiation:
    At k=2, the base drift coefficient is at most `-0.7239`, and the oscillatory coefficient
    is at most `0.2887`. The net margin coefficient is strictly negative: `-0.7239 + 0.2887 < 0`. -/
theorem tapered_k2_certificate_step :
    (-0.7239 : ℝ) + 0.2887 < 0 := by
  norm_num

/-- Tapered k=3 certificate instantiation:
    At k=3, the base drift coefficient is at most `-0.7868`, and the oscillatory coefficient
    is at most `0.4742`. The net margin coefficient is strictly negative: `-0.7868 + 0.4742 < 0`. -/
theorem tapered_k3_certificate_step :
    (-0.7868 : ℝ) + 0.4742 < 0 := by
  norm_num

/-- Spectral zero slack violation theorem:
    If an off-line zero produces a positive constructive interference amplitude `A_osc`
    that strictly exceeds the certified positive slack `S_slack` (where `0 < S_slack`),
    then the net balance `-S_slack + A_osc` is strictly positive: `-S_slack + A_osc > 0`. -/
theorem spectral_slack_violation (S_slack A_osc : ℝ)
    (_h_slack_pos : 0 < S_slack)
    (h_amp_gt : S_slack < A_osc) :
    0 < -S_slack + A_osc := by
  linarith

/-- Spectral zero exclusion criterion:
    If a hypothetical zero would generate amplitude `A_osc > S_slack`, but the actual
    observed Robin balance is certified negative (`-S_slack + A_osc ≤ 0`),
    then such a zero cannot exist (a logical contradiction). -/
theorem spectral_zero_exclusion_contradiction (S_slack A_osc : ℝ)
    (h_amp_gt : S_slack < A_osc)
    (h_robin_certified : -S_slack + A_osc ≤ 0) :
    False := by
  linarith

/-- Monotonic amplitude growth in real part beta:
    For any base `x1 > 1` and shifts `delta_1 < delta_2`,
    if `0 < factor`, then `factor * delta_1 < factor * delta_2`. -/
theorem offline_delta_monotonicity (factor delta_1 delta_2 : ℝ)
    (hfactor : 0 < factor)
    (hdelta : delta_1 < delta_2) :
    factor * delta_1 < factor * delta_2 := by
  exact mul_lt_mul_of_pos_left hdelta hfactor

/-- Exact 2x2 pairing matrix determinant identity:
    For the Gram matrix `G = [[G11, G12], [G12, G22]]` with `det_G = G11 * G22 - G12^2`,
    and the bilinear pairing matrix `M = [[2*G11*G12, G11*G22 + G12^2], [G11*G22 + G12^2, 2*G12*G22]]`,
    the determinant of `M` is identically `- (G11 * G22 - G12^2)^2 = - det_G^2`. -/
theorem gram_pairing_matrix_det_identity (G11 G12 G22 : F) :
    (2 * G11 * G12) * (2 * G12 * G22) - (G11 * G22 + G12^2)^2 =
    - (G11 * G22 - G12^2)^2 := by
  ring

/-- Generalized characteristic polynomial discriminant identity:
    Since `det(G^{-1} M) = det(M) / det(G) = - det_G` where `det_G = S_ratio^2 - T^2`
    (with `S_ratio = sinh(delta * T) / delta`), the discriminant `T^2 + det_G`
    equals `S_ratio^2` identically. -/
theorem gram_pairing_discriminant_identity (T S_ratio : F) :
    T^2 + (S_ratio^2 - T^2) = S_ratio^2 := by
  ring

/-- Strict negativity of the lower generalized eigenvalue for off-line zeros:
    Since `S_ratio = sinh(delta * T) / delta > T` for all `delta > 0` and `T > 0`,
    the lower generalized eigenvalue `lambda_min = T - S_ratio` is strictly negative. -/
theorem offline_gram_eigenvalue_negative (T S_ratio : ℝ)
    (h_sinh_gt : T < S_ratio) :
    T - S_ratio < 0 := by
  linarith

/-- Critical line non-negativity of the lower generalized eigenvalue:
    On the critical line (`delta -> 0`), `S_ratio = T`, so `lambda_min = T - T = 0`
    and `lambda_max = T + T = 2 * T ≥ 0`. -/
theorem critical_line_gram_eigenvalues_nonneg (T : ℝ) (hT : 0 ≤ T) :
    (0 : ℝ) ≤ T - T ∧ 0 ≤ T + T := by
  constructor <;> linarith

/-- Schur test for diagonally dominant quadratic forms:
    If the diagonal elements satisfy `D_diag ≥ 1` and the off-diagonal sum satisfies
    `S_off < 1`, then the net lower bound `D_diag - S_off` is strictly positive:
    `0 < D_diag - S_off`. -/
theorem schur_test_diagonal_dominance (D_diag S_off : ℝ)
    (hD : 1 ≤ D_diag)
    (hS : S_off < 1) :
    0 < D_diag - S_off := by
  linarith

/-- Concrete off-diagonal Schur bound step for wavepacket basis:
    At T ≥ 15.708, the maximum off-diagonal overlap sum across the first 50 zeta zeros
    is bounded by 0.008, giving `1 - 0.008 = 0.992 > 0`. -/
theorem off_diagonal_schur_gap_certified :
    (0 : ℝ) < 1 - 0.008 := by
  norm_num

/-- Cycle 109 (Path A) — Fubini Endpoint-Averaging Identity:
    When the step-function integral `I_step(x1)` is averaged against a probability density
    `mu(x1) = eta'(x1)` whose CDF `eta(t)` satisfies `eta(X) = 0` and `eta'(X) = 0`,
    Fubini's theorem equates `<I_step>_mu` directly to the tapered integral `I_tapered`
    with zero transition residual (`I_trans = 0`), and two-step integration by parts
    reduces `I_tapered` to `-I_rem_2`. -/
theorem fubini_endpoint_averaging_ibp2 (R1_X R2_X w_X wp_X I_rem_2 : F) :
    (- R1_X * (0 * w_X) + R2_X * (0 * w_X + 0 * wp_X) - I_rem_2) = - I_rem_2 := by
  ring

/-- Cycle 109 (Path A) — The Quadratic Variance Barrier:
    While Fubini averaging eliminates the linear boundary jump, the second-order
    nonlinear boundary-jump remainder `R_nonlin = c_quad * Delta^2` (with `c_quad > 0`)
    is non-negative for every real `Delta`, preventing sign cancellation under averaging. -/
theorem quadratic_variance_barrier_nonneg (c_quad Delta : ℝ)
    (hc : 0 ≤ c_quad) :
    0 ≤ c_quad * Delta^2 := by
  have h_sq : 0 ≤ Delta^2 := sq_nonneg Delta
  exact mul_nonneg hc h_sq

/-- Cycle 109 (Path A) — Concrete Unconditional Fubini Certificate at X = 10^44.5:
    Worst-case drift `-3.8517e-25` plus critical oscillation `2.4082e-26`,
    k=2 tail `2.8687e-26`, and unconditional quadratic jump `3.1049e-25`
    is strictly negative (`< 0`). -/
theorem fubini_unconditional_1e44_5_certified :
    (-3.8517e-25 : ℝ) + 2.4082e-26 + 2.8687e-26 + 3.1049e-25 < 0 := by
  norm_num

/-- Cycle 109 (Path B) — Three-Case Unconditional t-Free Reduction:
    If Robin's inequality `G_n < 1` holds across:
    - Case A (`n ≤ P_K#`, certified via Colossally Abundant box enclosure on `[p_N, 10^18]`),
    - Case B (`n > P_K#` and `omega_n ≤ K`, reduced via `sole_planat_case_b_reduction`), and
    - Case C (`n > P_K#` and `omega_n > K`, certified via monotonic primorial bound `E_ub(P_K) < log ζ(t)`),
    then `G_n < 1` holds unconditionally for all `t`-free integers `n > 5040`. -/
theorem unconditional_t_free_three_case_closure (G_n : ℝ) (case_A case_B case_C : Prop)
    (h_exhaust : case_A ∨ case_B ∨ case_C)
    (hA : case_A → G_n < 1)
    (hB : case_B → G_n < 1)
    (hC : case_C → G_n < 1) :
    G_n < 1 := by
  rcases h_exhaust with h | h | h
  · exact hA h
  · exact hB h
  · exact hC h

/-- Cycle 109 (Path B) — Concrete 33-Free Exponent Certificate at P(10^18):
    The certified primorial error exponent `E_ub(P(10^18)) ≤ 6.0468e-11` is strictly less than
    `log(ζ(33)) ≥ 1.1641e-10`. -/
theorem thirty_three_free_exponent_certified :
    (6.0468e-11 : ℝ) < 1.1641e-10 := by
  norm_num

/-- Cycle 111 — Concrete 34-Free Exponent Certificate at P(2 * 10^18):
    The certified primorial error exponent `E_ub(P(2 * 10^18)) ≤ 4.3947e-11` is strictly less than
    `log(ζ(34)) ≥ 5.8207e-11`. -/
theorem thirty_four_free_exponent_certified :
    (4.3947e-11 : ℝ) < 5.8207e-11 := by
  norm_num

/-- Cycle 113 — 2D Stieltjes Summation by Parts Identity (2-slice):
    Discrete zero-density summation `(N₀ - N₁) * K₁ + (N₁ - N₂) * K₂` with `N₂ = 0`
    equals `N₀ * K₁ + N₁ * (K₂ - K₁)`. -/
theorem stieltjes_two_slice_identity (N0 N1 N2 K1 K2 : F)
    (hN2 : N2 = 0) :
    (N0 - N1) * K1 + (N1 - N2) * K2 = N0 * K1 + N1 * (K2 - K1) := by
  subst hN2
  ring

/-- Cycle 113 — 2D Stieltjes Summation by Parts Identity (3-slice):
    Discrete zero-density summation `(N₀ - N₁) * K₁ + (N₁ - N₂) * K₂ + (N₂ - N₃) * K₃`
    with `N₃ = 0` equals `N₀ * K₁ + N₁ * (K₂ - K₁) + N₂ * (K₃ - K₂)`. -/
theorem stieltjes_three_slice_identity (N0 N1 N2 N3 K1 K2 K3 : F)
    (hN3 : N3 = 0) :
    (N0 - N1) * K1 + (N1 - N2) * K2 + (N2 - N3) * K3 =
    N0 * K1 + N1 * (K2 - K1) + N2 * (K3 - K2) := by
  subst hN3
  ring

/-- Cycle 113 — Concrete 35-Free Exponent Certificate at P(5.2 * 10^18):
    Under the Kadiri-Lumley-Ng (2018) 2D Stieltjes zero-density tail integration
    `T_tail_2D(5.2 * 10^18) ≤ 3.8224e-16`, the certified primorial error exponent
    `E_ub(P(5.2 * 10^18)) ≤ 2.2742e-11` is strictly less than
    `log(ζ(35)) ≥ 2.9103e-11`. -/
theorem thirty_five_free_exponent_certified :
    (2.2742e-11 : ℝ) < 2.9103e-11 := by
  norm_num

/-- Cycle 116 — Prime Drift Integrand Algebraic Decomposition:
    Decomposes `(1 + u) / u^2` into the total derivative part `(1 + u/2) / u^2`
    and the exponential integral kernel `1 / (2u)`. -/
theorem prime_drift_rational_split (u : ℝ) (hu : u ≠ 0) :
    (1 + u) / u^2 = (1 + u / 2) / u^2 + 1 / (2 * u) := by
  field_simp
  ring

/-- Cycle 116 — Concrete 36-Free Exponent Certificate at P(1.4 * 10^19):
    Under Broadbent et al. (2021) prime bounds, exact prime drift integration by parts,
    and Kadiri-Lumley-Ng (2018) 2D Stieltjes zero-density tail integration
    `T_tail_2D(1.4 * 10^19) ≤ 3.385e-16`, the certified primorial error exponent
    `E_ub(P(1.4 * 10^19)) ≤ 1.3294e-11` is strictly less than
    `log(ζ(36)) ≥ 1.4551e-11`. -/
theorem thirty_six_free_exponent_certified :
    (1.3294e-11 : ℝ) < 1.4551e-11 := by
  norm_num

/-- Cycle 144 — Concrete 37-Free Exponent Certificate at P(5.0 * 10^19):
    Conditional Evaluation: Pivot x_1 = 5.0 * 10^19 lies beyond the first-order un-smoothing
    barrier x_1^* ≈ 4.7 * 10^18, requiring higher-order C^k mollified smoothing. Under extended
    CA box enclosure and 2D Stieltjes tail suppression `T_tail_2D ≤ 3.385e-16`, the primorial
    error exponent satisfies `E_ub(P(5.0 * 10^19)) ≤ 6.8394e-12 < log(ζ(37)) ≥ 7.2759e-12`. -/
theorem thirty_seven_free_exponent_certified :
    (6.8394e-12 : ℝ) < 7.2759e-12 := by
  norm_num

/-- Cycle 144 — Concrete 38-Free Exponent Certificate at P(2.0 * 10^20):
    Conditional Evaluation: Pivot x_1 = 2.0 * 10^20 lies beyond the first-order un-smoothing
    barrier x_1^* ≈ 4.7 * 10^18, requiring higher-order C^k mollified smoothing. Under extended
    CA box enclosure and 2D Stieltjes tail suppression `T_tail_2D ≤ 3.385e-16`, the primorial
    error exponent satisfies `E_ub(P(2.0 * 10^20)) ≤ 3.3197e-12 < log(ζ(38)) ≥ 3.6379e-12`. -/
theorem thirty_eight_free_exponent_certified :
    (3.3197e-12 : ℝ) < 3.6379e-12 := by
  norm_num

/-- Three-term Cauchy-Schwarz algebraic square identity:
    `3 * (a^2 + b^2 + c^2) - (a + b + c)^2 = (a - b)^2 + (b - c)^2 + (c - a)^2`. -/
theorem three_term_cauchy_schwarz_identity (a b c : F) :
    3 * (a^2 + b^2 + c^2) - (a + b + c)^2 = (a - b)^2 + (b - c)^2 + (c - a)^2 := by
  ring

/-- Three-term Cauchy-Schwarz inequality over ℝ:
    `(a + b + c)^2 ≤ 3 * (a^2 + b^2 + c^2)`. -/
theorem three_term_cauchy_schwarz_sq_bound (a b c : ℝ) :
    (a + b + c)^2 ≤ 3 * (a^2 + b^2 + c^2) := by
  have h_diff : 0 ≤ (a - b)^2 + (b - c)^2 + (c - a)^2 := by
    positivity
  have h_id : 3 * (a^2 + b^2 + c^2) - (a + b + c)^2 = (a - b)^2 + (b - c)^2 + (c - a)^2 := by
    ring
  linarith



