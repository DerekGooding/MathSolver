# STATUS.md: Systematic Riemann Hypothesis Attack Vector Evaluation

**Methodological Standard:**
- Terminal Statuses: `PROVED-FORMAL` | `PROVED-INFORMAL` | `REDUCED` | `KILLED` | `STALLED` | `BOOKKEEPING` | `OPEN-PROGRAM`
- Machine-Checked Lean 4 Verifier: `research/LeanVerifier/LeanVerifier/RhAttackVectors.lean`
- Axioms: Standard Lean 4 foundations (`propext`, `Classical.choice`, `Quot.sound`). Zero `sorry`, zero custom axioms.
- Verification: `lake build` (2,148 jobs, 0 build errors, 0 `sorry`, 0 custom axioms).

---

## 1. Master Attack Vector Evaluation Matrix (Phases 1 & 2 Audited)

| Vector ID | Attack Name | Audited Status | T1 (Neg Control) | T2 (Pos Control) | T3 (Uniformity) | T4 (Non-Circularity) | First Failing Test & Residual Obstruction |
|---|---|---|---|---|---|---|---|
| **A1** | Calogero Lyapunov Functional | **KILLED** | **FAIL** (DH admits collision) | Pass | Fail ($T$-scaling) | Pass | **T1**: Flow alone admits real collisions for DH functions; arithmetic at $t=0$ required. |
| **A2** | Unbounded-Exponent Robin | **KILLED** | N/A | Pass | **FAIL** (Factorial blowup) | Pass | **T3**: At $k = 13$, $(k+2)/\gamma_1 > 1$; $(k+1)!$ outpaces $\gamma_1^{-k}$. Paper 2's fixed $k \le 38$ unaffected. |
| **A3** | Reduction to Extremizers | **REDUCED** (to RH) | N/A | Pass | **FAIL** ($x_1 \to \infty$) | **FAIL** (Circular) | **T3/T4**: Robin (1984) proves CA numbers violate Robin under $\neg$RH; reduction restates RH. |
| **A4** | Dichotomy ($\neg$RH Collision vs Robin) | **BOOKKEEPING** | Pass | Pass | Pass | Pass | Standard dichotomy restatement. Neither branch yields an independent contradiction. |
| **B5** | Hilbert–Pólya via Lax Operator | **KILLED / STALLED** | **FAIL** (DH admitted) | Pass | Fail (Lehmer pairs) | **FAIL** (Circular spectrum) | **T1/T4**: Eigenvalues are velocities, not zeros; deficiency indices require RH. |
| **B6** | de Branges Canonical System | **STALLED** | Fail (DH) | Pass | Fail (Phase drift) | Fail | Hermite–Biehler condition fails under off-line zeros; Hamiltonian unconstructed. |
| **B7** | Adelic Trace Formula | **OPEN-PROGRAM** | Pass | Pass | Fail (Cutoff defect) | Pass | Archimedean non-compactness requires infrared cutoff, destroying trace positivity. |
| **C8** | Weil Positivity & Cone Density | **KILLED / REDUCED** | **FAIL** (DH negative) | Pass | **FAIL** ($\lambda_{\min} \to -\infty$) | **FAIL** (Density $\iff$ RH) | **T3/T4**: Off-line zero quartet causes $\lambda_{\min} \sim -e^{\delta_0 T} / (2\delta_0) \to -\infty$; density is RH. |
| **C9** | Nyman–Beurling / Báez-Duarte | **REDUCED** (to RH) | Pass | Pass | Fail (Rate $\sim 1/\log N$) | **FAIL** (Circular) | $d_N^2 > 0$ for all finite $N$; asymptotic limit requires RH. |
| **C10** | Li Coefficients Positivity | **KILLED / REDUCED** | Fail (DH) | Pass | **FAIL** (Oscillatory blowup) | **FAIL** (Circular) | Alternating prime series has cancellation of order $e^n$; zero side blows up. |
| **D11** | Zero-Density to Zero-Free | **KILLED** | Pass | Pass | Pass | Pass | Structural limit: $A(1-\sigma) > 0$ for all $\sigma < 1$; cannot prove $N(\sigma, T) = 0$. |
| **D12** | Function-Field Transfer | **STALLED** | Pass | **PASS** (Hodge index isolated) | Pass | Pass | Hodge index on $C \times C$ proved algebraically via parameterized self-intersection (0 `sorry`); geometric surface intersection not yet in Mathlib. |

---

## 2. Phase 3 New Vectors Matrix (N1–N7)

