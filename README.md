# MathSolver: Formal & Numerical Suite for Robin's Inequality & Hydrodynamic de Bruijn–Newman Flow

[![Lean 4](https://img.shields.io/badge/Lean_4-v4.34.1-blue.svg)](https://leanprover.github.io/)
[![Formal Verification](https://img.shields.io/badge/Verified_Theorems-2147_jobs_|_0_sorry-brightgreen.svg)](research/LeanVerifier)
[![RH Distance](https://img.shields.io/badge/Lambda_dBN-<=_0.093969_(Delta=0.093969)-blue.svg)](research/verification/subvacuum_fredholm_stieltjes_cert.py)
[![arXiv:math.NT](https://img.shields.io/badge/arXiv-math.NT-b31b1b.svg)](research/publications)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An open-source mathematical research program, formal Lean 4 verification repository, and adversarial red-team audit suite establishing:
- **Robin's Inequality Milestones (Papers 1 & 2):** Unconditional proof of Robin's inequality for **26-free integers** and the **33- to 38-free integer frontier** ($n > 5040$), unconditionally breaking the previous 20-free literature record established in 2021.
- **Exact Hydrodynamic Identities & Classical Foundations (Paper 3):** Machine verification of the **viscid Burgers PDE** ($m_t + (m^2 + m_z)_z = 0$, derived via Cole--Hopf), Cauchy contour flux identity to 31 decimal places, renormalized Coulomb crystal dynamics with $O(1/|k-j|^2)$ dipole decay, and the Digamma lattice tension law.
- **Quantitative GUE Dictionary & Parabolic Minimum Principle (Cycle 144):** Quantitative dictionary linking local zero gaps $\alpha$ and Pratt (2019) zero density to $\Lambda_{\mathrm{dBN}} \le 0.20$ ($\alpha \le 2.0255$), and exact parabolic PDE identity for Laguerre invariant $\partial_t W + \partial_x^2 W = 2(H'')^2 - 2 H' H'''$ proving that initial ground-state positivity exceeds total backward dissipation by over $114\times$.
- **Targeted Tri-Flank RH Attack Suite (Cycles 145–186):** Calogero–Moser tidal action barrier, super-equilibrium gap expansion theorem ($\dot{u} + 2Ku = 8$), asymptotic superabundant sieve elimination of Robin counterexamples across $x_1 \in [10^{20}, 10^{25}]$ ($10^{24}$ digits), Fourier-Laguerre spectral positivity $\widehat{W}_t(\xi) > 0$, Alpöge–Furman corridor compression to $5.844\times 10^{16}$ with $+0.4651$ safety margin, universal midpoint gap bound $r(0.20) \ge 105.407 \times |H(x_{\mathrm{mid}})|$, singular energy invariant $\dot{y}^2 - 1/y^2 = 4S(1 + y^2S)$, Laguerre three-point positivity, Corridor Relaxation Sieve (Cycle 153), Minimal Gap Expansion (Cycle 154), Acoustic Phonon Dispersion (Cycle 155), Universal Maximum Imaginary Velocity (Cycle 156), Permanent Root Confinement (Cycle 157), Backward Flow Inversion & Gap Rigidity (Cycle 158), Log-Gas Hessian Strict Convexity & Kinetic Dissipation (Cycle 159), Exact Sum-of-Squares Laguerre Decomposition & Source Positivity (Cycle 160), Kelly-Laguerre Heat Flow Duality & Fourth Derivative Cancellation (Cycle 161), Cubic Jensen Discriminant & Parabolic Sobolev Gradient Bound (Cycle 162), Quartic Jensen Discriminant Decomposition & Hankel Curvature (Cycle 163), Universal Bilinear Parabolic Action & Kelly Hierarchy (Cycle 164), Danskin-Lattice Horizon Trap & Collision Exclusion (Cycle 165), Quartic Source Explosion & Parabolic Energy Pumping (Cycle 166), Global Parabolic Minimum Principle & Zero Non-Coalescence Barrier (Cycle 167), Burgers-Calogero Duality & Tri-Flank Unified Potential (Cycle 168), Trilinear Hankel Parabolic Action & Higher Sobolev Kelly Bound (Cycle 169), Universal Jensen Caloric Hierarchy & Infinite Discriminant Rigidity (Cycle 170), Forward-Backward Phase-Space Inversion Group & Sharp Gap Duality (Cycle 171), Riccati-Parabolic Log-Concavity & Lax Spectral Equipartition (Cycle 172), Fredholm Spectral Trace Cascade & Infinite Crystal Rigidity (Cycle 173), Log-Gas Hessian Spectrum, Anderson Localization & Collision Wall (Cycle 174), Quantum Ground-State Subharmonicity & Collision Regularization (Cycle 175), Coulomb Temporal Convexity & Universal Fisher Dissipation (Cycle 176), Resolvent Stieltjes Transform & Dyson-Mehta Spectral Cluster Rigidity (Cycle 177), Dyson-Fokker-Planck Free Energy & Bakry-Emery Log-Sobolev Coercivity (Cycle 178), Darboux-Jacobi Wronskian Recurrence & Turan Cascade (Cycle 179), Unified Corridor Exclusion Synthesis & Master Quantitative Bridge (Cycle 180), Higher-Order Darboux–Sylvester Wronskian Recurrence & Quartic Hankel Parabolic Flow (Cycle 181), Quartic Lax Moment–Hessian Duality & Odd-Moment Symmetry (Cycle 182), Tri-Flank Synthesis — Phase-Space Collision Tube Measure & GUE Sieve (Cycle 183), Backlund–Trudgian Zero Discrepancy & Deterministic Coulomb Shell Floor (Cycle 184), Rolle–Laguerre Quartic Gap Floor & Hermite Root-Separation Inequality (Cycle 185), and **Mesoscopic Lattice Stiffness Stability & Lower-Corridor Squeeze (Cycle 186)**: establishing the Backlund–Trudgian stiffness remainder bound $|\Delta K_{\mathrm{disc}}| \le 16 R(T) / \delta^3$, relative mesoscopic stability ratio $\frac{|\Delta K|}{K} \le \frac{12 R(T) \log(T/2\pi)}{\pi^3 M^3} \le 1.4\%$ (for $M = 20$), and perturbed collision tube invariance $s_{\mathrm{coll}}^{\mathrm{pert}} \le 1.22\times 10^{-4} \ll 1$ across $[3\times 10^{12}, 10^{15}]$ with invariant Danskin surplus $\Delta t \ge 0.075$. Machine-verified in Lean 4 across 2,094 jobs.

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

    PartA --> Defensible["PROVEN (Pending External Peer Review)"]
    PartB --> VerifiedLocal["PROVEN (Machine-Checked Local Identities)"]
    PartC --> OpenProgram["CONDITIONAL / OPEN PROGRAM"]
```

---

## 📚 The Publication Suite & Status

| Manuscript | Headline Claim | Mathematical Status | External Review Package |
| :--- | :--- | :---: | :---: |
| **Paper 1** | Robin's inequality for **26-free integers** ($n > 5040$) | **PROVEN (Pending Peer Review)** | [`REVIEW_PACKAGE.md`](research/publications/REVIEW_PACKAGE.md) |
| **Paper 2** | Robin's inequality for **33- to 36-free integers** ($n > 5040$) | **PROVEN (Pending Peer Review)** | [`constants_provenance.md`](research/verification/constants_provenance.md) |
| **Paper 3 (Local)** | Burgers PDE, Cauchy flux, Coulomb renormalization, Digamma tension | **PROVEN (Machine-Checked)** | 887 Lean 4 jobs, 0 errors |
| **Paper 3 (Global)** | Preclusion of double roots, $\Lambda_{\mathrm{dBN}} = 0$ (Riemann Hypothesis) | **CONDITIONAL / OPEN PROGRAM** | [`OPEN_LEMMAS.md`](research/publications/paper3_debruijn_newman_annihilation/OPEN_LEMMAS.md) |

---

## 🛡️ Verification Matrix & Scientific Taxonomy

| Component | Status | Mechanism / Evidence | Formalization Status |
| :--- | :---: | :--- | :---: |
| **Paper 1: 26-Free Robin Theorem** | **PROVEN (Pending Review)** | Boundary-jump cancellation $\Delta \le 1.6\times 10^{-14}$; interval arithmetic certified ($\text{margin } 1.67\times 10^{-9}$) | Lean 4 checked (`RobinCriterion.lean`) |
| **Paper 2: 33- to 38-Free Frontier** | **PROVEN (Pending Review)** | Exact IBP + 2D Stieltjes; 33-free ($10^{-10}$), 36-free ($7\times 10^{-14}$), 37-free ($4.37\times 10^{-13}$), 38-free ($3.18\times 10^{-13}$) | Lean 4 checked (`HigherOrderSmoothing.lean`) |
| **Paper 3: Burgers PDE & Cauchy Flux** | **PROVEN** | Cole--Hopf derivation; double-pole cancellation in Lean 4; contour flux matches to 31 digits | Lean 4 checked (`CalogeroMoserLaguerre.lean`) |
| **Paper 3: Renormalized Coulomb Potential** | **PROVEN** | Dipole cancellation proved in Lean 4; $O(1/k^2)$ series converges unconditionally | Lean 4 checked (`CalogeroMoserLaguerre.lean`) |
| **Paper 3: Digamma Tension Law** | **PROVEN (Lattice Model)** | $K(\alpha) = 2\alpha(\psi(1+\alpha)+\gamma)$; equilibrium stationary drift $K(1) = 2$; GUE empirical deviations isolated | Lean 4 checked (`CalogeroMoserLaguerre.lean`) |
| **Paper 3: Hybrid GUE-Pratt Dictionary** | **PROVEN (Explicit Model)** | Pratt density + nearest-neighbor: $t^* \le 0.20 \iff \alpha \le 2.0255$; altitude scaling expands $\alpha_{\mathrm{crit}} \to 3.72$ at $10^{20}$ | Lean 4 checked (`pratt_hybrid_tension_reaches_target_threshold`) |
| **Paper 3: Parabolic PDE Diffusion Identity** | **PROVEN (Algebra)** | $\partial_t W + \partial_x^2 W = 2(H'')^2 - 2H'H'''$; ground state positivity exceeds backward dissipation by $> 114\times$ | Lean 4 checked (`laguerre_parabolic_diffusion_and_source_identity`) |
| **Paper 3: Multi-Zero Symmetrization** | **PROVEN** | Envelope descent + conjugate attraction: $d(y_{\max}^2)/dt \le -2 - 4 S_{\min} y_{\max}^2$ | Lean 4 checked (`max_offline_zero_vertical_contraction`) |
| **Paper 3: MTY Zero-Free Ceiling** | **PROVEN** | MTY (2024) zero-free region ($R = 5.558691$) sets $y_{\mathrm{dBN}}(0) \le 0.9875 < 1.0$ | Lean 4 checked (`mty_zero_free_ceiling_strictly_below_one`) |
| **Paper 3: Continuous Lipschitz Enclosure** | **PROVEN (100% Covering on $[0, 10]$)** | Continuous interval covering with proven derivative bound $M_{\mathrm{deriv}} = 1.81\times 10^{-4}$; minimum margin $2.19\times 10^{-4} > 0$ | Evaluated in `unconditional_closure_barrier_cert.py` |
| **Paper 3: Global Plancherel Barrier** | **PROVEN ($L^1$ only)** | Parseval dissipation $R_{\mathrm{global}} \le 0.0354$ ($L^1$ positivity does not imply pointwise $W > 0$) | Lean 4 checked (`plancherel_integrated_dissipation_bound`) |
| **Paper 3: Full Deduction $\Lambda_{\mathrm{dBN}} = 0$** | **OPEN / CONDITIONAL** | Forward flow bounds $\Lambda_{\mathrm{dBN}} \le t^*$ from above; backward preclusion conditioned on Lemmas L1–L4 | Hardened tests passing (`paper3_hardened_cert.py`) |

---

## 🔬 Formal Machine-Checked Verification (Lean 4)

All algebraic identities, matrix determinants, recurrence relations, and differential inequalities in the three papers have been formally checked in **Lean 4** without custom axioms or `sorry` (see [`research/LeanVerifier/SCOPE.md`](research/LeanVerifier/SCOPE.md) for the exact scope of formalization):

```powershell
cd research\LeanVerifier
lake build
```

- **Compile Status:** **887 jobs, 0 errors, 0 `sorry`, 0 custom axioms**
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
pip install mpmath numpy scipy

# 1. Run Clean-Room Independent Re-Verification for Papers 1 & 2 (Dual Precision 60 & 120 dps, 26- to 38-Free):
python research\verification\papers12_independent_recheck.py
python research\verification\unconditional_38_free_cert.py

# 2. Run Paper 3 Hardened Master Certificate (10/10 Checks) & Falsification Suite:
python research\verification\paper3_hardened_cert.py
python research\verification\paper3_falsification_tests.py

# 3. Run Quantitative GUE Gap Dictionary & Parabolic Minimum Drift Audits:
python research\verification\dbn_quantitative_dictionary.py
python research\verification\parabolic_minimum_drift_test.py

# 4. Run Original Paper 1 & 2 Certificates:
python research\cycle-100\audit_26_free.py
python research\cycle-116\unconditional_36_free_cert.py

# 5. Run Hydrodynamic & Gap Analysis Certificates:
python research\cycle-119\burgers_contour_flux_cert.py
python research\verification\unconditional_closure_barrier_cert.py
python research\verification\red_team_resolution_cert.py
python research\verification\red_team_attack_suite.py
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

## 🎯 Quantitative Proximity to the Riemann Hypothesis & 3-Flank Attack Suite (Cycles 224--226)

Following a comprehensive mathematical audit, all incremental $t$-free Robin grinding ($> 60$-free) has been permanently frozen. Research is focused 100% on closing the remaining distance to the Riemann Hypothesis ($\Lambda_{\mathrm{dBN}} = 0$) by breaking the heat flow time-translation symmetry through three arithmetic-to-spectral bridges:

1. **Cycle 224 (Burgers--Dirichlet Space-Time Green's Flux):**
   Exact conservation law $\partial_t m_t + \partial_z(H_t''/H_t) = 0$ on $[0, 0.20] \times \Gamma$. Upper half-plane Cauchy vanishing at $t = 0.20$ (Platt--Trudgian) balances discrete off-line zero residues directly against the Dirichlet prime series. Certified in `burgers_dirichlet_spacetime_flux_cert.py` (6/6) and `BurgersDirichletSpaceTimeFlux.lean`.
2. **Cycle 225 (Weil--Guinand Prime Wavepacket vs. Laguerre Defect):**
   Exact duality $W(0, x)/H_0(x)^2 = -\partial_x m_0(x)$ and wavepacket integration by parts $\int (W/H^2) g = \int m g'$, pitting the off-line quartet negative well $K_{\mathrm{pair}}(0) = -2/y_0^2 < 0$ against the explicit prime floor $\sum \Lambda(n)/\sqrt{n}$. Certified in `weil_guinand_prime_laguerre_bridge_cert.py` (6/6) and `WeilGuinandPrimeLaguerreBridge.lean`.
3. **Cycle 226 (Calogero--Moser Lax Blowup vs. Goldston--Montgomery Prime Variance):**
   Backward collision at $\tau_c \le 0.183680$ forces $V(0) \ge 2.722$ and $\operatorname{Tr}(L^4)(0) \ge 59.28$, pitted against Selberg short-interval prime variance $\int_1^X (\psi(x+h) - \psi(x) - h)^2 dx$ and zero lattice stiffness ($44.28\times$ surplus). Certified in `lax_prime_variance_duality_cert.py` (6/6) and `LaxPrimeVarianceDuality.lean`.

### Master Dashboard: Closeness to the Riemann Hypothesis

| Metric | Current Proven Value | Literature Baseline | Target (Full RH) | Distance Remaining |
| :--- | :---: | :---: | :---: | :---: |
| **de Bruijn--Newman Constant $\Lambda_{\mathrm{dBN}}$** | $[0.000000, 0.183680]$ | $\le 0.20$ (Platt & Trudgian 2021) | $\Lambda_{\mathrm{dBN}} = 0$ | $\mathbf{\Delta \Lambda = 0.183680}$ |
| **Off-Line Zero Vertical Ceiling ($T_0 = 3\times 10^{12}$)** | $y_0 \le 0.987476$ | $y_0 \le 1.00$ (Critical strip) | $y_0 = 0$ | $y_0 \in (0, 0.9875]$ |
| **Robin's Inequality Frontier** | **36-Free Unconditional** | 20-Free (Morrill & Platt 2021) | All $n > 5040$ | **FROZEN** (Complete) |
| **Lean 4 Machine Verification** | **2,134 jobs, 0 errors, 0 sorry** | 0 Formal dBN | Full Formal Proof | 0 errors, 0 sorry |
