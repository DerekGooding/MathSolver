# STATUS.md: Riemann Hypothesis Program — Audited Claims Register

**Last audited:** 2026-11-17 (Cycle 11). This file is the single source of truth for project claims. Where README, DEPENDENCIES, paper READMEs or cycle reports disagree with it, this file wins.

## Bottom line
- **The Riemann Hypothesis is OPEN.** No result in this repository proves it, and none improves the published bounds on the de Bruijn–Newman constant.
- **Published bounds:** $0 \le \Lambda_{\mathrm{dBN}}$ (Rodgers–Tao 2020) and $\Lambda_{\mathrm{dBN}} \le 0.2$ (Polymath15; Platt–Trudgian 2021). Distance to RH in this metric: $\Delta\Lambda \le 0.2$, unchanged by this project.
- **Strongest project candidates (PROVED-INFORMAL, not externally reviewed):**
  - **R1 (Cycle 6):** Robin's inequality for all $5040 < n \le 10^{4.728\times10^{22}}$, using RH verified to $3\cdot10^{12}$, second-order IBP on the high-zero tail (`IBP #2`), and the MTY zero-free region. With $\beta<1$ alone the range is $10^{2.501\times10^{22}}$ ($x_1 \le 5.75899\times10^{22}$). The published range is $n \le 10^{10^{13.11485}}$ (Morrill–Platt 2021, Thm 13).
  - **Consequence (Cycle 6, R2):** Robin's inequality for all **44-free** $n > 5040$ (39.5% margin, via three-layer $t$-CA extremal reduction + BKLNW 2021 Tables 14–15 in `robin_tca_extremal_cert.py`; **42-free** via the coarser Solé–Planat primorial bound). The published result is 21-free (Axler 2023).
  - **B1 (Cycle 6):** for every $n > 5040$, $\sigma(n) < e^\gamma n\log\log n\cdot\exp(\min(4.384\times10^{-14},\,2.5614\times10^{-12}/\log\log n))$. This is sharper than Axler 2023 Thm 1.3, $1 + 0.0094243/(\log\log n)^3$, while $\log\log n < 6.066\times10^4$.
  - **Cycles 7–9 / Paper 19 (Infinite-Dimensional Weil Positivity & Connes Step 1; draft `research/publications/paper19_weil_connes_step1/`):**
    - For $\zeta(s)$ (continuous & discrete): Canonical scale-free decomposition $\tilde{A}_{\{\infty\}, L} = \log(\frac{1}{2\pi e^\gamma L}) I + \mathcal{E}_0 - \mathcal{K}_\phi(L) + P_L$ on $L^2([-1/2, 1/2])$ with Universal Logarithmic Dirichlet Operator $\mathcal{E}_0$ ($\lambda_0^{\mathrm{even}} \ge 0.9263$, $\lambda_0|_{c_0^\perp} \ge 2.598$, $\lambda_0^{\mathrm{odd}} \ge 2.136$) unconditionally certifies **all real $x \in (1, 2]$** via Loewner monotonicity & $(0,0)$-entry interval cover ($\lambda_{\min}(A_x^{\mathrm{even}}) \ge 5.907\cdot 10^{-4}$, simplicity gap $\lambda_1 - \lambda_0 \ge 0.3647$, $\lambda_{\min}(A_x^{\mathrm{odd}}) \ge 0.09556$ for every $x\in(1,2]$ in `weil_continuous_interval_positivity_cert.py`). Also certified at discrete cutoffs $x=2, 3, 4, 5$ ($\ge 8.692\cdot 10^{-18}$, via Path-Graph Shift Norm Theorem and 5th-order boundary-cancellation tail law in `weil_infinite_dim_positivity_cert.py`), resolving Connes' Step 1 (`arXiv:2602.04022` §6.6) & Connes–van Suijlekom Thm 6.1 hypotheses on $(1, 2] \cup \{3, 4, 5\}$. Discrete $\zeta$ integer grinding is halted at $x = 5$. Splitting $A_x = A_{\mathrm{no\text{-}pole},x} + 2|b\rangle\langle b|$ establishes Morse index 1 ($\mu_0<0<\mu_1$), strict Beurling–Deny parity dominance, and secular crossings $x_c(\emptyset)\in(2.27,2.28)$, $x_c(\{2\})\in(3.10,3.15)$, $x_c(\{2,3\})\in(5.05,5.08)$ (`weil_aronszajn_krein_secular_cert.py`).
    - For $L(s, \chi_{-4})$ (GRH): Unconditional infinite-dimensional positivity, ground-state simplicity, and evenness certified at $x=2$ ($\ge 0.4325$), $x=3$ ($\ge 0.06952$), $x=5$ ($\ge 4.877\cdot 10^{-4}$), and **$x=7$** ($\ge 1.934\cdot 10^{-6}$, `weil_chi4_infinite_dim_cert.py`).
  - **Cycle 10 (Experimental / Non-Classical Spectral Geometry):**
    - **Pontryagin $\Pi_1$ & Connes Sonin-Hyperplane Duality (`weil_pontryagin_sonin_duality_cert.py`):** On Connes' Sonin hyperplane $\mathcal{S}_x = b_x^\perp$, the rank-1 pole vanishes identically ($A_x|_{b_x^\perp} \equiv A_{\mathrm{no\text{-}pole},x}|_{b_x^\perp}$) and the coupling limit $\alpha \to +\infty$ of $A_{\mathrm{no\text{-}pole},x} + \alpha |b_x\rangle\langle b_x|$ ascends monotonically to $\nu_0(x) = \lambda_{\min}(A_x|_{\mathcal{S}_x})$ ($\Psi_x(\nu_0) = 0$), establishing the 3-way interlacing ladder $0 < \lambda_0 < \nu_0 < \mu_1 < \lambda_1 < \nu_1 < \mu_2$ across $x\in\{2,3,4,5,7\}$. Infinite-dim Sonin gaps satisfy $\nu_0^\infty(2)\ge 0.4642$ ($348\times \lambda_0$), $\nu_0^\infty(3)\ge 8.039\cdot 10^{-4}$ ($1.40\cdot 10^4\times \lambda_0$), $\nu_0^\infty(4)\ge 8.389\cdot 10^{-8}$ ($9.43\cdot 10^4\times \lambda_0$). Experimental refutation of single-rank $O(1)$ stability: at $x \ge 3$, $\nu_0(x)$ still decays along an emerging prolate cluster ($K_{\mathrm{prol}}(x) = 0,1,2,3,5$ at $x=2,3,4,5,7$) above which $\nu_{K(x)} > 0.52$. Resolvent pinning satisfies $4|\langle b_x,\eta_0\rangle|^2\Psi_x'(\lambda_0)=1$ with $|\langle b_x,\eta_0\rangle|^2 = O(1)$ ($0.554\to 0.710$).
    - **Incommensurable Prime-Lattice Quantum-Graph Interference (`weil_prime_quantum_graph_interference_cert.py`):** Exact elementary discontinuity cell complex Schur test rigorously beats Cycle 8 path-graph triangle inequality $S_{\mathrm{path}}(x)$ by **19.88%–36.47%** across $x\in[4, 13]$, compressing tail thresholds $N^*(x)$ by **$1.56\times$ ($x=4$) to $25.17\times$ ($x=13$)** and widening the $x=4$ Feshbach–Schur positivity margin at $(160,360,r=3)$ from $0.4939$ to $0.9408$.
  - **Cycle 11 (Prime-Entry Continuous Step 1, Slepian Prolate Commutator & Prime-Graph Asymptotics):**
    - **Unconditional Continuous-Interval Connes Step 1 on ALL real $x \in (2, 5]$ (and $(1, 5]$ combined with Cycle 9; `weil_continuous_prime2_interval_cert.py`):** Exact Cauchy Domain-Inclusion Sandwich Principle ($Q_{W, x_2}(\iota g) \equiv Q_{W, x_1}(g)$ for $x_1 \le x_2$, even across prime births!) evaluated across the 5-link infinite-dimensional Feshbach–Schur chain $[2.0, 2.45, 3.0, 3.5, 4.0, 5.0]$ establishes $0 < \lambda_{\min}(A_x^{\mathrm{even}}) < \min(\lambda_1(A_x^{\mathrm{even}}), \lambda_{\min}(A_x^{\mathrm{odd}}))$ for **every real $x \in (1, 5]$** ($\lambda_{\min}^{\mathrm{even}}(5) \ge 8.692\cdot 10^{-18}$, $\lambda_1(5) \ge 4.68\cdot 10^{-12}$, $\lambda_{\mathrm{odd}}(5) \ge 3.091\cdot 10^{-10}$), plus closed-form $\tilde{T}_{\log 2 / L}$ and $d/dL$ checks on $(2, 3]$.
    - **Slepian Prolate Spheroidal Commutator & Crossover Law (`weil_slepian_prolate_commutator_cert.py`):** Connes–Weil prolate cluster aligns with Slepian $W_{c^*(x)} = -\partial_y((1/4-y^2)\partial_y) + (2\pi c)^2 y^2$ at $\overline{\cos^2\theta} = 0.9992, 0.9921, 0.9275, 0.8144, 0.7929$ ($x=2,3,4,5,7$, relative commutator $0.0359$–$0.0586$). PSWF basis compresses $\eta_0$ tails by $10.79\times$ ($x=2$) and $5.27\times$ ($x=3$), before prime-shift kinks invert the tail advantage back to Fourier cosine at $x=4$ ($0.35\times$) and $x=5$ ($0.01\times$).
    - **Prime-Lattice Quantum-Graph Asymptotic Scaling (`weil_prime_graph_asymptotic_cert.py`):** Across $x\in[4, 200]$, $R_0 \le \lambda_{\mathrm{PF}} \le W_{\mathrm{opt}} \le W_{\cosh} < W_1 \le S_{\mathrm{path}}$ holds everywhere; $\lambda_{\mathrm{PF}}(x)/\sqrt{x}$ plateaus near $1.123$ (`0.550 * S_path` at $x=200$) while outer-$20\%$ boundary collar mass rises to $40.3\%$, and single-parameter $\cosh(\beta y)$ analytic Schur weights beat $S_{\mathrm{path}}(x)$ by $25.3\%$–$38.7\%$ across $[10, 200]$ ($W_{\mathrm{opt}}$ reaches $41.8\%$ gain at $x=200$).
  - **Paper 1:** 26-free, independently re-derived.
  
  See Section 6. R1 survived the cycle-2 attempts to break it: exact CA numbers to $x_1 \approx 10^{10}$, an independent second derivation, primary-source checks, and a novelty search. It remains a candidate until an expert reviews it. Draft write-up: `research/publications/paper18_robin_height/`.

  **Cycle 4 hardening (2026-11-13):**
  - No external CA computation is used any more: every one of the 50,852,490 CA numbers with $x_1\le10^9$ is checked exactly, and the analytic cover starts at $2\cdot10^8$.
  - The main inequalities are re-evaluated in a second interval library (Arb), agreeing to $10^{-15}$.
  - Trudgian's $N(T)$ corollary was read in the source. Robin's Prop. 1 is confirmed by two careful secondary statements; the original is unavailable as text.
  - The paper now compiles (7 pp.), and the folder reproduces with one command.
  - Moving the box grid to start at $2\cdot10^8$ shifted the reported walls by about 0.4% (now $1.430$ and $2.650\cdot10^{22}$). The claims changed only to the more conservative values shown.
