# STATUS.md: Riemann Hypothesis Program — Audited Claims Register

**Last audited:** 2026-11-13. This file is the single source of truth for project claims. Where README, DEPENDENCIES, paper READMEs or cycle reports disagree with it, this file wins.

## Bottom line
- **The Riemann Hypothesis is OPEN.** No result in this repository proves it, and none improves the published bounds on the de Bruijn–Newman constant.
- **Published bounds:** $0 \le \Lambda_{\mathrm{dBN}}$ (Rodgers–Tao 2020) and $\Lambda_{\mathrm{dBN}} \le 0.2$ (Polymath15; Platt–Trudgian 2021). Distance to RH in this metric: $\Delta\Lambda \le 0.2$, unchanged by this project.
- **Strongest project candidate:** Robin's inequality for 26-free $n > 5040$ (Paper 1), independently re-derived on 2026-11-13 (`research/verification/robin_tfree_independent_audit.py`); pending external review. The published benchmark is 21-free (Axler 2023).
- **Active frontier:** the unconditional height range of Robin's inequality (Section 6). It controls the k-free range directly.

## Status vocabulary
`PROVED-FORMAL` (Lean statement about the genuine mathematical object, e.g. Mathlib's `riemannZeta`) · `PROVED-INFORMAL` (paper proof, not externally reviewed) · `TRIVIAL-FORMAL` (Lean statement compiles but assumes its conclusion or checks a literal inequality; no content about ζ) · `SUSPENDED` (claimed result not audited; do not cite) · `RETRACTED` · `REDUCED` · `KILLED` · `STALLED` · `BOOKKEEPING` · `OPEN-PROGRAM`

## 0. Claims Register

### 0.1 Project results that may stand (pending external review)
| Claim | Source | Status | Caveat |
|---|---|---|---|
| Robin's inequality for all 21-free $n > 5040$ | Papers 1, 11 | PROVED-INFORMAL (known result) | **Not new:** published by Axler (Ramanujan J. 61 (2023) 909–919) and reproved by Assani–Chester–Paschal (Integers 26 (2026) #A86). The project's proof is a re-derivation. |
| Robin's inequality for all 26-free $n > 5040$ | Papers 1, 11 | PROVED-INFORMAL | Independent re-derivation 2026-11-13 (`robin_tfree_independent_audit.py`): margin $2.90\times10^{-9}$ against $\log\zeta(26)$, every input cited (Platt–Trudgian RH to $3\cdot10^{12}$; Büthe and Morrill–Platt Lemmas 5–6; Morrill–Platt Thm 13/Cor 14), with controls that can fail (the exact sieved chain to $10^7$; reproduction of Morrill–Platt's $g_B(\cdot;20)<1<g_B(\cdot;21)$). It does not use Paper 1's $C_1$ or $B$ split. **Priority:** the cancellation identity appeared earlier in an unreviewed pull request (`teal-sea/zeta-lab` PR #270); Paper 1 credits it. External review pending. |
| Robin's inequality for every colossally abundant $n$ with largest prime $x_1 \le 2\times10^{18}$ (Paper 2), and for $x_1 \le 10^{17}$ (Paper 1, Thm 5) | Papers 1, 2, 11 | SUSPENDED (under audit) | This is a **height** claim. If correct it would exceed Morrill–Platt's published range $n \le 10^{10^{13.11485}}$, and with the reduction in `robin_tfree_independent_audit.py` it would give 32-free ($10^{17}$) or 34-free ($2\times10^{18}$). The CA certification has not been independently audited (Section 6, R1). |
| Robin for 33–38-free, 36-free, or up to 60-free | README, DEPENDENCIES | SUSPENDED | Superseded by the rows above; inconsistent across documents. |
| Closed-form Gram eigenvalues $\lambda_\pm = T \pm \sinh(\delta_0 T)/\delta_0$ for an off-line quartet | Papers 2, 10 | PROVED-INFORMAL | Novelty against literature unchecked. |
| Cole–Hopf/Burgers identities, Digamma tension law, Davenport–Heilbronn falsifications of 1D flows | Papers 3, 4 | PROVED-INFORMAL | Identities; not progress toward RH. |
| Operator/duality identities (de Branges Wronskian, Blaschke defect, antiderivative bridge) | Papers 7–10 | PROVED-INFORMAL | Identities; novelty unchecked. |
| Papers 12–17 | `research/publications/` | SUSPENDED | Written after the Nov 10 audit; not audited. |

### 0.2 Formal (Lean 4) results
| Statement | File | Status |
|---|---|---|
| `RiemannHypothesis` (Mathlib) $\iff$ every zero with $0<\operatorname{Re}s<1$ has $\operatorname{Re}s=1/2$; non-trivial zeros have $\operatorname{Re}s>0$ | `Round9CriticalStripReduction.lean` | PROVED-FORMAL (a reduction, not progress) |
| Algebraic identities and rational inequalities supporting Papers 1–10 | `research/LeanVerifier/` | PROVED-FORMAL as algebra only; see `research/LeanVerifier/SCOPE.md` |
| Phase 5, Micro-Cycle (MC1–MC4), S1–S4, B1–B4 modules | various | TRIVIAL-FORMAL: conclusions such as $\Lambda \le 0$ or "zeros are real" enter as hypotheses |
| `standalone_riemann_hypothesis` | deleted 2026-11-13 | RETRACTED: assumed all zeros of an arbitrary `Xi` are real |

