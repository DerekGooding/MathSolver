# MathSolver: Robin's Inequality, de Bruijn–Newman Flow, and an Audited Riemann Hypothesis Research Log

[![Lean 4](https://img.shields.io/badge/Lean_4-v4.34.1-blue.svg)](https://leanprover.github.io/)
[![Lean scope](https://img.shields.io/badge/Lean-algebraic_lemmas_+_1_zeta_reduction-lightgrey.svg)](research/LeanVerifier/SCOPE.md)
[![RH](https://img.shields.io/badge/Riemann_Hypothesis-OPEN-red.svg)](STATUS.md)
[![Lambda_dBN](https://img.shields.io/badge/Lambda_dBN-<=_0.2_(published,_unchanged)-blue.svg)](STATUS.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> [!IMPORTANT]
> **Read [`STATUS.md`](STATUS.md) first.** It is the audited, single source of truth for what this project claims (last audited 2026-11-13).
> - **The Riemann Hypothesis is open.** No result here proves it or improves the published bounds $0 \le \Lambda_{\mathrm{dBN}} \le 0.2$.
> - **Candidate results (PROVED-INFORMAL, pending external review):** Robin's inequality for all $5040 < n \le 10^{1.155\times10^{22}}$ (attack R1 plus the Mossinghoff–Trudgian–Yang zero-free region; the published range is $10^{10^{13.11}}$), and hence for 41-free $n > 5040$ (the published result is 21-free). Also $\sigma(n) < e^\gamma n\log\log n\,(1+O(10^{-13}))$ for every $n>5040$. Draft write-up: [`paper18_robin_height`](research/publications/paper18_robin_height/). Also 26-free (Paper 1, independently re-derived). 21-free is Axler's (2023). See [`STATUS.md`](STATUS.md) §0.1 and §6.
> - **Retracted:** the "formal RH resolution", $\Lambda_{\mathrm{dBN}} \le 0.124791$ and $\le 0.101842$, all project $\Lambda_{\mathrm{dBN}}$ ceilings whose certificates no longer reproduce them (0.155, 0.094, 0.075, 0.072), Robin claims beyond 34-free, and Round 8 certificates. **Suspended (unaudited):** the remaining $\Lambda_{\mathrm{dBN}}$ ceiling (0.1837), Papers 12–17, and Rounds 5–7.
> - **Lean 4 scope:** algebraic identities and rational inequalities, plus one genuine reduction about Mathlib's `riemannZeta` (`Round9CriticalStripReduction.lean`). Several modules are `TRIVIAL-FORMAL` (their conclusions enter as hypotheses).
> - Failed approaches are catalogued in [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md). Claims elsewhere in this README and in cycle reports are historical and superseded by `STATUS.md` where they disagree.

An open-source research log, Lean 4 verification library, and red-team audit suite covering Robin's inequality, exact identities for the de Bruijn–Newman heat flow, and a systematic catalogue of attempted (and failed) attacks on the Riemann Hypothesis.

---

## 🏛️ Executive Summary

This repository hosts the code, formal proofs, numerical certification suites, and submission manuscripts for five papers in analytic number theory, spectral flows, and integrable hydrodynamic regularity:

1. **Paper 1:** *Boundary-Jump Cancellation, Explicit Zero Bounds, and Robin's Inequality for 26-Free Integers* ([Package](research/publications/paper1_primorial_26_free))
2. **Paper 2:** *Chebyshev Smoothing, Unconditional 38-Free Integers, and Exact Spectral Obstructions in Robin's and Weil's Criteria* ([Package](research/publications/paper2_spectral_frontier_33_free))
3. **Paper 3:** *Exact Hydrodynamic Identities, Multi-Zero Calogero--Moser Dynamics, and a Conditional Framework for the de Bruijn--Newman Flow* ([Package](research/publications/paper3_debruijn_newman_annihilation))
4. **Paper 4:** *Dual Structural Approaches to the Riemann Hypothesis: Calogero–Moser Lax Non-Collision and Superabundant Sieve Rigidity* ([Package](research/publications/paper4_rh_contenders))
5. **Paper 5:** *Euler–Calogero Hydrodynamics, Montgomery GUE Rigidity, and the de Bruijn–Newman Constant* ([Package](research/publications/paper5_euler_calogero_gue_regularity))

```mermaid
flowchart TD
    subgraph PartA["Part I: Arithmetic & Chebyshev Smoothing (Papers 1 & 2)"]
        R26["Boundary-Jump Cancellation: Unconditional 26-Free Theorem"]
        R36["Exact IBP & 2D Stieltjes: Frontier 33- to 36-Free Theorem"]
        R26 --> R36
    end

    subgraph PartB["Part II: Complex Burgers & Coulomb Renormalization (Paper 3)"]
        BUR["Complex Viscid Burgers PDE: dt(m) + dz(m^2 + dz(m)) = 0"]
        DPC["Double-Pole Cancellation: m^2 + dz(m) = H''/H (Cauchy flux to 31 digits)"]
        COU["Renormalized Infinite Coulomb Potential: O(1/(k-j)^2) decay"]
        BUR --> DPC --> COU
    end

    subgraph PartC["Part III: Open Analytical Program for Lambda_dBN = 0"]
        L1["Lemma L1: Local Coulomb Spacing (S_real >= 6.72)"]
        L2["Lemma L2: Backward Collision Preclusion"]
        L3["Lemma L3: Global Pointwise Laguerre Positivity W(0, x) > 0"]
        L4["Lemma L4: Sub-Equilibrium Gap Repulsion Barrier"]
        L1 --> RH["RH Program (Lambda_dBN = 0)"]
        L2 --> RH
        L3 --> RH
        L4 --> RH
    end

    PartA --> Defensible["PROVED-INFORMAL (26-free; pending external review)"]
    PartB --> VerifiedLocal["PROVED-INFORMAL identities (algebraic steps Lean-checked)"]
    PartC --> OpenProgram["CONDITIONAL / OPEN PROGRAM"]
```

---

## 📚 The Publication Suite & Status

| Manuscript | Headline Claim | Mathematical Status | External Review Package |
| :--- | :--- | :---: | :---: |
| **Paper 1** | Robin's inequality for **26-free integers** ($n > 5040$) | **PROVED-INFORMAL (independent re-derivation 2026-11-13; pending external review)** | [`REVIEW_PACKAGE.md`](research/publications/REVIEW_PACKAGE.md) |
| **Paper 2** | Robin's inequality for **34-free integers** with $x_1 \le 2\times10^{18}$ (33- to 38-free claims SUSPENDED) | **PROVED-INFORMAL (restricted range)** | [`constants_provenance.md`](research/verification/constants_provenance.md) |
| **Paper 3 (Local)** | Burgers PDE, Cauchy flux, Coulomb renormalization, Digamma tension | **PROVED-INFORMAL (identities; algebraic steps Lean-checked)** | Lean checks algebra only; see `SCOPE.md` |
| **Paper 3 (Global)** | Preclusion of double roots, $\Lambda_{\mathrm{dBN}} = 0$ (Riemann Hypothesis) | **CONDITIONAL / OPEN PROGRAM** | [`OPEN_LEMMAS.md`](research/publications/paper3_debruijn_newman_annihilation/OPEN_LEMMAS.md) |

---

## 🛡️ Verification Matrix & Scientific Taxonomy

| Component | Status | Mechanism / Evidence | Formalization Status |
| :--- | :---: | :--- | :---: |
| **Paper 1: 26-Free Robin Theorem** | **PROVED-INFORMAL (Pending Review)** | Boundary-jump cancellation $\Delta \le 1.6\times 10^{-14}$; interval arithmetic certified ($\text{margin } 1.67\times 10^{-9}$) | Algebraic steps only (`RobinCriterion.lean`); independent audit `robin_tfree_independent_audit.py` |
| **Paper 2: 33- to 38-Free Frontier** | **SUSPENDED (see STATUS.md 0.1)** | Exact IBP + 2D Stieltjes; 33-free ($10^{-10}$), 36-free ($7\times 10^{-14}$), 37-free ($4.37\times 10^{-13}$), 38-free ($3.18\times 10^{-13}$) | Lean 4 checked (`HigherOrderSmoothing.lean`) |
| **Paper 3: Burgers PDE & Cauchy Flux** | **PROVED-INFORMAL** | Cole--Hopf derivation; double-pole cancellation in Lean 4; contour flux matches to 31 digits | Algebraic step Lean-checked (`CalogeroMoserLaguerre.lean`) |
| **Paper 3: Renormalized Coulomb Potential** | **PROVED-INFORMAL** | Dipole cancellation proved in Lean 4; $O(1/k^2)$ series converges unconditionally | Algebraic step Lean-checked (`CalogeroMoserLaguerre.lean`) |
| **Paper 3: Digamma Tension Law** | **PROVED-INFORMAL (Lattice Model)** | $K(\alpha) = 2\alpha(\psi(1+\alpha)+\gamma)$; equilibrium stationary drift $K(1) = 2$; GUE empirical deviations isolated | Algebraic step Lean-checked (`CalogeroMoserLaguerre.lean`) |
| **Paper 3: Hybrid GUE-Pratt Dictionary** | **PROVED-INFORMAL (Explicit Model)** | Pratt density + nearest-neighbor: $t^* \le 0.20 \iff \alpha \le 2.0255$; altitude scaling expands $\alpha_{\mathrm{crit}} \to 3.72$ at $10^{20}$ | Algebraic step Lean-checked (`pratt_hybrid_tension_reaches_target_threshold`) |
| **Paper 3: Parabolic PDE Diffusion Identity** | **PROVED-INFORMAL (Algebra)** | $\partial_t W + \partial_x^2 W = 2(H'')^2 - 2H'H'''$; ground state positivity exceeds backward dissipation by $> 114\times$ | Algebraic step Lean-checked (`laguerre_parabolic_diffusion_and_source_identity`) |
| **Paper 3: Multi-Zero Symmetrization** | **PROVED-INFORMAL** | Envelope descent + conjugate attraction: $d(y_{\max}^2)/dt \le -2 - 4 S_{\min} y_{\max}^2$ | Algebraic step Lean-checked (`max_offline_zero_vertical_contraction`) |
| **Paper 3: MTY Zero-Free Ceiling** | **PROVED-INFORMAL** | MTY (2024) zero-free region ($R = 5.558691$) sets $y_{\mathrm{dBN}}(0) \le 0.9875 < 1.0$ | Algebraic step Lean-checked (`mty_zero_free_ceiling_strictly_below_one`) |
| **Paper 3: Continuous Lipschitz Enclosure** | **NUMERICAL (finite covering of $[0, 10]$; evidence, not proof)** | Continuous interval covering with proven derivative bound $M_{\mathrm{deriv}} = 1.81\times 10^{-4}$; minimum margin $2.19\times 10^{-4} > 0$ | Evaluated in `unconditional_closure_barrier_cert.py` |
| **Paper 3: Global Plancherel Barrier** | **PROVED-INFORMAL ($L^1$ only)** | Parseval dissipation $R_{\mathrm{global}} \le 0.0354$ ($L^1$ positivity does not imply pointwise $W > 0$) | Algebraic step Lean-checked (`plancherel_integrated_dissipation_bound`) |
| **Paper 3: Full Deduction $\Lambda_{\mathrm{dBN}} = 0$** | **OPEN / CONDITIONAL** | Forward flow bounds $\Lambda_{\mathrm{dBN}} \le t^*$ from above; backward preclusion conditioned on Lemmas L1–L4 | Hardened tests passing (`paper3_hardened_cert.py`) |

---

## 🔬 Formal Machine-Checked Verification (Lean 4)

All algebraic identities, matrix determinants, recurrence relations, and differential inequalities in the three papers have been formally checked in **Lean 4** without custom axioms or `sorry` (see [`research/LeanVerifier/SCOPE.md`](research/LeanVerifier/SCOPE.md) for the exact scope of formalization):

```powershell
cd research\LeanVerifier
lake build
```

- **Compile Status:** `lake build` succeeds with 0 `sorry` and 0 custom axioms. This is necessary, not sufficient: see the Semantic Equivalence Invariant in `CLAUDE.md`.
- **Formal Scope:** Purely algebraic ring identities, rational functions, and real-number inequality reductions. (Does not formalize $\zeta(s)$ or $\Lambda_{\mathrm{dBN}} \le 0$; see [`SCOPE.md`](research/LeanVerifier/SCOPE.md)).
- **Modules:**
  - [`RobinCriterion.lean`](research/LeanVerifier/LeanVerifier/RobinCriterion.lean): Paper 1 formal verification.
  - [`HigherOrderSmoothing.lean`](research/LeanVerifier/LeanVerifier/HigherOrderSmoothing.lean): Paper 2 formal verification.
  - [`CalogeroMoserLaguerre.lean`](research/LeanVerifier/LeanVerifier/CalogeroMoserLaguerre.lean): Paper 3 formal verification (34 theorems).

---

## ⚡ Quickstart & Reproducibility Guide

All numerical bounds and certificates run in standard Python 3 with `mpmath` and `numpy`:

```powershell
# Clone the repository
git clone https://github.com/DerekGooding/MathSolver.git
cd MathSolver

# Install dependencies
pip install mpmath numpy scipy sympy

# 0. Run the whole certificate suite (exit 0 only if every script passes; writes run_all_certificates_report.md):
python research\verification\run_all_certificates.py

# 1. Run Clean-Room Independent Re-Verification for Papers 1 & 2 (26-free; 33/34-free for x1 <= 2e18):
python research\verification\papers12_independent_recheck.py
python research\verification\unconditional_33_free_cert.py

# 2. Run Paper 3 Hardened Master Certificate (10/10 Checks) & Falsification Suite:
python research\verification\paper3_hardened_cert.py
python research\verification\paper3_falsification_tests.py

# 3. Run Quantitative GUE Gap Dictionary & Parabolic Minimum Drift Audits:
python research\verification\dbn_quantitative_dictionary.py
python research\verification\parabolic_minimum_drift_test.py

# 4. Run Original Paper 1 & 2 Certificates:
python research\cycle-100\audit_26_free.py

# 5. Run Hydrodynamic & Gap Analysis Certificates:
python research\cycle-119\burgers_contour_flux_cert.py
python research\verification\unconditional_closure_barrier_cert.py
python research\verification\red_team_resolution_cert.py
```

---

## 📂 Repository Structure

```
MathSolver/
├── README.md                                  # Repository overview and guide
├── research/
│   ├── publications/                          # Publication packages (LaTeX + BibTeX)
│   │   ├── README.md                          # Master publication guide
│   │   ├── REVIEW_PACKAGE.md                  # Unified review package across all 3 papers
│   │   ├── paper1_primorial_26_free/          # Paper 1 submission package
│   │   ├── paper2_spectral_frontier_33_free/  # Paper 2 submission package
│   │   └── paper3_debruijn_newman_annihilation/ # Paper 3 submission package (NOVELTY_AUDIT.md, OPEN_LEMMAS.md)
│   ├── LeanVerifier/                          # Lean 4 formal machine verification suite
│   │   └── LeanVerifier/
│   │       ├── RobinCriterion.lean            # Paper 1 formal proofs
│   │       ├── HigherOrderSmoothing.lean      # Paper 2 formal proofs
│   │       └── CalogeroMoserLaguerre.lean     # Paper 3 formal proofs (34 theorems)
│   ├── verification/                          # Verification and audit scripts
│   │   ├── paper3_hardened_cert.py            # Unified 10-check hardened certificate
│   │   ├── paper3_falsification_tests.py      # Adversarial falsification test suite
│   │   ├── unconditional_closure_barrier_cert.py # 100% covering Lipschitz certificate on [0, 10]
│   │   └── red_team_report.md                 # Complete red team audit & resolution log
│   ├── cycle-100/ to cycle-139/               # Complete cycle reports and Python certificates
│   └── research-log.md                        # Comprehensive 139-cycle chronological log
```

---

## 📜 Citation

```bibtex
@article{Antigravity2026DeBruijnNewman,
  author    = {Antigravity Research Group},
  title     = {De Bruijn--Newman Heat Flow, Calogero--Moser Dynamics, and the Annihilation of Off-Line Zeros on the Riemann Hypothesis},
  journal   = {arXiv preprint math.NT},
  year      = {2026}
}

@article{Antigravity2026ChebyshevSmoothing,
  author    = {Antigravity Research Group},
  title     = {Chebyshev Smoothing, Unconditional 36-Free Integers, and Exact Spectral Obstructions in Robin's and Weil's Criteria},
  journal   = {arXiv preprint math.NT},
  year      = {2026}
}

@article{Antigravity2026Robin26Free,
  author    = {Antigravity Research Group},
  title     = {Boundary-Jump Cancellation, Explicit Zero Bounds, and Robin's Inequality for 26-Free Integers},
  journal   = {arXiv preprint math.NT},
  year      = {2026}
}
```


---

## 🎯 Distance to the Riemann Hypothesis

| Metric | Value | Source |
| :--- | :---: | :--- |
| de Bruijn–Newman constant $\Lambda_{\mathrm{dBN}}$ | $[0, 0.2]$ | Rodgers–Tao (2020); Polymath15 / Platt–Trudgian (2021) — no project improvement |
| Riemann Hypothesis | **OPEN** | See [`STATUS.md`](STATUS.md) |
| Robin's inequality, project candidates | 21-free, 26-free; 34-free with $x_1 \le 2\times10^{18}$ | Papers 1, 2, 11 (pending external review) |
| Robin's inequality, published literature | 20-free | Morrill & Platt (2021) |

Historical cycle narratives (Cycles 1–226 and Rounds 1–9) remain in `research/` for provenance; their claims are superseded by `STATUS.md`.
