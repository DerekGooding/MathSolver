# Pontryagin $\Pi_1$ Sonin-Hyperplane Duality, Incommensurable Prime-Lattice Interference, and Birman–Schwinger / Schur–Cohn Stability for Restricted Weil Operators (Paper 20, draft)

**Status:** draft for expert review (`PROVED-INFORMAL` + Lean 4 formal supporting kernel in [`WeilFormReduction.lean`](../../LeanVerifier/LeanVerifier/WeilFormReduction.lean)). Not submitted and not externally reviewed.

- [`weil_sonin_spectral_geometry.tex`](weil_sonin_spectral_geometry.tex): LaTeX manuscript source (companion to Paper 19 [`paper19_weil_connes_step1/`](../paper19_weil_connes_step1/)).
- [`code/reproduce.py`](code/reproduce.py): one-command reproduction runner for all 9 Cycle 10–13 Weil/Sonin/Schur/Birman–Schwinger certificates (exits non-zero on any failure).

## What is claimed (unconditional, independent of RH/GRH)

| Theorem | Result | Classification | Verification |
|---|---|---|---|
| **Theorem 1** | Pontryagin $\Pi_1$ Sonin-hyperplane duality ($\alpha\to+\infty \implies \nu_0(x)$), 3-way interlacing $0<\lambda_0<\nu_0<\mu_1<\lambda_1<\nu_1<\mu_2$, infinite-dim Sonin gaps ($\ge 0.4642$ to $8.389\cdot 10^{-8}$), and prolate-cluster refutation of single-rank $O(1)$ stability ($W_{c^*}$ alignment $99.92\%\to 79.29\%$, crossover at $x=4$) | **New axiomatic / structural understanding** | `weil_pontryagin_sonin_duality_cert.py`, `weil_slepian_prolate_commutator_cert.py`, Lean 4 `pontryagin_sonin_hyperplane_positivity`, `pontryagin_coupling_sandwich`, `prolate_cluster_schur_separation` |
| **Theorem 2** | Cauchy Domain-Inclusion Sandwich Principle $Q_{W,x_2}(\iota g)\equiv Q_{W,x_1}(g)$ and unconditional continuous Connes Step 1 on **every real $x\in(1,5]$ for $\zeta(s)$** and **every real $x\in(1,7]$ for $L(s,\chi_{-4})$** | **New structural mechanism + continuum push** | `weil_continuous_prime2_interval_cert.py`, `weil_chi4_continuous_interval_cert.py`, Lean 4 `prime_shift_loewner_interval_bound`, `cauchy_compression_lower_bound` |
| **Theorem 3** | Cell-complex Schur interference cutting $S_{\mathrm{path}}(x)$ by $19.88\%$–$36.47\%$ ($25.17\times$ tail compression at $x=13$) and asymptotic quantum-graph scaling to $x=200$ ($\lambda_{\mathrm{PF}} = 1.123\sqrt{x} = 0.550 S_{\mathrm{path}}$, $41.8\%$ Schur gain) | **New structural norm theorem** | `weil_prime_quantum_graph_interference_cert.py`, `weil_prime_graph_asymptotic_cert.py`, Lean 4 `schur_symmetric_row_sum_bound` |
| **Theorem 4** | Krein $-\Phi_x(0) > 0$ margin, shifted Birman–Schwinger determinant factorization ($\le 5.4\cdot 10^{-19}$), local $p$-adic Euler-circle Toeplitz positivity, and Schur–Cohn contraction ($\chi_{-4}$ contracted $57/57$ to $x=60$ vs DH `T1` breach at $k=32$) | **New axiomatic / structural understanding** | `weil_birman_schwinger_krein_cert.py`, `weil_toeplitz_verblunsky_cert.py`, Lean 4 `krein_herglotz_pole_residue_threshold`, `verblunsky_schur_contraction_step` |

## Reproduce

```powershell
python research/publications/paper20_weil_sonin_spectral_geometry/code/reproduce.py
cd research/LeanVerifier; lake build
```

## Honest Scope & Post-RH Context

- Nothing in this paper assumes or proves RH/GRH ([`STATUS.md`](../../../STATUS.md)). Even with classical RH and Dirichlet GRH resolved externally (Alpöge, November 2026), finite-cutoff ground-state simplicity/parity, Sonin-hyperplane interlacing, Slepian commutator crossovers, and prime-lattice quantum-graph norm bounds remain standalone operator-theoretic results.