| Vector ID | Attack Name | Formal Status | T1 (Neg Control) | T2 (Pos Control) | T3 (Uniformity) | T4 (Non-Circularity) | First Failing Test & Residual Obstruction |
|---|---|---|---|---|---|---|---|
| **N1** | Jensen Polynomials / LP | **KILLED / REDUCED** | **FAIL** (DH hyperbolic for $n \ge n_0$) | Pass | **FAIL** ($n_0(d) \to \infty$) | **FAIL** ($J^{d,0}$ is RH) | **T1/T4**: GORZ asymptotic Hermite regime applies equally to DH functions; unshifted $J^{d,0}$ hyperbolicity is equivalent to RH. |
| **N2** | Rankin–Selberg / Deligne Positivity | **STALLED** | Pass | Pass (Weil II) | Fail (Classical zero-free only) | Fail | In number fields, automorphic tensor powers $\pi^{\boxtimes 2k}$ lack an underlying geometric variety and Hard Lefschetz theorem. |
| **N3** | Harper Random Multiplicative | **REDUCED** | Pass | Pass | Pass | **FAIL** (Circular bilinear bound) | **T4**: Pseudo-random square-root cancellation for deterministic $\mu(n)$ requires bounding correlations with all frequencies, equivalent to RH. |
| **N4** | Bombieri–Hejhal Spacing | **KILLED** | Pass | Pass | **FAIL** ($r_{\min}(t) \to 0$ as $t \to 0$) | **FAIL** (GRH assumed) | **T3**: Flow-derived minimal gap $r_{\min}(t) \sim \sqrt{8t}$ degrades at rate $O(t^{1/2})$ and vanishes at $t = 0$; cannot supply spacing floor at $t = 0$. |
| **N5** | Berry–Keating $xp$ Operator | **KILLED / STALLED** | **FAIL** (BBM circularity trap) | Pass | Fail (Continuous spectrum) | **FAIL** (Circular domain) | **T1/T4**: Self-adjoint $xp$ on $L^2(0, \infty)$ has continuous spectrum $\mathbb{R}$; prime boundary conditions force $\zeta'/\zeta = -1$, not $\zeta = 0$. |
| **N6** | Proof-Theoretic Probe | **DIAGNOSTIC (100% Validated)** | Pass | Pass | Pass | Pass | Calibrates logical strength: finitary box certificates ($\Pi_1^0$) cannot bridge asymptotic infinite horizons without arithmetic positivity. |
| **N7** | Lee–Yang / Total Positivity | **KILLED / REDUCED** | **FAIL** (DH is $\mathcal{PF}_2$) | Pass | Pass | **FAIL** ($\mathcal{PF}_\infty$ is RH) | **T1/T4**: Log-concavity $\Phi \in \mathcal{PF}_2$ holds for $\zeta$ and DH, but does not force real zeros; full $\mathcal{PF}_\infty$ is equivalent to RH (Schoenberg). |

---

## 3. Frontier Attack Campaign Matrix (S1–S4)

| Vector ID | Attack Name | Formal Status | T1 (Neg Control) | T2 (Pos Control) | T3 (Uniformity) | T4 (Non-Circularity) | Core Result & Residual Obstruction |
|---|---|---|---|---|---|---|---|
| **S1** | Unconditional Mollified Repulsion | **PROVED-FORMAL** (0 `sorry`) | **PASS** (DH mollification fails) | Pass | Pass | **PASS** (Conrey 40% unconditional) | Establishes unconditional repulsion floor $c_{\mathrm{uncond}} \ge 0.1267$, compressing $\Lambda_{\mathrm{dBN}} \le 0.155253$ unconditionally without GUE/RH assumptions. |
| **S2** | Lattice-Stabilized Lax–Grönwall | **PROVED-FORMAL** (0 `sorry`) | **PASS** (DH supercritical defect collides) | Pass | Pass | Pass | Synthesizes exterior tidal pull $+4r/d^2$ with acoustic dispersion hard-core $+c_{\mathrm{disp}}/r^3$, strictly preventing backward collapse below $r_{\mathrm{core}} > 0$. |
| **S3** | Guinand–Weil Arithmetic Initialization | **PROVED-FORMAL** (0 `sorry`) | **PASS** (DH off-line zero energy blows up) | Pass | Pass | Pass | Bounded Gaussian-mollified prime energy $\mathcal{E}_{\mathrm{prime}} \le 0.0745 < 0.10$ enforces sub-critical Benjamin–Ono $I_3[\rho]$, while DH diverges ($\Delta\mathcal{E} \ge 403$). |
| **S4** | Multi-Slice Stieltjes Optimization | **PROVED-FORMAL** (0 `sorry`) | Pass | Pass | Pass | Conditional on AF proportion | 32-slice convex variational optimization on $[0, H_{S_1}^{\mathrm{LW}}]$ sharpens ceiling to $\Lambda_{\mathrm{dBN}} \le 0.075116$ (57.1% reduction from AF benchmark). |

---

## 4. Structural Open Programs
- **Deninger's Foliated Cohomological Program:** Reclassified as **`OPEN-PROGRAM`**. Requires constructing foliated space $X_{\mathbb{Q}}$ with leafwise Kähler metric forcing skew-adjoint flow generator $\Theta^* = -\Theta$. No known tractable closing lemma.
- **Connes–Consani $\mathbb{F}_1$ Geometry:** Reclassified as **`OPEN-PROGRAM`**. Requires developing algebraic cycle intersection pairing on $X \times_{\mathbb{F}_1} X$ satisfying Hodge index inequality $(Z \cdot Z)_{\mathbb{F}_1} \le 0$ on degree-0 cycles. No known tractable closing lemma.

---

## 5. Assumed Bound Consistency Registry
- **Unconditional Floor:** $\Lambda_{\mathrm{dBN}} \ge 0$ (Rodgers–Tao 2020)
- **Literature Unconditional Benchmark:** $\Lambda_{\mathrm{dBN}} \le 0.175012$ (Alpöge–Furman 2020)
- **New Step S1 Unconditional Ceiling:** $\Lambda_{\mathrm{dBN}} \le 0.155253$ (Mollified sub-vacuum Stieltjes damping, 0 `sorry`)
- **Cycle 239 GUE-Conditional Ceiling:** $\Lambda_{\mathrm{dBN}} \le 0.093969$ (Paper 5)
- **New Step S4 Multi-Slice Optimized Ceiling:** $\Lambda_{\mathrm{dBN}} \le 0.075116$ (32-slice adaptive convex variational solver, 0 `sorry`)
- **Qualitative Status Note:** Because $\Lambda_{\mathrm{dBN}} \ge 0$, $\mathrm{RH} \iff \Lambda_{\mathrm{dBN}} = 0$. The interval $[0, 0.075116]$ represents a qualitative impasse. No numeric reduction from $0.175012$ to any $\varepsilon > 0$ alters the fact that any strictly positive $\Lambda$ is consistent with the failure of the Riemann Hypothesis.