### 0.3 Retracted claims
| Claim | Reason |
|---|---|
| RH proved (Paper 10 legacy capstone, Cycle 223, P5-3, MC4) | Circular: assumes a zero-free corridor up to the critical line, or takes "all zeros real" as a hypothesis. |
| $\Lambda_{\mathrm{dBN}} \le 0.124791$ (Paper 6), $\le 0.101842$ (Paper 9) | Double-counted shells; positive Cauchy kernel used in place of the signed Stieltjes kernel. |
| Round 8, Attacks XXXIV–XXXVI | Certificates printed PASS unconditionally; the Lax script used placeholder (unmoved) zeros. Scripts removed 2026-11-13. |
| $\Lambda_{\mathrm{dBN}} \le 0.155253$ (S1), $\le 0.154608$ (sub-vacuum), $\le 0.093969$ (Paper 5), $\le 0.075116$ (S4), $\le 0.071968$ (B2); Stieltjes damping minorant $> 1$ (Attacks A–D) | Not reproduced: each certificate's own assertion fails with the current code (computed 0.1672, 0.1556, 0.0968, 0.0769, 0.0736; minorant 0.918). Independently, the framework is the one behind the retracted 0.1248/0.1018 bounds, and S1's "Alpöge–Furman 0.175012" benchmark is not a verified published bound. Scripts quarantined; see `research/verification/quarantine/README.md`. |
| Robin for 36-free through 60-free | Already quarantined by the Nov 10 audit; 15 dependent red-team suites and `red_team_attack_suite.py` (which declared 36-free "100% rigorous") quarantined 2026-11-13. |

### 0.4 Suspended claims (unaudited; do not cite)
| Claim | Source | Why suspended |
|---|---|---|
| $\Lambda_{\mathrm{dBN}} \le 0.183680$ | README dashboard (Cycle 226) | Not audited. |
| Rounds 5–7, Attacks XXV–XXXIII (Jensen–Pólya enclosures, Krein corridors, dBN "record descent") | `research/verification/*_cert.py` | Finite-sample numerical checks presented as certificates. In particular "corridor $[0.55,1]$ certified zero-free" is not established by any finite computation. |

### 0.5 Round 9 (Attacks XXXVII–XXXIX)
Re-scoped to falsifiable tests; all three fail as RH strategies. See `NEGATIVE_RESULTS.md`, Group V.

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
| **N6** | Proof-Theoretic Probe | **DIAGNOSTIC** | Pass | Pass | Pass | Pass | Calibrates logical strength: finitary box certificates ($\Pi_1^0$) cannot bridge asymptotic infinite horizons without arithmetic positivity. |
| **N7** | Lee–Yang / Total Positivity | **KILLED / REDUCED** | **FAIL** (DH is $\mathcal{PF}_2$) | Pass | Pass | **FAIL** ($\mathcal{PF}_\infty$ is RH) | **T1/T4**: Log-concavity $\Phi \in \mathcal{PF}_2$ holds for $\zeta$ and DH, but does not force real zeros; full $\mathcal{PF}_\infty$ is equivalent to RH (Schoenberg). |

---

## 3. Frontier, Breakthrough, Phase 5 and Micro-Cycle Vectors (re-audited 2026-11-13)

These vectors were previously listed as `PROVED-FORMAL`. Their Lean modules compile, but the statements are algebraic one-liners or take the analytic conclusion as a hypothesis, so they carry no content about ζ.