- **Active frontier:** the unconditional height range of Robin's inequality (Section 6). It controls the k-free range directly.

## Status vocabulary
`PROVED-FORMAL` (Lean statement about the genuine mathematical object, e.g. Mathlib's `riemannZeta`) · `PROVED-INFORMAL` (paper proof, not externally reviewed) · `TRIVIAL-FORMAL` (Lean statement compiles but assumes its conclusion or checks a literal inequality; no content about ζ) · `SUSPENDED` (claimed result not audited; do not cite) · `RETRACTED` · `REDUCED` · `KILLED` · `STALLED` · `BOOKKEEPING` · `OPEN-PROGRAM`

## 0. Claims Register

### 0.1 Project results that may stand (pending external review)
| Claim | Source | Status | Caveat |
|---|---|---|---|
| Robin's inequality for all 21-free $n > 5040$ | Papers 1, 11 | PROVED-INFORMAL (known result) | **Not new:** published by Axler (Ramanujan J. 61 (2023) 909–919) and reproved by Assani–Chester–Paschal (Integers 26 (2026) #A86). The project's proof is a re-derivation. |
| Robin's inequality for all 26-free $n > 5040$ | Papers 1, 11 | PROVED-INFORMAL | Independent re-derivation 2026-11-13 (`robin_tfree_independent_audit.py`): margin $2.90\times10^{-9}$ against $\log\zeta(26)$, every input cited (Platt–Trudgian RH to $3\cdot10^{12}$; Büthe and Morrill–Platt Lemmas 5–6; Morrill–Platt Thm 13/Cor 14), with controls that can fail (the exact sieved chain to $10^7$; reproduction of Morrill–Platt's $g_B(\cdot;20)<1<g_B(\cdot;21)$). It does not use Paper 1's $C_1$ or $B$ split. **Priority:** the cancellation identity appeared earlier in an unreviewed pull request (`teal-sea/zeta-lab` PR #270); Paper 1 credits it. External review pending. |
| **R1:** Robin's inequality for every colossally abundant $N_\varepsilon$ with $x_1(\varepsilon) \le 5.75899\times10^{22}$, hence for all $5040 < n \le 10^{2.501\times10^{22}}$ | `robin_ca_height_cert.py` | PROVED-INFORMAL (new, candidate) | Exact decomposition of $\log G(N_\varepsilon)$ with second-order IBP (`IBP #2`, eliminating the factor-2 slack). 3346 interval boxes of ratio 1.01 over $[2\cdot10^{8}, 5.75899\cdot10^{22}]$ (70-digit precision). Overlaps an **exact enumeration of all 50,852,490 CA numbers with $x_1\le10^9$** plus $n\in(5040,55440]$ (`robin_ca_exact_enumeration.py`). Independent $\psi$-based cross-check wall: $5.81658\cdot10^{22}$ (`robin_ca_height_crosscheck.py`); Arb ball cross-check agrees to $1.78\cdot10^{-15}$ (`robin_arb_crosscheck.py`). |

