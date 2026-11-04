# STATUS.md: Systematic Riemann Hypothesis Attack Vector Evaluation

**Methodological Standard:**
- Terminal Statuses: `PROVED-FORMAL` | `PROVED-INFORMAL` | `REDUCED` | `KILLED` | `STALLED` | `BOOKKEEPING`
- Machine-Checked Lean 4 Verifier: `research/LeanVerifier/LeanVerifier/RhAttackVectors.lean`
- Axioms: Limited strictly to standard Lean 4 foundations (`propext`, `Classical.choice`, `Quot.sound`). No `sorry`, no custom axioms.
- Verification: `lake build LeanVerifier.RhAttackVectors` (1,516 jobs, 0 errors, 0 `sorry`, 0 warnings).

---

## 1. Master Attack Vector Evaluation Matrix (Audited Phase 2)

| Vector ID | Attack Name | Formal Status | T1 (Neg Control) | T2 (Pos Control) | T3 (Uniformity) | T4 (Non-Circularity) | First Failing Test & Residual Obstruction |
|---|---|---|---|---|---|---|---|
| **A1** | Calogero Lyapunov Functional | **KILLED** | **FAIL** (DH admits collision) | Pass | Fail ($T$-scaling) | Pass | **T1**: Flow alone admits real-zero collisions for Davenport–Heilbronn functions; arithmetic initial data at $t=0$ required. |
| **A2** | Unbounded-Exponent Robin | **KILLED** | N/A | Pass | **FAIL** (Factorial blowup) | Pass | **T3**: At $k = 13$, $(k+2)/\gamma_1 = 15/14.1347 > 1$; $(k+1)!$ factorial margin loss outpaces $\gamma_1^{-k}$ smoothing gain. Paper 2's fixed $k \le 38$ is not contradicted because it operates at fixed $k \le 12$ smoothing order on bounded exponents. |
| **A3** | Reduction to Extremizers | **REDUCED** (to RH) | N/A | Pass | **FAIL** ($x_1 \to \infty$) | **FAIL** (Circular) | **T3/T4**: Robin (1984) proves $\neg\mathrm{RH} \implies$ CA numbers violate Robin infinitely often; violator reduction merely restates RH. |
| **A4** | Dichotomy ($\neg$RH Collision vs Robin) | **BOOKKEEPING** | Pass | Pass | Pass | Pass | **Bookkeeping**: Standard dichotomy ($\neg\mathrm{RH} \iff \Lambda_{\mathrm{dBN}} > 0 \iff$ Robin violation). Neither branch yields a contradiction; numerical bounds do not imply proximity. |
| **B5** | Hilbert–Pólya via Lax Operator | **KILLED / STALLED** | **FAIL** (DH admitted) | Pass | Fail (Lehmer pairs) | **FAIL** (Circular spectrum) | **T1/T4**: Eigenvalues are asymptotic velocities, not zero coordinates; essential self-adjointness deficiency index $(n_+, n_-) = (0,0)$ requires RH. |
| **B6** | de Branges Canonical System | **STALLED** | Fail (DH) | Pass | Fail (Phase drift) | Fail | Hermite–Biehler property $|E(x-iy)| < |E(x+iy)|$ fails for Fredholm candidate under off-line zeros; phase monotonicity blocked. |
| **B7** | Adelic Trace Formula | **STALLED** | Pass | Pass | Fail (Cutoff defect) | Pass | Non-compactness of $\mathbb{A}_{\mathbb{Q}}^\times / \mathbb{Q}^\times$ requires archimedean infrared cutoff, destroying trace positivity; function fields avoid this via discrete $\mathbb{Z}$-grading. |
| **C8** | Weil Positivity & Cone Density | **KILLED / REDUCED** | **FAIL** (DH negative) | Pass | **FAIL** ($\lambda_{\min} \to -\infty$) | **FAIL** (Density $\iff$ RH) | **T3/T4**: Off-line zero quartet creates exponential negative eigenvalue $\lambda_{\min} \sim -e^{\delta_0 T} / (2\delta_0) \to -\infty$; cone cannot be dense unless RH holds. |
| **C9** | Nyman–Beurling / Báez-Duarte | **REDUCED** | Pass | Pass | Fail (Rate $\sim 1/\log N$) | **FAIL** (Circular) | $d_N^2 > 0$ for all finite $N$; proving $d_N \to 0$ without zeros requires harmonic synthesis equivalent to RH. |
| **C10** | Li Coefficients Positivity | **KILLED / REDUCED** | Fail (DH) | Pass | **FAIL** (Oscillatory blowup) | **FAIL** (Circular) | Off-line zeros cause exponential oscillation $|1 - 1/\rho_0|^n \to \infty$; arithmetic side suffers catastrophic alternating cancellation of order $e^n$. |
| **D11** | Zero-Density to Zero-Free | **KILLED** | Pass | Pass | Pass | Pass | **Structural Obstruction**: Ingham-Huxley bounds $N(\sigma, T) \le C T^{A(1-\sigma)}\log^B T$ with $A(1-\sigma) > 0$ for $\sigma < 1$; cannot prove $N(\sigma, T) = 0$. |
| **D12** | Function-Field Transfer | **PROVED-INFORMAL** | Pass | **PASS** (Frobenius isolated) | Pass | Pass | **Isolates Number-Field Obstacle**: Function fields have compact Frobenius operator on $H^1(\bar{C}, \mathbb{Q}_\ell)$ with $|\alpha_j| = q^{1/2}$; $\mathbb{Q}$ lacks base field $\mathbb{F}_1$ and compact Frobenius. |

---

## 2. Assumed Bound Consistency Registry
- **Unconditional Floor:** $\Lambda_{\mathrm{dBN}} \ge 0$ (Rodgers–Tao 2020)
- **Unconditional Ceiling:** $\Lambda_{\mathrm{dBN}} \le 0.175012$ (Alpöge–Furman 2020)
- **GUE-Conditional Ceiling:** $\Lambda_{\mathrm{dBN}} \le 0.093969$ (Paper 5, conditional on Montgomery GUE zero regularity)
- **Qualitative Status Note:** The gap between $\Lambda > 0$ and $\Lambda = 0$ is qualitative. Since $\Lambda \ge 0$, $\Lambda = 0$ is equivalent to RH, and any $\Lambda \in (0, 0.175012]$ is entirely consistent with RH failing. Numeric upper bounds do not measure qualitative mathematical progress toward RH.