| Vector | Name | Original claim | Audited status |
|---|---|---|---|
| S1 | Unconditional Mollified Repulsion | $\Lambda_{\mathrm{dBN}} \le 0.155253$ unconditional | RETRACTED (certificate fails; see 0.3); Lean TRIVIAL-FORMAL |
| S2 | Lattice-Stabilized Lax–Grönwall | Backward collapse prevented below $r_{\mathrm{core}}$ | SUSPENDED; Lean TRIVIAL-FORMAL |
| S3 | Guinand–Weil Arithmetic Initialization | Sub-critical prime energy | SUSPENDED; Lean TRIVIAL-FORMAL |
| S4 | Multi-Slice Stieltjes Optimization | $\Lambda_{\mathrm{dBN}} \le 0.075116$ | RETRACTED (certificate fails; see 0.3); Lean TRIVIAL-FORMAL |
| B1 | Heat-Regularized Weil Multiplier | Positive definiteness on $V_a$ | SUSPENDED; Lean TRIVIAL-FORMAL |
| B2 | Higher Littlewood Moment Cascade | $\Lambda_{\mathrm{dBN}} \le 0.071968$ | RETRACTED (certificate fails; see 0.3); Lean TRIVIAL-FORMAL |
| B3 | Calogero–BO Soliton Invariant Trap | Invariant non-collision domain | SUSPENDED; 1D flows cannot separate ζ from DH (NEGATIVE_RESULTS, Group I) |
| B4 | Selberg Multiplicativity Rigidity | Sub-critical defect for ζ | SUSPENDED; Lean TRIVIAL-FORMAL |
| P5-1 | Infinite-Lattice BO Soliton Conservation | Uniform hard-core gap | RETRACTED as an RH step; Lean TRIVIAL-FORMAL |
| P5-2 | Lax & Prime Multiplicativity Unification | Positive Lax eigenvalue gap | RETRACTED as an RH step; Lean TRIVIAL-FORMAL |
| P5-3 | Boundary Limit & $\Lambda_{\mathrm{dBN}} \le 0$ | RH | RETRACTED (circular) |
| MC1 | Newman Real-Zero Equivalence | $z \in \mathbb{R} \Rightarrow \operatorname{Re}s = 1/2$ | Correct coordinate change; trivial |
| MC2 | Cauchy Flow Non-Bifurcation | Simple roots preserved | TRIVIAL-FORMAL ($N \le 0 \Rightarrow N = 0$) |
| MC3 | Rodgers–Tao Lower Bound | $0 \le \Lambda_{\mathrm{dBN}}$ | TRIVIAL-FORMAL; the result is Rodgers–Tao (2020), cited, not reproved |
| MC4 | Standalone Master RH | RH | RETRACTED; module deleted |

---

## 4. Structural Open Programs
- **Deninger's Foliated Cohomological Program:** Reclassified as **`OPEN-PROGRAM`**. Requires constructing foliated space $X_{\mathbb{Q}}$ with leafwise Kähler metric forcing skew-adjoint flow generator $\Theta^* = -\Theta$. No known tractable closing lemma.
- **Connes–Consani $\mathbb{F}_1$ Geometry:** Reclassified as **`OPEN-PROGRAM`**. Requires developing algebraic cycle intersection pairing on $X \times_{\mathbb{F}_1} X$ satisfying Hodge index inequality $(Z \cdot Z)_{\mathbb{F}_1} \le 0$ on degree-0 cycles. No known tractable closing lemma.

---

---

## 5. Bound Consistency Registry
- **Published floor:** $\Lambda_{\mathrm{dBN}} \ge 0$ (Rodgers–Tao 2020).
- **Published ceiling:** $\Lambda_{\mathrm{dBN}} \le 0.2$ (Polymath15; Platt–Trudgian 2021).
- **Project ceilings:** none currently valid. 0.124791, 0.101842, 0.155253, 0.154608, 0.093969, 0.075116, 0.071968 and "0" RETRACTED; 0.183680 SUSPENDED.
- **Distance to RH:** $\Delta\Lambda \le 0.2$ (published), unchanged by this project.

---

## 6. Active Frontier: Robin's Inequality (opened 2026-11-13)

**Published benchmarks (checked 2026-11-13 against the papers):**
- Height: Robin's inequality (RI) holds for $5040 < n \le 10^{10^{13.11485}}$ (Morrill–Platt, *Integers* 21 (2021) A28, Thm 13; arXiv:1809.10813v4). Corollary 14: RI for $13\# \le n \le 29\,996\,208\,012\,611\#$.
- k-free: 21-free (Axler 2023). No later extension was found in a literature search of 2024–2026.
- RH verified to height $3.000175\times10^{12}$ (Platt–Trudgian, *Bull. LMS* 2021). No higher published verification was found.

**Key structural fact (from `robin_tfree_independent_audit.py`).** If RI is known for all $n \le X\#$, the t-free range is set by the error budget at the pivot $X$, which is dominated by the prime-square drift $2/(\sqrt{X}\log X)$. The conditional values are $t^*(X) = 26, 29, 32, 34, 37, 40$ for $X = 3\cdot10^{13}, 10^{15}, 10^{17}, 2\cdot10^{18}, 10^{20}, 10^{22}$. **The k-free frontier is therefore the height frontier.**

| Attack | Goal | Status |
|---|---|---|
| R1 | Analytic certification of RI for all CA $n$ with $x_1 \le X_0(T_0)$, using the absolutely convergent smoothed explicit formula (no un-smoothing). Heuristic budget: drift $\approx 0.78/(\sqrt{x}\log x)$ against a zero tail above $T_0$ of $\le 2.96\cdot10^{-12}/\log x$ (with only $\beta<1$) puts the wall near $10^{22}$, not the $4.7\cdot10^{18}$ reported in Paper 2. | OPEN (next) |
| R2 | t-free extremal structure: the least t-free counterexample is a t-truncated CA number | OPEN |
| R3 | k ceiling with the pivot moved to $X_0$ | OPEN (follows from R1 mechanically) |
| R4 | Horizon theorem: RH to height $T$ implies RI for $n \le \exp(\vartheta(X_0(T)))$ | OPEN |

None of these is an RH strategy: they stay at finite height (vector A3 is REDUCED) and fixed low smoothing order (vector A2 is KILLED).
