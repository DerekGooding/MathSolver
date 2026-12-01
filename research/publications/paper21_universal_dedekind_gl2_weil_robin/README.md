# Conductor-Universal and $GL(2)$ Connes Step 1, BSD Rank-1 Parity Crossing, and Two-Island Dedekind Ideal Robin Phenomena (Paper 21, draft)

**Status:** draft for expert review (`PROVED-INFORMAL` + Lean 4 formal supporting kernel in [`WeilFormReduction.lean`](../../LeanVerifier/LeanVerifier/WeilFormReduction.lean)). Not submitted and not externally reviewed.

- [`universal_dedekind_gl2_weil_robin.tex`](universal_dedekind_gl2_weil_robin.tex): LaTeX manuscript source (companion to Papers 18–20).
- [`code/reproduce.py`](code/reproduce.py): one-command reproduction runner for all 6 Cycle 15–16 and Red-Team verification certificates (exits non-zero on any failure).

## What is claimed (unconditional, independent of RH/GRH/BSD)

| Theorem | Result | Classification | Verification |
| :--- | :--- | :--- | :--- |
| **Theorem 1** | Parity-universal 3-term decomposition $\tilde{A}_{\chi,L} = \log(q/(2\pi e^\gamma L))I + \mathcal{E}_0 - \mathcal{K}_{\phi_e}(L) + P_{\chi,L}$, unbounded positivity horizon $X_{\mathrm{pos}}(q) \asymp c(\log q)^2 \to \infty$ ($>350$ at $10^{20}$), and uniform full Step 1 for all primitive $\chi \pmod q$, $q \ge 12$ on $(1, 2]$ | **New axiomatic / structural understanding + boundary push** | `weil_conductor_universal_step1_cert.py`, `redteam_cycles15_16_adversarial_audit.py` (`R1`), Lean 4 `conductor_shift_positivity_floor` |
| **Theorem 2** | Real quadratic inert annihilation ($\{2,3,7,13,17,23\}$), pole-free Morse index $1 \to 0$ on $[2, 13]$, Weyl misalignment boost, and continuous infinite-dim Connes Step 1 for $L(s, \chi_5)$ on $(1, 7]$ and $\zeta_{\mathbb{Q}(\sqrt{5})}(s)$ on $(1, 13]$ | **New axiomatic / structural understanding + continuum push** | `weil_chi5_real_quadratic_step1_cert.py`, `redteam_cycles15_16_adversarial_audit.py` (`R2`), Lean 4 `real_quadratic_inert_channel_boost` |
| **Theorem 3** | Quadratic Dedekind Ideal Robin's inequality: $\mathbb{Z}[i]$ $46800$ analogue of $5040$ + Kadiri `IBP #2` wall $3.162\cdot 10^{12}$; $\mathbb{Z}[\omega]$ single island ending at $e^{15.09}$; and $\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$ **Bifurcated Two-Island Re-Entry** ($[4, e^{55.53}]$, subcritical gap $[e^{57.14}, e^{83.06}]$, Island 2 $[e^{87.42}, e^{126.15}]$, Kadiri wall $10^{12}$) | **New axiomatic / structural discovery + boundary push** | `dedekind_robin_ca_frontier_cert.py`, `dedekind_robin_qsqrt5_cert.py`, `redteam_cycles15_16_adversarial_audit.py` (`R3`), Lean 4 `dedekind_robin_ca_interpolation` |
| **Theorem 4** | Exact $GL(2)$ decomposition $\log(4N/L^2)I + 2\mathcal{E}_0^{\mathrm{norm}} - \mathcal{K}_{2\phi_a}(L) + P_{f,L}$ ($\phi_a<0$ everywhere); continuous Step 1 for $\Delta$ on $(1, 3]$, $E_{11a}$ on $(1, 7]$, $E_{37a}$ on $(1, 3]$ (global positivity $(1, 11]$); level-universal weight-2 Step 1 + $X_{\mathrm{pos}}(N) \to \infty$ via Deligne; and **BSD rank-1 odd-parity ground crossing** on $E_{37a}$ & $E_{43a}$ | **New axiomatic structural mechanism + boundary push** | `weil_gl2_automorphic_step1_cert.py`, `redteam_cycles15_16_adversarial_audit.py` (`R4`), Lean 4 `gl2_bsd_parity_crossing_separation`, `gl2_level_shift_deligne_floor` |

## Reproduce

```powershell
python research/publications/paper21_universal_dedekind_gl2_weil_robin/code/reproduce.py
cd research/LeanVerifier; lake build
```

## Honest Scope & Post-RH Context

- Nothing in this paper assumes or proves RH, GRH, or BSD ([`STATUS.md`](../../../STATUS.md)). $\mathrm{GL}(2)$ automorphic/elliptic Step 1, BSD rank-1 parity crossing, and the finite violation landscapes of quadratic Dedekind–Robin (`46800` in $\mathbb{Z}[i]$ and two-island re-entry in $\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$) remain non-redundant even after Alpöge's November 2026 proof of classical RH and Dirichlet GRH.
- The intermediate CA gaps in Theorem 3 between direct scans ($x_1 = 10^5$ / $5\cdot 10^5$) and `IBP #2` onset ($x_1 = 10^{10}$) are subsequently closed 100% gap-free in [`paper22_bsd_jet_gl3_dedekind_tfree/`](../paper22_bsd_jet_gl3_dedekind_tfree/).
