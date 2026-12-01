# MathSolver — Spectral Number Theory, Dedekind–Robin Landscapes, BSD Rank Functionals, and an Audited RH Research Archive

[![Status: Archived](https://img.shields.io/badge/Project_Status-Concluded_%26_Archived_(Dec_2026)-informational.svg)](STATUS.md)
[![Lean 4](https://img.shields.io/badge/Lean_4-v4.34.1_(3942_jobs,_0_sorry)-blue.svg)](research/LeanVerifier/SCOPE.md)
[![Certificates](https://img.shields.io/badge/Python_Certificates-296%2F296_Passing-brightgreen.svg)](research/verification/run_all_certificates.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> [!IMPORTANT]
> **Archival Notice (December 2026):**
> In **November 2026**, Levent Alpöge released a formal, machine-checked Lean 4 proof of both the classical **Riemann Hypothesis (RH)** and the **Generalized Riemann Hypothesis (GRH) for Dirichlet $L$-functions**, independently kernel-verified by the Lean FRO and the Mathlib Initiative. As an active attempt on RH, this project is therefore **concluded and preserved for posterity**.
>
> - **What this repository did *not* do:** Nothing in this repository proved RH or improved the pre-2026 unconditional de Bruijn–Newman bounds $0 \le \Lambda_{\mathrm{dBN}} \le 0.2$ on its own.
> - **Why this repository remains public and useful:** Across its audited final phases (**Cycles 6–24**, consolidated in **Papers 18–27**), the project produced a substantial body of **standalone, non-redundant results** on problems *not* settled by classical RH or Dirichlet GRH—including **Spectral Birch & Swinnerton-Dyer (BSD) analytic rank bounds**, **finite-scale Connes–Weil spectral geometry for $\mathrm{GL}(2)$–$\mathrm{GL}(5)$ & non-abelian $L$-functions**, **Dedekind ideal Robin violation archipelagos and class-group Cayley-graph theory**, **exact Krein / Sherman–Morrison / Beurling / Heat-Möbius operator identities**, **Lean 4 red-team static scanners**, and a **transparent forensic catalog of 30+ failed RH proof strategies**.
> - **Single source of truth:** Read [`STATUS.md`](STATUS.md) first. Where historical cycle notes or archived drafts disagree with [`STATUS.md`](STATUS.md), [`STATUS.md`](STATUS.md) governs.

---

## Quick Navigation

| If you are looking for… | Start here |
| :--- | :--- |
| **Plain-language overview** for general readers | [`leyman_summary.md`](leyman_summary.md) |
| **Audited master register** of every claim, caveat, and retraction | [`STATUS.md`](STATUS.md) |
| **Reusable theorems, operator identities, & spectral algorithms** | [`TOOLBOX.md`](TOOLBOX.md) |
| **Self-contained frontier manuscripts** (`Papers 18–27`, LaTeX + `reproduce.py`) | [`PUBLISH_QUEUE.md`](PUBLISH_QUEUE.md), [`research/publications/`](research/publications/) |
| **Why 30+ RH proof architectures fail** (circularity, `T1` DH, `T2` Beurling, kernel bugs) | [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md), [`PAPER_AUDIT_2026.md`](research/publications/PAPER_AUDIT_2026.md) |
| **What the Lean 4 library does and does *not* formalize** | [`research/LeanVerifier/SCOPE.md`](research/LeanVerifier/SCOPE.md) |
| **Red-team static & metaprogramming audit of Alpöge's 17.4M-LOC Lean proof** | [`research/audits/alpoge_2026/ALPOGE_2026_REDTEAM_REPORT.md`](research/audits/alpoge_2026/ALPOGE_2026_REDTEAM_REPORT.md) |
| **Literature inputs & constant provenance** | [`DEPENDENCIES.md`](DEPENDENCIES.md), [`research/verification/constants_provenance.md`](research/verification/constants_provenance.md) |

---

## Findings That Remain Useful Post-RH

Even with classical RH and Dirichlet GRH resolved, five self-contained areas of this repository address **independent mathematical frontiers** (`PROVED-INFORMAL` candidates backed by interval/high-precision certificates and Lean 4 algebraic/spectral kernels; pending external peer review):

### 1. Spectral Birch & Swinnerton-Dyer (BSD) Theory & Optimal Rank Bounds (`Papers 21–25`)
*Independent of classical RH and Dirichlet GRH: elliptic-curve $L$-functions lie on $\mathrm{GL}(2)$, BSD remains open, and Mestre–Odlyzko rank bounds are themselves formulated conditionally on GRH.*
- **Global Hilbert-Space Optimality over Mestre–Odlyzko (1986) ([`Paper 24`](research/publications/paper24_mestre_optimal_dh_euler_cayley_robin/)):** Proves the Connes–Weil Schur–Resolvent functional $\mathcal{R}_{\mathrm{BSD}}^{(0)}(E, x)$ is the unique global $L^2$ minimizer over all band-limited even test functions on $[-\frac{\log x}{2}, \frac{\log x}{2}]$ with $\hat{g}(0) = 1$, strictly dominating Mestre–Odlyzko, Hann, and Fejér across analytic ranks $r \in \{0, 1, 2, 3, 4\}$ (pinning Rank-3 $E_{5077a1}$ at prime cutoff $x = 7$ and Rank-4 $E_{234446a1}$ at $x = 11$, where Mestre–Odlyzko fails).
- **Sherman–Morrison Central-Rank Extraction & 4-Jet Legendre Hierarchy ([`Papers 22–23`](research/publications/paper23_legendre_jet_gl5_cubic_dedekind/)):** Establishes $\mathcal{R}_{\mathrm{BSD}}^{(0)}(E, x) = r_{\mathrm{an}}(E) + \mathcal{R}_{\mathrm{nc}}^{(0)}(E, x)$ via rank-1 Sherman–Morrison inversion, proves unconditional domain-inclusion monotonicity for central Fourier-jet capacities $\mathcal{C}_{\mathrm{BSD}}^{(0..3)}(E, x)$, and separates $r = 0..4$ into disjoint infinite-dimensional intervals.
- **BSD Parity-Crossing Bifurcation, Jet-Sonin Restoration, & Eigenvalue-Free First-Zero Locator ([`Papers 21, 22, 25`](research/publications/paper25_2jet_locator_dh_closedform_narrow_cubic/)):** Discovers that central zeros ($r \ge 1$, both $W = -1$ and $W = +1$) drive odd eigenmodes strictly below the even ground state above a finite prime threshold; proves universal even-over-odd restoration on the Order-2 Central Jet-Sonin space $\mathcal{S}_x^{(2)} = c_0^\perp \oplus d_1^\perp$; and reconstructs first non-central zeros $\gamma_1(E)$ via two deterministic linear solves without any eigensolver.

### 2. Finite-Scale Connes–Weil Spectral Geometry Across $\mathrm{GL}(1)$–$\mathrm{GL}(5)$ & Non-Abelian Fields (`Papers 19–23`)
*RH/GRH implies non-negativity ($A_x \succeq 0$) of restricted Weil operators, but **not** finite-cutoff ground-state simplicity or evenness ("Connes' Step 1", required by Connes–van Suijlekom *CMP* 2025 Thm. 6.1 for real-zero prolate approximants).*
- **Scale-Free Decomposition & Continuous-Interval Step 1 ([`Papers 19–21`](research/publications/paper19_weil_connes_step1/)):** Isolates the Universal Logarithmic Dirichlet Operator $\mathcal{E}_0$ on $L^2([-1/2, 1/2])$ and combines Loewner monotonicity with the isometric Cauchy Domain-Inclusion Sandwich Principle to certify infinite-dimensional Step 1 across **every real $x \in (1, 5]$** for $\zeta(s)$, **$(1, 7]$** for $L(s, \chi_{-4})$ and $\zeta_{\mathbb{Q}(i)}(s)$, **$(1, 13]$** for $\zeta_{\mathbb{Q}(\sqrt{5})}(s)$, and uniformly on **$(1, 2]$** for all primitive $\chi \pmod q$ ($q \ge 12$, with positivity horizon $X_{\mathrm{pos}}(q) \asymp (\log q)^2 \to \infty$).
- **Automorphic $\mathrm{GL}(2)$–$\mathrm{GL}(5)$, Rankin–Selberg, & Non-Abelian Dedekind Extensions ([`Papers 21–23`](research/publications/paper23_legendre_jet_gl5_cubic_dedekind/)):** Extends continuous infinite-dimensional Connes Step 1 beyond Dirichlet GRH to $\mathrm{GL}(2)$ newforms ($\Delta$, $E_{11a}$, $E_{37a}$, and all weight-2 newforms of level $N \ge 11$ on $(1, 2]$), $\mathrm{GL}(3)$ Gelbart–Jacquet lifts $\operatorname{Sym}^2 f$, degree-4 cuspidal Rankin–Selberg convolutions $L(s, f \times g)$ (uncovering conductor-dependent Morse-index healing), Kim–Shahidi $\mathrm{GL}(4)$ ($\operatorname{Sym}^3 f$, uncovering a forced $W = -1$ symplectic parity crossing on $\operatorname{Sym}^3 \Delta$), Kim $\mathrm{GL}(5)$ ($\operatorname{Sym}^4 f$), cyclic cubic $\mathbb{Q}(\cos(2\pi/7))$, **non-abelian cubic $\mathbb{Q}(\sqrt[3]{2})$**, and biquadratic $\mathbb{Q}(i, \sqrt{5})$.

### 3. Dedekind Ideal Robin Landscapes, Multi-Island Violation Archipelagos, & Class-Group Cayley Graphs (`Papers 21–25`)
*Even under GRH, classifying the finite exception sets and ideal-class geometry of Dedekind ideal analogues of Robin's inequality is a standalone problem in algebraic and analytic number theory.*
- **Gaussian Threshold `46800` & Two-Island Re-Entry in $\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$ ([`Papers 21–22`](research/publications/paper22_bsd_jet_gl3_dedekind_tfree/)):** Establishes $N(\mathfrak{a}) = 46800$ as the Gaussian-integer ($\mathbb{Z}[i]$) analogue of Robin's $5040$; classifies violation archipelagos across all **31 Heegner imaginary and real quadratic UFDs ($D \le 97$)** (up to 5 islands at $D = 97$); and discovers the **Bifurcated Two-Island Re-Entry Phenomenon** in $\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$, where Dedekind–Robin holds on $[e^{57.14}, e^{83.06}]$ before *failing again* on $[e^{87.42}, e^{126.15}] \approx [9.2 \times 10^{37}, 6.1 \times 10^{54}]$.
- **Gap-Free Bridges & $t$-Free Theorems to $\infty$ ([`Paper 22`](research/publications/paper22_bsd_jet_gl3_dedekind_tfree/)):** Proves 100% gap-free finite-height Dedekind–Robin on $46800 < N(\mathfrak{a}) \le 10^{1.373 \times 10^{12}}$ in $\mathbb{Z}[i]$ and $e^{126.15} < N(\mathfrak{a}) \le 10^{1.086 \times 10^{12}}$ in $\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$, plus unconditional **25-free** ($\mathbb{Z}[i]$) and **12-free** ($\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$) theorems to $\infty$. *(Downstream note: combining Paper 22's gap-free CA verification with Alpöge's Dirichlet GRH theorem eliminates the high-zero wall, offering a direct route to pinning the complete unconditional exception sets in $\mathbb{Z}[i]$ and $\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$ for all ideals.)*
- **Class-Group Cayley-Graph Shortest Paths, Cubic Escape, & Narrow Sign Deficits ([`Papers 23–25`](research/publications/paper25_2jet_locator_dh_closedform_narrow_cubic/)):** Proves universal degree-$n_K$ CA drift $c_{\mathrm{CA}}(K) = 2 - 2\sqrt{2}$, quadratic 2-torsion genus-trapping ($[\mathfrak{a}_\varepsilon] \in \mathrm{Cl}(K)[2]$), the exact **Finite Abelian Class-Group Cayley-Graph Shortest-Path Theorem** ($\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/4, V_4$), pure cubic $\mathbb{Q}(\sqrt[3]{7})$ ($h_K = 3$) norm-asymmetry escape from 2-torsion, and real-quadratic UFD narrow class-group sign deficits ($N(\varepsilon_K) = +1$).

### 4. Exact Operator Identities, Countermodel Rigidity, & Explicit-Formula Machinery (`Papers 18–27`, `Cycle 24`)
- **Path-Graph & Prime-Lattice Quantum-Graph Bounds ([`Papers 19–20`](research/publications/paper20_weil_sonin_spectral_geometry/)):** Exact operator norm $\|T_u\|_{\mathrm{op}} = 2\cos(\pi / (\lceil L/u \rceil + 1))$ for compactly restricted shifts and discontinuity cell-complex Schur weights cutting path-graph bounds by $19.9\%$–$41.8\%$ up to $x = 200$.
- **Krein–Pole Resolvent, Trichotomy, & Nonsingular Kernel Extraction ([`Papers 26–27`](research/publications/paper27_heat_mobius_beurling_phase_trichotomy/), `Cycle 24`):** Exact identity $-\Phi_x(0) = (2\langle b_x, A_x^{-1} b_x \rangle - 1)^{-1}$, the 3-regime Pole-Functional Trichotomy, and the **Universal Nonsingular Kernel-Extraction Identity** $A_{0,x}(A_x^{-1} b_x) = (1 - \alpha(x)) b_x$ locating 25-digit pole-free secular thresholds $1 < x_c(\mathbb{Q}) < x_c(\mathbb{Q}(i)) < x_c(\mathbb{Q}(\sqrt{5})) < x_c(\mathbb{Q}(\cos\frac{2\pi}{7}))$ using only SPD linear solves.
- **Davenport–Heilbronn (`T1`) $\times$ Beurling Primes (`T2`) Rigidity ([`Papers 25–27`](research/publications/paper26_euler_heat_double_obstruction_krein/), `Cycle 24`):** Closed-form DH defect law $\Delta_{\mathrm{mult}}(\kappa) = 1 + \kappa^2$, the `T1` $\times$ `T2` Double-Obstruction Theorem (neither Euler product alone nor functional equation alone suffices for Weil positivity), super-exponential convergence of the Beurling critical dilation boundary $1 - \alpha_c(13) = 3.89 \times 10^{-50}$, and the Rotating Hyperplane Dipolar Pinch Theorem.
- **Heat-Deformed Philip Hall Möbius Function & $r$-Jet Preconditioners ([`Papers 26–27`](research/publications/paper27_heat_mobius_beurling_phase_trichotomy/), `Cycle 24`):** Closed-form ordered-factorization inverse $\mu_t(m)$ for Gaussian heat weights $w_t(n) = \exp(\frac{t}{4}(\log n)^2)$, universal strictly negative prime-power polynomials $\mu_t(p^k)$ ($k = 1..4$), and unconditionally Rouché zero-free $r$-jet Euler-Heat preconditioners.
- **Explicit Multiplicative Number Theory ([`Paper 18`](research/publications/paper18_robin_height/)):** While classical RH supersedes Paper 18's unconditional $\mathbb{Q}$-Robin height ($n \le 10^{4.728 \times 10^{22}}$) and $44$-free corollaries as standalone bounds over $\mathbb{Q}$, its boundary-jump cancellation identity, second-order explicit-formula integration by parts (`IBP #2`), exact enumeration of all $50{,}852{,}490$ colossally abundant numbers with $x_1 \le 10^9$, and Lean-formalized 3-layer $t$-CA reduction ([`RobinKFree.lean`](research/LeanVerifier/LeanVerifier/RobinKFree.lean)) remain directly reusable for general $L$-functions where GRH is open.

### 5. AI-Assisted Proof Forensics & Lean 4 Red-Team Tooling
- **Lean 4 Soundness & Metaprogramming Scanners ([`research/audits/alpoge_2026/`](research/audits/alpoge_2026/)):** Standalone static closure and metaprogramming scanners (`redteam_alpoge_static_audit.py`, `redteam_alpoge_deep_meta.py`) built to audit massive Lean 4 proof trees for `sorryAx`, custom axioms, `@[implemented_by]`/`@[extern]`/`@[csimp]`, `native_decide`, opaque shadowing, and `CoreM` environment manipulation—applied across all `175,187` files (`17,374,215` LOC) of the public mirror `jsmorph/rh`.
- **Forensic Post-Mortem of Failed RH Proof Routes ([`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md), [`PAPER_AUDIT_2026.md`](research/publications/PAPER_AUDIT_2026.md), [`archive/`](research/publications/archive/)):** Detailed documentation of why early project phases (`Papers 1–17`, `Rounds 1–9`, `Cycles 1–226`) failed—covering `T1` Davenport–Heilbronn blindness in 1D heat/Calogero flows, Cauchy-vs-Stieltjes kernel sign bugs, `TRIVIAL-FORMAL` Lean specifications where conclusions entered as hypotheses, and vacuous numerical scripts—preserved as a benchmark and cautionary case study for automated mathematical reasoning.

---

## Manuscript Index (`research/publications/`)

| Package | Focus | Reproduction |
| :--- | :--- | :--- |
| [`paper18_robin_height/`](research/publications/paper18_robin_height/) | Explicit Robin height ($10^{4.728 \times 10^{22}}$), 44-free reduction, Nicolas, near-Robin, `IBP #2` | `python research/publications/paper18_robin_height/code/reproduce.py` (`11/11`) |
| [`paper19_weil_connes_step1/`](research/publications/paper19_weil_connes_step1/) | Canonical scale-free Weil operator $\mathcal{E}_0$, continuous Step 1 on $(1, 2]$, path-graph norm | `python research/publications/paper19_weil_connes_step1/code/reproduce.py` (`5/5`) |
| [`paper20_weil_sonin_spectral_geometry/`](research/publications/paper20_weil_sonin_spectral_geometry/) | Pontryagin $\Pi_1$ Sonin duality, continuous Step 1 on $(1, 5]$ & $(1, 7]$, quantum-graph interference | `python research/publications/paper20_weil_sonin_spectral_geometry/code/reproduce.py` (`9/9`) |
| [`paper21_universal_dedekind_gl2_weil_robin/`](research/publications/paper21_universal_dedekind_gl2_weil_robin/) | Conductor-universal $\mathrm{GL}(1)$, $\zeta_{\mathbb{Q}(\sqrt{5})}$ on $(1, 13]$, Two-Island Dedekind–Robin, $\mathrm{GL}(2)$ BSD crossing | `python research/publications/paper21_universal_dedekind_gl2_weil_robin/code/reproduce.py` (`6/6`) |
| [`paper22_bsd_jet_gl3_dedekind_tfree/`](research/publications/paper22_bsd_jet_gl3_dedekind_tfree/) | 5-rank BSD Jet-Sonin ($r=0..4$), 31-field UFD archipelago, gap-free & $t$-free Dedekind–Robin, $\mathrm{GL}(3)$ / RS | `python research/publications/paper22_bsd_jet_gl3_dedekind_tfree/code/reproduce.py` (`7/7`) |
| [`paper23_legendre_jet_gl5_cubic_dedekind/`](research/publications/paper23_legendre_jet_gl5_cubic_dedekind/) | Sherman–Morrison BSD extraction, 4-jet Legendre, $\mathrm{GL}(4)/\mathrm{GL}(5)$ $\operatorname{Sym}^m$ tower, cubic/biquadratic Dedekind | `python research/publications/paper23_legendre_jet_gl5_cubic_dedekind/code/reproduce.py` (`4/4`) |
| [`paper24_mestre_optimal_dh_euler_cayley_robin/`](research/publications/paper24_mestre_optimal_dh_euler_cayley_robin/) | Global optimality over Mestre–Odlyzko BSD bounds, composite DH obstruction, Class-Group Cayley-Graph Robin | `python research/publications/paper24_mestre_optimal_dh_euler_cayley_robin/code/reproduce.py` (`4/4`) |
| [`paper25_2jet_locator_dh_closedform_narrow_cubic/`](research/publications/paper25_2jet_locator_dh_closedform_narrow_cubic/) | $2 \times 2$ Legendre-jet invariance, eigenvalue-free $\gamma_1(E)$ locator, closed-form DH law, cubic & narrow escapes | `python research/publications/paper25_2jet_locator_dh_closedform_narrow_cubic/code/reproduce.py` (`4/4`) |
| [`paper26_euler_heat_double_obstruction_krein/`](research/publications/paper26_euler_heat_double_obstruction_krein/) | Euler-Heat preconditioner on $H_t(z)$, `T1` $\times$ `T2` double-obstruction theorem, Krein-pole resolvent | `python research/publications/paper26_euler_heat_double_obstruction_krein/code/reproduce.py` (`4/4`) |
| [`paper27_heat_mobius_beurling_phase_trichotomy/`](research/publications/paper27_heat_mobius_beurling_phase_trichotomy/) | Heat-deformed Philip Hall Möbius $\mu_t(m)$, Beurling phase boundary $\alpha_c(x) \to 1^-$, pole-functional trichotomy | `python research/publications/paper27_heat_mobius_beurling_phase_trichotomy/code/reproduce.py` (`4/4`) |
| [`archive/`](research/publications/archive/) | Memorial archive of superseded & retracted early drafts (`Papers 1–17`) with per-paper failure analysis | See [`archive/README.md`](research/publications/archive/README.md) |

---

## Reproducing Everything

### Prerequisites
- **Python 3.11+** with `mpmath`, `numpy`, `scipy`, `sympy`, and `python-flint`
- **Lean 4 (`v4.34.1`)** via [`elan`](https://github.com/leanprover/elan)

### Commands
```bash
# 1. Install Python dependencies
pip install mpmath numpy scipy sympy python-flint

# 2. Run all 296 Python certificates & red-team audits (exits non-zero on any failure, timeout, or vacuous script)
python research/verification/run_all_certificates.py

# 3. Build the Lean 4 formal library (3942 jobs, 0 errors, 0 sorry, standard axioms only)
cd research/LeanVerifier
lake exe cache get
lake build
```

---

## Repository Structure

```text
MathSolver/
├── README.md                 # Project overview & post-RH guide to reusable findings
├── leyman_summary.md         # Plain-language guide for general readers
├── STATUS.md                 # Audited single source of truth for all project claims
├── TOOLBOX.md                # Surviving verified theorems, identities, & spectral tools
├── PUBLISH_QUEUE.md          # Standalone frontier manuscripts & Cycle 15–24 discovery index
├── NEGATIVE_RESULTS.md       # Systematic catalog of failed RH attack vectors & why they broke
├── DEPENDENCIES.md           # Literature assumptions & circularity audit register
├── LICENSE                   # MIT License
└── research/
    ├── LeanVerifier/         # Main Lean 4 formal verification package (v4.34.1 + Mathlib)
    │   ├── SCOPE.md          # Exact audit of formal vs. informal vs. TRIVIAL-FORMAL modules
    │   └── LeanVerifier/     # RobinKFree.lean, WeilFormReduction.lean (61 thms), etc.
    ├── publications/         # Papers 18–27 (active standalone drafts) + archive/ (Papers 1–17)
    ├── verification/         # 296 self-checking Python interval/spectral certificates + quarantine/
    └── audits/alpoge_2026/   # Red-team static & metaprogramming scanners for Alpöge (2026)
```

---

## License

Released under the [MIT License](LICENSE). Historical logs from earlier research cycles remain in [`research/`](research/) for provenance; always consult [`STATUS.md`](STATUS.md) before citing any file in this repository.
