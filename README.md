# MathSolver: Robin's Inequality, de Bruijn–Newman Flow, and an Audited Riemann Hypothesis Research Log

[![Lean 4](https://img.shields.io/badge/Lean_4-v4.34.1-blue.svg)](https://leanprover.github.io/)
[![Lean scope](https://img.shields.io/badge/Lean-algebraic_lemmas_+_1_zeta_reduction-lightgrey.svg)](research/LeanVerifier/SCOPE.md)
[![RH](https://img.shields.io/badge/Riemann_Hypothesis-OPEN-red.svg)](STATUS.md)
[![Lambda_dBN](https://img.shields.io/badge/Lambda_dBN-<=_0.2_(published,_unchanged)-blue.svg)](STATUS.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> [!IMPORTANT]
> **Read [`STATUS.md`](STATUS.md) first.** It is the audited, single source of truth for what this project claims (last audited 2026-11-13).
> - **The Riemann Hypothesis is open.** No result here proves it or improves the published bounds $0 \le \Lambda_{\mathrm{dBN}} \le 0.2$.
> - **Candidate results (PROVED-INFORMAL, pending external review):** Robin's inequality for all $5040 < n \le 10^{4.728\times10^{22}}$ (attack R1 with second-order IBP plus the Mossinghoff–Trudgian–Yang zero-free region; the published range is $10^{10^{13.11}}$), and hence for **44-free** $n > 5040$ (via Cycle 6 three-layer $t$-CA extremal reduction R2 + BKLNW 2021; 42-free via Solé–Planat; the published result is 21-free). Also $\sigma(n) < e^\gamma n\log\log n\,(1+O(10^{-14}))$ for every $n>5040$, Nicolas' inequality to $p_k \le 7.7645\cdot10^{23}$, and unconditional infinite-dimensional Weil positivity, ground-state simplicity, and evenness (Connes' Step 1 / Connes–van Suijlekom Thm. 6.1) on $L^2([-\frac{\log x}{2},\frac{\log x}{2}])$ for $\zeta(s)$ across **every real $x \in (1, 2]$** (`weil_continuous_interval_positivity_cert.py`) and at $x = 3, 4, 5$ (`weil_infinite_dim_positivity_cert.py`), plus $L(s, \chi_{-4})$ at $x = 2, 3, 5, 7$ (`weil_chi4_infinite_dim_cert.py`). Draft write-up: [`paper18_robin_height`](research/publications/paper18_robin_height/). Also 26-free (Paper 1, independently re-derived). 21-free is Axler's (2023). See [`STATUS.md`](STATUS.md) §0.1 and §6.
> - **Retracted:** the "formal RH resolution", $\Lambda_{\mathrm{dBN}} \le 0.124791$ and $\le 0.101842$, all project $\Lambda_{\mathrm{dBN}}$ ceilings whose certificates no longer reproduce them (0.155, 0.094, 0.075, 0.072), Robin claims beyond 34-free in Papers 2–11, Round 8 certificates, and **Papers 12–17** (audited 2026-11-16; see [`PAPER_AUDIT_2026.md`](research/publications/PAPER_AUDIT_2026.md)). **Suspended (unaudited):** the remaining $\Lambda_{\mathrm{dBN}}$ ceiling (0.1837) and Rounds 5–7.
> - **Lean 4 scope:** algebraic identities and rational inequalities, plus one genuine reduction about Mathlib's `riemannZeta` (`Round9CriticalStripReduction.lean`). Several modules are `TRIVIAL-FORMAL` (their conclusions enter as hypotheses).
> - Failed approaches are catalogued in [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md). Claims elsewhere in this README and in cycle reports are historical and superseded by `STATUS.md` where they disagree.

An open-source research log, Lean 4 verification library, and red-team audit suite covering Robin's inequality, exact identities for the de Bruijn–Newman heat flow, and a systematic catalogue of attempted (and failed) attacks on the Riemann Hypothesis.

---

## Where to start

| If you want… | Read |
|---|---|
| what the project claims, at what status | [`STATUS.md`](STATUS.md) |
| verified mathematical toolbox (surviving proofs & identities) | [`TOOLBOX.md`](TOOLBOX.md) |
| per-paper forensic audit & memorial archive (Papers 1–17) | [`PAPER_AUDIT_2026.md`](research/publications/PAPER_AUDIT_2026.md), [`research/publications/archive/README.md`](research/publications/archive/README.md) |
| the strongest result, ready for review | [`research/publications/paper18_robin_height/`](research/publications/paper18_robin_height/): PDF, source, and a one-command reproduction |
| what was tried and failed, and why | [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md) |
| what the Lean code does and does not prove | [`research/LeanVerifier/SCOPE.md`](research/LeanVerifier/SCOPE.md) |
| inputs assumed from the literature | [`DEPENDENCIES.md`](DEPENDENCIES.md), [`research/verification/constants_provenance.md`](research/verification/constants_provenance.md) |

## Current results (all PROVED-INFORMAL, not externally reviewed)

From RH verified to $3\cdot10^{12}$ and published explicit estimates (Paper 18):
- Robin's inequality $\sigma(n)<e^\gamma n\log\log n$ for all $5040<n\le10^{4.728\times10^{22}}$. The published range is $10^{10^{13.11485}}$.
- Robin's inequality for every 44-free $n>5040$ (42-free via Solé–Planat). The published result is 21-free.
- $\sigma(n)<e^\gamma n\log\log n\cdot\exp(\min(4.384\cdot10^{-14},2.5614\cdot10^{-12}/\log\log n))$ for every $n>5040$.
- Nicolas' inequality for every primorial with $p_k\le7.7645\cdot10^{23}$.
- Unconditional infinite-dimensional Weil operator positivity, ground-state simplicity, and evenness $0 < \lambda_0(A_x^{\mathrm{even}}) < \min(\lambda_1(A_x^{\mathrm{even}}), \lambda_{\min}(A_x^{\mathrm{odd}}))$ on $L^2([-\frac{\log x}{2},\frac{\log x}{2}])$ for **all real $x \in (1, 2]$** via canonical scale-free Loewner monotonicity (`weil_continuous_interval_positivity_cert.py`), discrete $\zeta(s)$ at $x=3, 4, 5$ (`weil_infinite_dim_positivity_cert.py`), and $L(s, \chi_{-4})$ at $x=2, 3, 5, 7$ (`weil_chi4_infinite_dim_cert.py`). Draft write-up: [`paper19_weil_connes_step1`](research/publications/paper19_weil_connes_step1/).

Also: an independent re-derivation of 26-free (Paper 1), an exact replication of Connes' Weil-form zero approximants, and a Davenport–Heilbronn control showing that route reduces to Weil positivity (`STATUS.md` §7).

## Reproduce

```bash
pip install mpmath numpy python-flint
python research/publications/paper18_robin_height/code/reproduce.py   # Paper 18, ~1.5 min
python research/verification/run_all_certificates.py                  # every certificate in the repo
cd research/LeanVerifier && lake build                                # Lean 4 (0 sorry, standard axioms)
```

## Distance to the Riemann Hypothesis

| Metric | Value | Source |
| :--- | :---: | :--- |
| Riemann Hypothesis | **OPEN** | [`STATUS.md`](STATUS.md) |
| de Bruijn–Newman constant $\Lambda_{\mathrm{dBN}}$ | $[0, 0.2]$ | Rodgers–Tao (2020); Polymath15 / Platt–Trudgian (2021). No project improvement. |

The repository's history (cycles 1–226, Rounds 1–9, Papers 1–17) remains in `research/` for provenance. The previous front-page text is archived in [`research/archive/README_legacy_2026-11.md`](research/archive/README_legacy_2026-11.md). Where any of it disagrees with `STATUS.md`, `STATUS.md` wins.
