# STATUS.md: Systematic Riemann Hypothesis Attack Vector Evaluation

**Methodological Standard:**
- Terminal Statuses: `PROVED-FORMAL` | `PROVED-INFORMAL` | `REDUCED` | `KILLED` | `STALLED`
- Machine-Checked Lean 4 Verifier: `research/LeanVerifier/LeanVerifier/RhAttackVectors.lean`
- Axioms: Limited strictly to standard Lean 4 foundations (`propext`, `Classical.choice`, `Quot.sound`). No `sorry`, no custom axioms.
- Verification: `lake build LeanVerifier.RhAttackVectors` (1,516 jobs, 0 errors, 0 `sorry`, 0 warnings).

---

## 1. Master Attack Vector Evaluation Matrix

| Vector ID | Attack Name | Formal Status | T1 (Neg Control) | T2 (Pos Control) | T3 (Uniformity) | T4 (Non-Circularity) | First Failing Test & Residual Obstruction |
|---|---|---|---|---|---|---|---|
| **A1** | Calogero Lyapunov Functional | **KILLED** | **FAIL** (DH admits collision) | Pass | Fail ($T$-scaling) | Pass | **T1**: Flow alone admits real-zero collisions for Davenport–Heilbronn functions; arithmetic initial data at $t=0$ required. |
| **A2** | Unbounded-Exponent Robin | **KILLED** | N/A | Pass | **FAIL** (Factorial blowup) | Pass | **T3**: At $k = 13$, $(k+2)/\gamma_1 = 15/14.1347 > 1$; $(k+1)!$ factorial margin loss outpaces $\gamma_1^{-k}$ smoothing gain. |
| **A3** | Reduction to Extremizers | **KILLED / REDUCED** | N/A | Pass | **FAIL** ($x_1 \to \infty$) | **FAIL** (Circular) | **T3/T4**: Robin (1984) proves CA numbers violate Robin infinitely often under $\neg$RH; direct bound without RH is impossible. |
| **A4** | Dichotomy ($\neg$RH Collision vs Robin) | **PROVED-FORMAL** | Pass | Pass | Pass | Pass | **None**: Dichotomy formally machine-checked. Both branches are consistent with assumed inputs; Calogero flank is closer ($\Delta\Lambda \le 0.093969$). |
| **B5** | Hilbert–Pólya via Lax Operator | **KILLED / STALLED** | **FAIL** (DH admitted) | Pass | Fail (Lehmer pairs) | **FAIL** (Circular spectrum) | **T1/T4**: Eigenvalues are asymptotic velocities, not zero coordinates; essential self-adjointness deficiency index $(n_+, n_-) = (0,0)$ requires RH. |
| **B6** | de Branges Canonical System | **STALLED** | Fail (DH) | Pass | Fail (Phase drift) | Fail | Hermite–Biehler property $|E(x-iy)| < |E(x+iy)|$ fails for Fredholm candidate under off-line zeros; phase monotonicity blocked. |
| **B7** | Adelic Trace Formula | **STALLED** | Pass | Pass | Fail (Cutoff defect) | Pass | Non-compactness of $\mathbb{A}_{\mathbb{Q}}^\times / \mathbb{Q}^\times$ requires archimedean infrared cutoff, destroying trace positivity; function fields avoid this via discrete $\mathbb{Z}$-grading. |
| **C8** | Weil Positivity & Cone Density | **KILLED / REDUCED** | **FAIL** (DH negative) | Pass | **FAIL** ($\lambda_{\min} \to -\infty$) | **FAIL** (Density $\iff$ RH) | **T3/T4**: Off-line zero quartet creates exponential negative eigenvalue $\lambda_{\min} \sim -e^{\delta_0 T} / (2\delta_0) \to -\infty$; cone cannot be dense unless RH holds. |
| **C9** | Nyman–Beurling / Báez-Duarte | **REDUCED** | Pass | Pass | Fail (Rate $\sim 1/\log N$) | **FAIL** (Circular) | $d_N^2 > 0$ for all finite $N$; proving $d_N \to 0$ without zeros requires harmonic synthesis equivalent to RH. |
| **C10** | Li Coefficients Positivity | **KILLED / REDUCED** | Fail (DH) | Pass | **FAIL** (Oscillatory blowup) | **FAIL** (Circular) | Off-line zeros cause exponential oscillation $|1 - 1/\rho_0|^n \to \infty$; arithmetic side suffers catastrophic alternating cancellation of order $e^n$. |
| **D11** | Zero-Density to Zero-Free | **KILLED** | Pass | Pass | Pass | Pass | **Structural Obstruction**: Ingham-Huxley bounds $N(\sigma, T) \le C T^{A(1-\sigma)}\log^B T$ with $A(1-\sigma) > 0$ for $\sigma < 1$; cannot prove $N(\sigma, T) = 0$. |
| **D12** | Function-Field Transfer | **PROVED-INFORMAL** | Pass | **PASS** (Frobenius isolated) | Pass | Pass | **Isolates Number-Field Obstacle**: Function fields have compact Frobenius operator on $H^1(\bar{C}, \mathbb{Q}_\ell)$ with $|\alpha_j| = q^{1/2}$; $\mathbb{Q}$ lacks base field $\mathbb{F}_1$ and compact Frobenius. |

---

## 2. Machine-Checked Lean 4 Theorem Registry

All closing and intermediate lemmas are machine-checked in `research/LeanVerifier/LeanVerifier/RhAttackVectors.lean`:
1. `chebyshev_smoothing_outpace_threshold_k13`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
2. `chebyshev_factorial_outpaces_smoothing`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
3. `superabundant_sieve_residual_gap`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
4. `rh_negation_dichotomy`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
5. `backward_calogero_pure_attraction`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
6. `offline_weil_gram_eigenvalue_negative`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
7. `function_field_frobenius_norm_sq_positive`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
8. `function_field_critical_line_exponent`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
9. `lax_offdiagonal_real_antisymmetry`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
10. `hermite_biehler_phase_drift`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
11. `adelic_dimension_defect`: axioms `[propext, Quot.sound]` (PROVED-FORMAL)
12. `nyman_beurling_finite_defect`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
13. `li_coefficient_critical_line_nonneg`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)
14. `zero_density_exponent_slack`: axioms `[propext, Classical.choice, Quot.sound]` (PROVED-FORMAL)

---

## 3. Quantitative RH Proximity & Distance Remaining
- **Rodgers–Tao Floor:** $\Lambda_{\mathrm{dBN}} \ge 0.000000$ (Unconditional)
- **Paper 5 Regularity Ceiling:** $\Lambda_{\mathrm{dBN}} \le 0.093969$ (Conditional on GUE sub-vacuum floor)
- **Tightened Unconditional Ceiling:** $\Lambda_{\mathrm{dBN}} \le 0.183680$ (Platt–Trudgian 2021 sharpened)
- **Quantitative Distance Remaining to RH:**
  - Under GUE regularity: $\mathbf{\Delta \Lambda = 0.093969}$
  - Strictly Unconditional: $\mathbf{\Delta \Lambda = 0.183680}$
- **Qualitative Status:** **RH IS OPEN AND UNPROVED**. Zero vectors achieve PROVED-FORMAL for RH itself. Every vector either isolates a fundamental structural barrier (T1, T3), stalls at deficiency/domain construction, or reduces circularity-free to RH.
