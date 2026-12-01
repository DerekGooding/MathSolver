# Comprehensive Forensic Audit of Papers 1–18 (2026-11-16)

This document records the complete per-paper audit evaluating all 18 manuscripts in `research/publications/` against three strict criteria:
1. **Confirmed:** Mathematical proofs are valid, non-circular, bug-free, and reproduced by non-vacuous code/checks.
2. **Self-contained:** Compiles cleanly and reproduces from explicit cited inputs without hidden or quarantined dependencies.
3. **Worthy of frontier publishing:** Novel, non-superseded, and advancing a genuine mathematical frontier.

See [`STATUS.md`](../../STATUS.md) (single source of truth) and [`TOOLBOX.md`](../../TOOLBOX.md) for the surviving verified tools extracted from these papers.

---

## Master Verdict Matrix (Papers 1–18)

| Paper | Confirmed? | Self-Contained? | Frontier-Worthy? | Audited Classification & Disposition |
|---|---|---|---|---|
| **Paper 1** (`paper1_primorial_26_free`) | **Yes** (`21/26-free`, sharpness; CA horizon superseded) | Mostly yes | **Superseded by Paper 18** | Boundary-jump cancellation & $p_N$ sharpness admitted to `TOOLBOX.md`. |
| **Paper 2** (`paper2_spectral_frontier_33_free`) | **Partial** (`33/34-free` & Gram $\lambda_\pm$ valid; `4.7e18` "wall" is un-smoothing artefact) | **No** (missing `.bib` key, broken `\ref`) | **Superseded by Paper 18** (Robin); Gram $\lambda_\pm$ novelty unchecked | Gram eigenvalues & $(k+2)/\gamma_1$ threshold admitted to `TOOLBOX.md`. |
| **Paper 3** (`paper3_debruijn_newman_annihilation`) | **No** (`README` claims $\Lambda=0$/RH; `.tex` claims retracted `0.141024` via Cauchy kernel; internal contradictions) | **No** (unverified 2026 preprints) | **No** (Vector A1 KILLED) | **RETRACTED** ($\Lambda$/RH claims); Cole–Hopf & Digamma identities in `TOOLBOX.md`. |
| **Paper 4** (`paper4_rh_contenders`) | **Partial** (1D collapse valid; SA closure contradicted by its own falsification script & uses quarantined certs) | **No** (imports quarantined scripts) | **No** (1D negative; CA superseded by Paper 18) | SA closure **RETRACTED/SUSPENDED**; $\mathcal{T}=V$ & 202-particle collapse in `TOOLBOX.md`. |
| **Paper 5** (`paper5_euler_calogero_gue_regularity`) | **No** (conditional on RH+GUE; retracted `0.093969` fails reproduction; wrong Cauchy kernel) | **No** (cert quarantined) | **No** | **RETRACTED** ($\Lambda$ bound); sub-equilibrium collapse & $\pi^2/3$ in `TOOLBOX.md`. |
| **Paper 6** (`paper6_paley_wiener_weil_bridge`) | **No** (Pillar 2 `v_sigma > 0` assumes RH; Pillar 3 is $21\times 21$ truncated matrix; prints retracted/unverified bounds) | **No** (circular + `KAPPA_AF`) | **No** (`README` says not for submission) | **RETRACTED** ($\Lambda$ & RH exclusion); signed Stieltjes kernel Lean lemmas in `TOOLBOX.md`. |
| **Paper 7** (`paper7_hermite_biehler_phase_flow`) | **No** (Vector C $\lambda_n = O(n\log n)$ assumes RH; `README` claims circular minimum principle; prime loop capped at $e^{12}$) | **No** | **No** | **RETRACTED** (RH/Vector A–C proofs); modulus defect identity in `TOOLBOX.md`. |
| **Paper 8** (`paper8_euler_kronecker_de_branges_unification`) | **Partial** (Sets 1–3 operator/torus identities valid; Set 4 $\lambda_0 > 0$ omits prime comb; `thm:dh_cancellation` false) | **No** (script prints `0.124791`) | **No as written** | Set 4 **RETRACTED**; Wronskian, Blaschke, Cayley–Schur dualities in `TOOLBOX.md`. |
| **Paper 9** (`paper9_fundamental_antiderivative_turan_closure`) | **Partial** (Pillar 1 calculus bridge & Pillar 2 retraction valid; Pillar 3 prime matrix is literally $0$) | **No** | **No** | Pillar 3 **RETRACTED**; Fundamental Antiderivative Bridge in `TOOLBOX.md`. |
| **Paper 10** (`paper10_spectral_operator_theory`) | **Partial** (Gram $\lambda_\pm$, $PW_\Omega$ proj, $\Theta_M$ unitarity, antiderivative bridge valid; §5 $\inf_{A,B>0}$ is $0$ & circular; §4 $\Omega$ mismatch & fake zeros) | **No** (links legacy script) | **No as written** | §5 & §4.2 **RETRACTED**; surviving operator identities in `TOOLBOX.md`. |
| **Paper 11** (`paper11_robin_crossover_sharpness`) | **Partial** (`21/26/34-free` valid; `lem:monotonicity` formula error; `4.7e18` barrier refuted by Paper 18) | **No** (broken `\tail`, wrong `.bib`) | **Superseded by Paper 18** | Superseded by Paper 18. |
| **Paper 12** (`paper12_krein_blaschke_homotopy`) | **No** (Thm 3.2 false: $\widehat{W}_{\mathrm{notch}}(i\delta_0) < 0$; Python evaluates wrong formula; assumes simple zeros & Lehmer-free) | **No** | **No** | **RETRACTED** (Thm 3.2/4.1/5.2); rational notch contraction in `TOOLBOX.md`. |
| **Paper 13** (`paper13_coincident_krein_homotopy_conservation`) | **Partial** (Krein dual $W_\Omega$ valid; §4 top-boundary condition fails at $\sigma=1/2$ & lacks $T\to\infty$ existence) | **No** (undefined `\e` macro) | **No** | Homotopy proof **RETRACTED**; coincident-pole $W_\Omega(x)$ dual in `TOOLBOX.md`. |
| **Paper 14** (`paper14_derivative_anomalies_turan_descent`) | **No** (claims $\Delta_1 > 0$ without proof; Thm 3.2 omits off-line zeros; misapplies Ki 2006 globally) | **No** | **No** | **RETRACTED** (RH/Lehmer descent claims). |
| **Paper 15** (`paper15_hadamard_turan_quadratic_contraction`) | **No** (Thm 3.2 ignores $\operatorname{Re}(\Xi'/\Xi) \ne 0$; Thm 4.1 freezes $S_{\mathrm{lat}}(0)$ across derivatives) | **No** | **No** | **RETRACTED** (contraction/horizon claims); Laguerre–Turán formula in `TOOLBOX.md`. |
| **Paper 16** (`paper16_multiplicative_turan_poisson_contraction`) | **Partial** ($\Delta_1(AZ)$ identity valid; Thm 4.1 assumes uniform crystalline zero lattice) | **No** | **No** | Poisson $O(\log T)$ horizon **RETRACTED**; $\Delta_1(AZ)$ identity in `TOOLBOX.md`. |
| **Paper 17** (`paper17_capstone_finite_horizon_homotopy_rh`) | **No** (Lemma 6.4 $I_{\mathrm{diag}} \ge M_k/t$ **false** even for Gaussian; fake 8-point "interval check") | **No** | **No** | **RETRACTED** (Theorem 1.2 RH claim). |
| **Paper 18** (`paper18_robin_height`) | **Yes** (`PROVED-INFORMAL` candidate; Lean 4 Prop. 1 & $t$-CA split `PROVED-FORMAL`) | **Yes** (exact CA $\le 10^9$; Arb + $\psi$-crosscheck; 11/11 `reproduce.py`) | **Yes** (from pre-Alpöge inputs; methods reusable for open GRH $L$-functions) | **STANDALONE CANDIDATE**: $n \le 10^{4.728\times 10^{22}}$ (Cycle 6 `IBP #2`), **44-free**, near-Robin, Nicolas, Lagarias, closed-form R4. *(Followed by `Papers 19–27`; see [`PUBLISH_QUEUE.md`](../../PUBLISH_QUEUE.md).)* |