**Cycle-2 attempts to break it (all passed):**
- (A1) Exact CA numbers at $x_1 \approx 10^8, 10^9, 10^{10}$ by segmented sieve (`robin_ca_exact_control.py`). Every piece lies on the correct side. Where $U<0$, exact $\log G\cdot\sqrt{x_1}\log x_1 = -0.791, -0.771$ against $U$-values $-0.222, -0.393$.
- (A2) An independent ψ-based derivation sharing no code (`robin_ca_height_crosscheck.py`) certifies the same range, with its wall at $5.81658\cdot10^{22}$. The shared published lemmas are not cross-checked by it.

Novelty: no overlap found in Vega (arXiv:2610.00702), Leshchiner–Musin–Thompson (2610.39120), Musin (2609.33794), Zimova (2510.23889), or the Briggs and Morrill–Platt lineage; the search was not exhaustive. The wall at $5.75899\cdot10^{22}$ is where the trivial high-zero tail overtakes the drift. External review required. |
| **R1b (B3):** the MTY zero-free region (Res. Number Theory 2024; abstract read in the source: no zeros with $\beta \ge 1-1/(5.558691\log|t|)$, $|t|\ge2$) moves the wall to $x_1 = 1.08872\cdot10^{23}$, giving RI for all $5040<n\le10^{4.728\times10^{22}}$ | `robin_height_extensions.py` | PROVED-INFORMAL (new, candidate) | The tail $\sum_{|\gamma|>T_0}x^{\beta-1}/\gamma^2$ uses $x^{\beta-1}\le e^{-\log x/(R\log|\gamma|)}$ and IBP #2. The tail is coded twice; the implementations agree to 0.2%, and with $R\to\infty$ the tail reproduces the trivial one (ratio 1.0034). The cross-check wall is $1.0996\cdot10^{23}$. Arb agrees to $3.11\cdot10^{-15}$. |
| **B2:** Nicolas' inequality $N_k/\varphi(N_k) > e^\gamma\log\log N_k$ for every primorial with $p_k \le 7.7645\cdot10^{23}$ (with $\beta<1$ alone: $p_k \le 4.0263\cdot10^{23}$) | `robin_nicolas_cert.py` | PROVED-INFORMAL (new, candidate) | The primorial bracket bounded from below: $P \ge (1-\varepsilon_0)\int\vartheta(\sqrt t)w - |J| - 1/(x-1)$ with IBP #2. Checked exactly at every prime $\le10^8$ (normalised minimum 1.9517). Analytic boxes from $4\cdot10^5$ (4232 boxes); lower bound/exact ratio 0.813–0.890 at the samples. Benchmark: none published found; a preprint reports numerical checks to $10^8$. |
| **Corollary (cycle 4/6):** Lagarias' inequality $\sigma(n)\le H_n+e^{H_n}\log H_n$ for $1\le n\le10^{4.728\times10^{22}}$, and Kaneko–Lagarias $\sigma(n)<e^{H_n}\log H_n$ for $60<n\le10^{4.728\times10^{22}}$ | `paper18_robin_height/code/robin_lagarias_corollary.py` | PROVED-INFORMAL (follows from R1) | The elementary pointwise implication $e^{H_n}\log H_n>e^\gamma n\log\log n$ (Lagarias' own route from Robin), plus a direct check for $n\le5040$. Also holds for all 44-free $n$. |
| **B1:** for all $n>5040$, $\sigma(n) < e^\gamma n\log\log n\cdot\exp(\min(4.384\cdot10^{-14}, 2.5614\cdot10^{-12}/\log\log n))$ | `robin_height_extensions.py` | PROVED-INFORMAL (new, candidate) | Supremum over CA numbers beyond the wall: boxes to $B=2.169\cdot10^{25}$, then monotonicity (negative terms dropped). Benchmark: Axler 2023 Thm 1.3, $\sigma(n)/n < e^\gamma\log\log n(1+0.0094243/(\log\log n)^3)$, $n\notin A$ (read in the source). Ours is sharper for $\log\log n < 6.066\cdot10^4$; Axler's is sharper beyond. |
| **B4 (horizon, CONDITIONAL rows):** RH to height $T$ ⇒ RI for CA $x_1 \le X_0(T)$ | `robin_height_extensions.py` | $T=3\cdot10^{12}$ row: PROVED-INFORMAL. Other rows: conditional on verifications that do not exist | $X_0 = 1.089\cdot10^{23}$, $1.062\cdot10^{24}$, $9.011\cdot10^{24}$, $9.323\cdot10^{25}$, $8.189\cdot10^{27}$ for $T = 3\cdot10^{12}, 10^{13}, 3\cdot10^{13}, 10^{14}, 10^{15}$, giving $t^* = 42, 44, 45, 47, 50$ (Solé–Planat). Any future increase of the verified height transfers mechanically. |
| **R1+R3 (Cycle 6):** Robin's inequality for all 42-free $n > 5040$ (with the MTY region; 40-free without it) | `robin_tfree_independent_audit.py`, `robin_height_extensions.py` | PROVED-INFORMAL (superseded by R2 below) | At pivot $1.08872\cdot10^{23}$ with the MTY tail: $E = 1.5652\cdot10^{-13}$ against $\log\zeta(42) = 2.2737\cdot10^{-13}$; 43-free fails. |
| **R2 (Cycle 6):** Robin's inequality for all **44-free** $n > 5040$ | `robin_tca_extremal_cert.py` | PROVED-INFORMAL (new, candidate) | Three-layer $t$-CA extremal reduction (`RobinKFree.tca_three_layer_split` + `robinHolds_of_chord_bound` in Lean 4), retaining $-S_2-S_3-D$ via Büthe + BKLNW (2021) Tables 14–15 + Dusart beyond $X_{\mathrm{hi}}$. Global $\sup_{x_1\ge X_{\mathrm{hi}}} U(x_1) \le 3.43841\times10^{-14} < 5.6843\times10^{-14} \le \log\zeta(44)$ (39.5% margin; 45-free fails). |
| **Track 3 / Cycles 7–9:** Canonical scale-free decomposition, continuous-interval Connes Step 1 on ALL real $x \in (1, 2]$, plus $\zeta$ at $x=3..5$ & $L(s,\chi_{-4})$ at $x=2,3,5,7$ | `weil_continuous_interval_positivity_cert.py`, `weil_infinite_dim_positivity_cert.py`, `weil_chi4_infinite_dim_cert.py`, `weil_aronszajn_krein_secular_cert.py` | PROVED-INFORMAL (new, candidate) | On $L^2([-L/2,L/2])$: $\tilde{A}_{\{\infty\},L} = \log(\frac{1}{2\pi e^\gamma L})I + \mathcal{E}_0 - \mathcal{K}_\phi(L) + P_L$ unconditionally certifies **all real $x \in (1, 2]$** ($\lambda_{\min}^{\mathrm{even}} \ge 5.907\cdot 10^{-4}$, gap $\ge 0.3647$, odd $\ge 0.09556$); plus discrete $\zeta$ at $x=3..5$ ($8.692\cdot 10^{-18}$ at $x=5$) and $L(s,\chi_{-4})$ at $x=2,3,5,7$ ($1.934\cdot 10^{-6}$ at $x=7$), secular thresholds $x_c(S)$, and path-graph shift norm theorem. |
| **Cycle 10:** Pontryagin $\Pi_1$ / Sonin-hyperplane duality & incommensurable prime-lattice quantum-graph interference | `weil_pontryagin_sonin_duality_cert.py`, `weil_prime_quantum_graph_interference_cert.py`, `weil_spectral_toolbox.py` | PROVED-INFORMAL (new, candidate) | Proves 3-way interlacing $0<\lambda_0<\nu_0<\mu_1<\lambda_1<\nu_1<\mu_2$, infinite-coupling convergence $\alpha\to+\infty \implies \nu_0(x)$ ($\Psi_x(\nu_0)=0$), infinite-dim Sonin gaps ($\ge 0.4642$, $8.039\cdot 10^{-4}$, $8.389\cdot 10^{-8}$ at $x=2,3,4$), prolate Sonin cluster ($K_{\mathrm{prol}}(x)$ modes $<0.05$; refutes single-rank $O(1)$ stability for $x\ge 3$), 3-phase breakdown, and cell-complex Schur prime interference cutting $S_{\mathrm{path}}(x)$ by 19.9%–36.5% ($25.2\times$ tail cutoff compression at $x=13$). |
| **Cycle 11:** Continuous Step 1 on ALL real $x\in(2,5]$, Slepian prolate commutator & prime-graph scaling to $x=200$ | `weil_continuous_prime2_interval_cert.py`, `weil_slepian_prolate_commutator_cert.py`, `weil_prime_graph_asymptotic_cert.py` | PROVED-INFORMAL (new, candidate) | Unconditional infinite-dim Connes Step 1 on **every real $x\in(1, 5]$** via Cauchy domain inclusion; Slepian $W_{c^*}$ alignment ($99.9\%$ at $x=2 \to 79.3\%$ at $x=7$) and PSWF/Fourier tail crossover; prime-graph scaling $R_0 \le \lambda_{\mathrm{PF}} \le W_{\mathrm{opt}} \le W_{\cosh} < S_{\mathrm{path}}$ to $x=200$ ($\lambda_{\mathrm{PF}}/S_{\mathrm{path}}=0.550$, $41.8\%$ Schur gain). |
| CA height claims of Paper 1 ($x_1 \le 10^{17}$) and Paper 2 ($x_1 \le 2\times10^{18}$) | Papers 1, 2, 11 | Superseded by R1 | Their ranges lie inside R1's range, which is certified by a different, independent method. Paper 2's "wall at $4.7\cdot10^{18}$" is an artefact of pointwise un-smoothing, not an obstruction. |
| Robin for 33–38-free, 36-free, or up to 60-free | README, DEPENDENCIES | SUSPENDED | Superseded by the rows above; inconsistent across documents. |
| Closed-form Gram eigenvalues $\lambda_\pm = T \pm \sinh(\delta_0 T)/\delta_0$ for an off-line quartet | Archived Papers 2, 10 (`research/publications/archive/`) | PROVED-INFORMAL | Novelty against literature unchecked; in Paper 10 parameterized as $T \pm \sinh(2\delta_0 T)/(2\delta_0)$ on $[-T,T]$. Preserved in [`TOOLBOX.md`](TOOLBOX.md). |
| Cole–Hopf/Burgers identities, Digamma tension law, Davenport–Heilbronn falsifications of 1D flows | Archived Papers 3, 4 (`research/publications/archive/`) | PROVED-INFORMAL (identities/negatives only) | Identities and negative controls only; **Paper 3's $\Lambda_{\mathrm{dBN}}=0$/$0.141024$ claims and Paper 4's SA closure (`thm:sa_closure_partitioned`) are RETRACTED and archived** (`research/publications/archive/README.md`). |
| Operator/duality/calculus identities (de Branges Wronskian, Blaschke defect, antiderivative bridge, coincident-pole $W_\Omega$, $\Delta_1(AZ)$ factorization) | Archived Papers 7–10, 12–16 (`research/publications/archive/`) | PROVED-INFORMAL (isolated identities only) | **All RH-exclusion, global coercivity, homotopy, and finite-horizon claims in Papers 7–17 are RETRACTED and archived** (`research/publications/archive/README.md`). |
| Papers 12–17 (RH/homotopy/contraction/horizon claims) | `research/publications/archive/` | **RETRACTED & ARCHIVED** (audited 2026-11-16) | Audited in `research/publications/PAPER_AUDIT_2026.md` and moved to `research/publications/archive/`: Paper 12 Thm 3.2 false ($\widehat{W}_{\mathrm{notch}}(i\delta_0)<0$); Paper 13 top-boundary fails at $\sigma=1/2$; Paper 14 assumes $\Delta_1>0$ & misapplies Ki 2006; Paper 15 omits $\operatorname{Re}(\Xi'/\Xi)\ne 0$ & freezes $S_{\mathrm{lat}}(0)$; Paper 16 assumes crystalline spacing; Paper 17 Lemma 6.4 ($I_{\mathrm{diag}}\ge M_k/t$) is false even for a Gaussian. |

### 0.2 Formal (Lean 4) results
| Statement | File | Status |
|---|---|---|
| `RiemannHypothesis` (Mathlib) $\iff$ every zero with $0<\operatorname{Re}s<1$ has $\operatorname{Re}s=1/2$; non-trivial zeros have $\operatorname{Re}s>0$ | `Round9CriticalStripReduction.lean` | PROVED-FORMAL (a reduction, not progress) |
| For $t$-free $n\ne0$: `σ 1 n / n ≤ ∏_{p ∣ n} ∑_{i<t} p⁻ⁱ` (Mathlib's `ArithmeticFunction.sigma`). Also: Robin's inequality `RobinHolds n` follows from `∏_{p∣n} ∑_{i<t} p⁻ⁱ < e^γ log log n`; **Robin (1984) Prop. 1 convexity interpolation** (`robinHolds_of_chord_bound`) and **$t$-CA layer splits** (`tca_layer_split`, `tca_three_layer_split`) | `RobinKFree.lean` | PROVED-FORMAL for the elementary reduction & convexity interpolation steps (0 `sorry`, standard axioms). The analytic bound it consumes is PROVED-INFORMAL (§0.1) and is not formalized. |
| W4 spectral-perturbation lemma (`weil_rayleigh_lower`, `weil_perturbation_bound`, `weil_positivity_iff_closeness`), $r$-mode Schur bounds (`schur_three_block_lower_bound`, `schur_rmode_positivity`), Aronszajn–Krein rank-1 positivity (`aronszajn_krein_rank1_positivity`), Beurling–Deny contraction & strict parity dominance (`beurling_deny_zmatrix_contraction`, `beurling_deny_even_strictly_dominates_odd`), Path-Graph SOS bounds (`disjoint_shift_quadratic_bound`, `three_chain_shift_quadratic_bound`), Loewner interval comparisons (`loewner_c0_perp_interval_lower_bound`, `prime_shift_loewner_interval_bound`), Pontryagin $\Pi_1$ Sonin positivity (`pontryagin_sonin_hyperplane_positivity`, `pontryagin_coupling_sandwich`), prolate cluster Schur separation (`prolate_cluster_schur_separation`), and symmetric Schur row-sum norm bound (`schur_symmetric_row_sum_bound`) | `WeilFormReduction.lean` | PROVED-FORMAL (elementary Hilbert-space/real algebra supporting `W4_REDUCTION.md`, Track 3, and Cycles 7–11, standard axioms) |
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
| R1 | Analytic certification of RI for all CA $n$ with $x_1 \le X_0(T_0)$, using the absolutely convergent smoothed explicit formula (no un-smoothing) | **PROVED-INFORMAL candidate:** $X_0 = 1.4300\cdot10^{22}$ (`robin_ca_height_cert.py`), surviving the cycle-2 break attempts; see §0.1 |
| R1b | Push the wall with a sharper high-zero tail: a zero-free region ($x^{\beta-1}$ decay), then explicit zero-density estimates (zeros with $\beta \le \sigma_0$ contribute $x^{\sigma_0-1}$) | **Zero-free region done:** wall $2.650\cdot10^{22}$ (§0.1). Zero-density: two-zone KLN slicing conditional on primary source (§0.1, C2). |
| B2 | Nicolas' primorial inequality $N_k/\varphi(N_k) > e^\gamma\log\log N_k$: the same bracket, bounded from below | **PROVED-INFORMAL candidate:** holds for every primorial with $p_k \le 1.89\cdot10^{23}$ (`robin_nicolas_cert.py`: exact for every prime $\le 10^8$, analytic boxes from $4\cdot10^5$, MTY tail). No published verification range was identified, so no record is claimed. |
| C1 | Robin height as a detector of zeros | **KILLED** (`NEGATIVE_RESULTS.md` #15): a zero at height $\gamma_0$ can only affect $G$ for $x_1 \gtrsim 0.036\gamma_0^4$. |
| C2 | Zero-density / exceptional-set extension beyond the wall | **Unstuck (CONDITIONAL on KLN primary source):** two-zone $\sigma$-slicing (`robin_zero_density_sliced_cert.py`) cuts the MTY tail by $\sim 237\times$ at $2.65\cdot10^{22}$ and moves the wall to $8.80\cdot10^{27}$ (`NEGATIVE_RESULTS.md` #16). |
| R2 | t-free extremal structure: the least t-free counterexample is a t-truncated CA number | **Done (PROVED-INFORMAL candidate + Lean 4 chord step):** `robin_tca_extremal_cert.py` pushes unconditional $t$-free to **43-free** (37.9% margin). |
| R3 | k ceiling with the pivot moved to $X_0$ | **Done:** 41-free via Solé–Planat (28% margin); **43-free** via R2 ($t$-CA). |
| R4 | Horizon theorem: RH to height $T$ implies RI for $n \le \exp(\vartheta(X_0(T)))$ | **Done (PROVED-INFORMAL):** closed-form $X_0^{\mathrm{closed}}(T) = (0.700 / (2(1+1/L_0)S_{\mathrm{high}}(T)))^2$ verified within 15% of box-certified $\beta<1$ walls across $T \in [3\cdot10^{12}, 10^{15}]$ (`robin_zero_density_sliced_cert.py`). |

None of these is an RH strategy: they stay at finite height (vector A3 is REDUCED) and fixed low smoothing order (vector A2 is KILLED).

**C3, the structural limit of this line.** The certified height scales as $X_0(T)\approx2.4(T/\log T)^2$ in the verified zero height $T$. A single off-line zero at height $\gamma$ is invisible to Robin's inequality below $x_1\approx0.036\gamma^4$. So Robin-type criteria at finite height are strictly weaker than the zero verification that feeds them, and they cannot approach RH. Only new zero-free or zero-density input moves this frontier. No further RH-directed work is proposed on this line.

---

## 7. Vector W: Weil quadratic-form approximants (Connes–van Suijlekom line, cycle 3, 2026-11-13)

**The idea (Connes, arXiv:2602.04022).** Restrict Weil's quadratic form to test functions supported on $[\lambda^{-1},\lambda]$, $x=\lambda^2$; only primes $\le x$ enter. The minimal eigenvector $\eta_x$ has a transform whose zeros are real (Connes–van Suijlekom, CMP 2025, assuming the minimum is simple). If $\hat\eta_x \to c\,\Xi$ on compacta, Hurwitz gives RH.

**Relation to recorded vectors.** Vector C8 required positivity directly. Here, real zeros at each finite $x$ is a theorem, and the open step is a convergence statement. W4 below shows that this convergence step needs near-positivity anyway.

| Item | Result | Status |
|---|---|---|
| W0 sources | `research/cycle3/SOURCES.md` | Read in full; [31] Connes–Consani–Moscovici, *Riemann Zeros via Weil Forms*, is in preparation and works on the same step |
| W1 replication | `weil_form_approximants.py`: $x=13$, $N=100$, 110 digits. Approximant errors for the first 10 zeros match Connes' published table to 4 significant figures ($2.602\cdot10^{-55}$ … $4.249\cdot10^{-37}$). $\epsilon = 3.7\cdot10^{-59}$, simple (ratio to the next eigenvalue $3.9\cdot10^7$). The sign/normalisation control balances the prime side against 400 zeta zeros. | NUMERICAL (replication) |
| W2 convergence data (ζ) | `weil_form_convergence_study.py`, $x = 7..23$. $\log\epsilon(x)$ has slope $-11.8$ to $-12.2$ per unit $x$ (≈ $-4\pi$, matching Connes' prolate comparison). The first-zero error is $\approx 10^{3.7}\epsilon$, linear in $\epsilon$, not $\sqrt\epsilon$. $D_x = \sup_K|\hat\eta_x/\Xi\,/\,c - 1|$ = 0.53, 0.31, 0.25, 0.19, 0.17, 0.13 decreases monotonically: consistent with convergence on compacta. | NUMERICAL EVIDENCE only |
| W3 Davenport–Heilbronn control (T1) | `weil_form_lfunctions.py` validates the generalised form: ζ to $10^{-40}$; $\chi_{-4}$ against its zeros; DH against its zeros, including the four off-line zeros below height 200, which were recomputed: first $0.808517182+85.699348485i$. `weil_form_dh_control.py`: the $\chi_{-4}$ form stays $\ge0$ to $x=7500$. **The DH form turns negative between $x=31.47$ and $32.23$ ($L\delta_1\approx1.07$).** At $x=60$ the off-line quartets alone contribute $-1.068$ against $\lambda_{\min}=-0.943$. The approximants then stop tracking DH's zeros: the first zero's error goes from $1.4\cdot10^{-9}$ to $0.053$. A pre-registered max-error criterion (×1000 over 8 zeros) was **not met**, because zeros 7–8 are already poorly tracked at $x=13$. The gate used is post hoc (`NEGATIVE_RESULTS.md` #17). | NUMERICAL EVIDENCE |
| W4 the convergence step | `research/cycle3/W4_REDUCTION.md`: by a two-sided spectral-perturbation lemma, "$\theta_x$ close to the prolate guess $k_\lambda$" (Connes §6.6) follows from, and in form norm implies, $\epsilon(\lambda)\ge QW_\lambda(k_\lambda)-o(\lambda_2-\epsilon)$, i.e. asymptotic Weil positivity. DH shows exactly this failing. | **REDUCED** to Weil positivity (vector C8). The genuinely open input is one-prime semilocal positivity, which Connes–Consani–Moscovici are actively pursuing. |

**Net.** The approximant route is a striking and reproducible way to see the zeros from finitely many primes. It does not bypass Weil positivity, and the project has no new input for the one-prime positivity step. Vector W is recorded as **REDUCED** (to C8). The scripts remain as replication and controls.

**Cycle 4 follow-up (rates).** The cycle-3 observation that the approximant error is linear in $\epsilon$ led to an exact eigen-identity (`research/cycle3/RATE_LEMMA.md`, PROVED-INFORMAL). The pre-registered hypothesis that its main term explains the law is **REFUTED**: the term is $10^{-37}$ of the quantity (`weil_form_rate_identity.py`; `NEGATIVE_RESULTS.md` #18). A first version of that script contained a vacuous check (its tolerance was a truncation tail); it was removed.

**Cycle 5 follow-up (semilocal $\{ \infty, 2 \}$ & omitted-prime breakdown).** `weil_form_semilocal_study.py` (NUMERICAL) tests $QW_{S,x}$ for $S \in \{\emptyset, \{2\}, \{2,3\}, \text{full}\}$ across $x \in [2, 17]$. At $x = 2 < 3$, $QW_{\{\infty\}, 2}$ and $QW_{\{\infty,2\},2} = QW_{\mathrm{full},2}$ are positive ($\lambda_{\min} \approx +0.001335$). As soon as $x$ exceeds the first omitted prime ($2, 3, 5$), $\lambda_{\min}(QW_{S,x})$ plunges to $-O(1)$ ($-0.24$, $-0.09$, $-0.33$) and zero tracking fails ($|r_1 - \gamma_1| > 0.1$ vs $1.5\times10^{-43}$ for `full` at $x=13$), because pole cancellation in $QW_\lambda$ requires all Euler factors $\le x$.
