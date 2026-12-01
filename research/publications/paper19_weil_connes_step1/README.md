# Canonical Scale-Free Decomposition and Unconditional Infinite-Dimensional Spectral Positivity for Restricted Weil Operators (Paper 19, draft)

**Status:** draft for expert review (`PROVED-INFORMAL` + Lean 4 formal supporting kernel in [`WeilFormReduction.lean`](../../LeanVerifier/LeanVerifier/WeilFormReduction.lean)). Not submitted and not externally reviewed.

- [`weil_connes_step1.pdf`](weil_connes_step1.pdf): compiled manuscript.
- [`weil_connes_step1.tex`](weil_connes_step1.tex): LaTeX source (compiled with Tectonic 0.17).
- [`code/reproduce.py`](code/reproduce.py): one-command reproduction runner (~5.5 minutes total; exits non-zero if any check fails).

## What is claimed (unconditional, independent of RH/GRH)

| Theorem | Result | Classification | Verification |
|---|---|---|---|
| **Theorem 1** | Closed-form infrared identity $\int_0^L (u^{-1}-\operatorname{csch}u)\,du + \log\tanh(L/2)=\log(L/2)$, canonical 4-term decomposition on $L^2([-1/2,1/2])$, and universal logarithmic Dirichlet operator $\mathcal{E}_0$ ($\lambda_0^{\mathrm{even}} \ge 0.92633$, $\lambda_0|_{c_0^\perp} \ge 2.598$, $\lambda_0^{\mathrm{odd}} \ge 2.1355$) giving analytic positivity on $x \in (1, 1.2374]$ | **New axiomatic / structural understanding** | `weil_continuous_interval_positivity_cert.py` (`[CONT_1]`, `[CONT_2]`) |
| **Theorem 2** | Unconditional continuous-interval positivity, simplicity, and evenness (Connes' Step 1 / Connes–van Suijlekom Thm. 6.1) across **every real $x \in (1, 2]$** ($\lambda_{\min}^{\mathrm{even}} \ge 5.9071\cdot 10^{-4}$, gap $\ge 0.36468$, $\lambda_{\min}^{\mathrm{odd}} \ge 0.095563$) | **New axiomatic / structural understanding + continuum push** | `weil_continuous_interval_positivity_cert.py` (`[CONT_3]`, `[CONT_4]`) & Lean 4 `loewner_c0_perp_interval_lower_bound` |
| **Theorem 3** | Path-Graph Shift Norm Theorem $\|T_u\|_{\mathrm{op}} = 2\cos(\pi/(\lceil L/u\rceil+1))$, 5th-order boundary cancellation, and infinite-dim Connes Step 1 for $\zeta(s)$ at $x\in\{2,3,4,5\}$ ($\ge 8.6915\cdot 10^{-18}$) and $L(s,\chi_{-4})$ at $x\in\{2,3,5,7\}$ ($\ge 1.9340\cdot 10^{-6}$) | **New structural norm theorem + boundary push** | `weil_infinite_dim_positivity_cert.py`, `weil_chi4_infinite_dim_cert.py`, Lean 4 `disjoint_shift_quadratic_bound`, `three_chain_shift_quadratic_bound` |
| **Theorem 4** | Beurling–Deny Morse index 1 ($\mu_0<0<\mu_1$), strict even-vs-odd parity dominance, Aronszajn–Krein secular reduction, and omitted-prime crossings $x_c(S)$ | **New axiomatic / structural understanding** | `weil_aronszajn_krein_secular_cert.py`, Lean 4 `aronszajn_krein_rank1_positivity`, `beurling_deny_even_strictly_dominates_odd` |

## Reproduce

```powershell
python research/publications/paper19_weil_connes_step1/code/reproduce.py
cd research/LeanVerifier; lake build
```

## Honest Scope & Post-RH Context

- Nothing in this paper assumes or proves RH/GRH ([`STATUS.md`](../../../STATUS.md)). Even after Alpöge's November 2026 formal proof of classical RH and Dirichlet GRH (which implies non-negativity $A_x \succeq 0$), **finite-window ground-state simplicity and evenness ("Connes' Step 1") do not follow from RH alone**, so the theorems here remain standalone spectral geometry results.
- Discrete integer grinding for $\zeta(s)$ is halted at $x = 5$ because $\lambda_0(A_x) \sim e^{-4\pi x}$ decays double-exponentially; see [`paper20_weil_sonin_spectral_geometry/`](../paper20_weil_sonin_spectral_geometry/) for the continuous $(1, 5]$ extension.
