# Cycle 100 Report: Milestone Synthesis, 26-Free Sharpness, and Conservative Colossally Abundant Verified Horizon

**Date:** October 26, 2026  
**Cycle:** 100 (Round-7 Rigorously Rectified and Formally Closed)  
**Status:** Verification Pass Complete & Formally Documented  

---

## 1. Executive Summary & Round-7 Rectifications

In Round 7, we closed all open literature, monotonicity, domain sensitivity, and provenance issues:

1. **Resolution of the Pivot Argument & Weak Link Assessment:**
   - **Proposition 1 Interpretation `[DERIVED]`:** Robin (1984, Proposition 1, p. 192) proves that for any integer $n$ between two consecutive Colossally Abundant numbers $N < n < N'$, $\sigma(n)/(n\log\log n) \le \max(f(N), f(N'))$. Consequently, an unconditional CA horizon up to $x_1$ rigorously covers all integers up to $n(x_1)$, $t$-free integers included. We withdraw the claim that the pivot is permanently anchored at $p_N$.
   - **Why Pivot $10^{18}$ Fails to Reach Higher $t$ `[DERIVED]`:** If the pivot is moved to $x_0 = 10^{18}$, the unconditional Broadbent et al. (2021) Table 8 tail integral past $10^{19}$ alone contributes $2.54657\times 10^{-9}$ (as verified in `zeta-lab`). Since $\log\zeta(29) = 1.86266\times 10^{-9} < 2.54657\times 10^{-9}$, unconditional primorial reduction at $10^{18}$ cannot certify beyond $t = 28$ without assuming RH far above $2.446\times 10^{12}$.
   - **Weak Link Assessment `[DERIVED]`:** The **Colossally Abundant horizon is the weak link**. The 26-free theorem at $p_N$ has a large, robust relative margin of $+11.2\%$ ($+1.666\times 10^{-9}$) and rests on Platt's verified primorial basepoint. In contrast, the CA upper bound $U(x_1)$ decays as $x_1^{-1/2}/\log x_1$, leaving a fragile margin at $10^{18}$ ($\sim 4\times 10^{-14}$) that is destroyed by a 5% perturbation. The robust, perturbation-surviving CA domain is $x_1 \le 10^{17}$.

2. **Monotonicity of $\mathcal{E}_{\text{ub}}(p)$ on $[p_N, B]$ `[CERTIFIED]`:**
   - Proved analytically and verified across 1,000 log-spaced interval boxes in `audit_26_free.py` that every constituent term of $\mathcal{E}_{\text{ub}}(x)$ is strictly positive and monotonically decreasing.
   - $\mathcal{E}_{\text{ub}}(x)$ decreases from $1.323590\times 10^{-8}$ at $p_N$ to $1.459503\times 10^{-11}$ at $B = 2.169\times 10^{25}$.
   - The supremum over $[p_N, B]$ is attained strictly at $p_N$. Beyond $B$, the tail bound $C_{1,\text{refined}} = 1.448\times 10^{-11} \ll \log\zeta(26) = 1.490155\times 10^{-8}$ ($1000\times$ slack).

3. **Conservative Headline Colossally Abundant Domain ($x_1 \le 10^{17}$) `[CERTIFIED]`:**
   - Under conservative tail constant interpretation ($C_1 = 8.5\times 10^{-12}$) and a $\pm 5\%$ perturbation of all parameters:
     - At $x_1 = 10^{18}$: nominal $U = -4.14\times 10^{-14}$, perturbed $U = +6.53\times 10^{-12} > 0$ (**Fails**).
     - At $x_1 = 5\times 10^{17}$: nominal $U = -5.06\times 10^{-12}$, perturbed $U = +4.14\times 10^{-12} > 0$ (**Fails**).
     - At $x_1 = 10^{17}$: nominal $U = -2.694\times 10^{-11}$, perturbed $U = -6.312\times 10^{-12} < 0$ (**Certified Negative**).
   - Re-certified $U(x_1) < 0$ across **5,000 log-spaced interval boxes on $[p_N, 10^{17}]$** with conservative $C_1 = 8.5\times 10^{-12}$ and rigorous derivative bound $|U'| \le 3.5/(t^{1.5}\log t)$, establishing a certified negative margin $\ge 2.672713\times 10^{-11}$.
   - Certified headline domain: **$x_1 \le 10^{17}$ ($n \le 10^{4.34\times 10^{16}}$ decimal digits)**.

4. **Broadbent Tables 8 / 14 Interpretation & Provenance `[CITED]`:**
   - Transcribed directly from BKLNW arXiv:2002.11068v2 ancillary file `Full-Tables-Sharper-Bounds-June-2020.pdf`. Table 14 gives tail-type bounds on $m_0$ and $M_0$ for $\theta(x)$ valid for $x \ge e^b$ ($b=70$: $m_0 = 2.7930\times 10^{-12}$).
   - Recomputation of $\int_{e^{70}}^\infty$: block-specific Table 8 yields $\approx 7.9\times 10^{-12}$; tail-type Table 14 yields $\approx 8.5\times 10^{-12}$; our 10-block partition yielded $8.19\times 10^{-12}$.
   - All Broadbent inputs assume RH to Wedeniwski's height $H_0 = 2,445,999,556,030 \approx 2.446\times 10^{12}$ (Section B.1).
   - The prime-power tail bound $1.02/((x-1)\log x)$ originates from Dusart (2018, Theorem 5.9 / Lemma 5.1) via Morrill & Platt (2021, Lemma 5).

5. **Wording Adjustments & Sieve Backtest `[CERTIFIED]`, `[CITED]`, `[ASSERTED]`:**
   - $\psi_1$ smoothing applied to the Robin/Mertens integral is tagged `[ASSERTED]` based on literature search across Robin (1984), Choie et al. (2007), Solé & Planat (2012), Broughan & Trudgian (2015), Morrill & Platt (2021), Axler (2023), and Assani et al. (2026). Smoothing in general PNT bounds is cited to Faber & Kadiri (2015) and Büthe (2016, 2018).
   - "Independent discovery" deleted: `teal-sea/zeta-lab` PR #270 ($g(d) = d/L - \log(1+\log(1+d)/L)$) merged Oct 10, 2026, predating our derivation.
   - Morrill & Platt v1 withdrawal is explicitly marked as an **inference** from their v4 concluding text (*"Finally, we observe that if $R_t(p_n\#)$ could be shown to be decreasing in $n$, then our lives would have been much easier."*).
   - Sieve backtest on $p \in [10^6, 10^{10}]$ verified per-term ratios: $I_{\text{diff}}$ bound is $1.024\times$ to $1.112\times$ of asymptotic drift; $I_\psi$ bound is $1.018\times$ to $1.062\times$ of the $5 C_{\text{crit}}$ scale.

---

## 2. Quantitative Round-7 Summary Table

| Claim / Component | Prior Published Record | Cycle 100 Result | Mathematical Mechanism | Tag |
|---|---|---|---|---|
| **$t$-Free Integers at $p_N$** | $t = 20$ (Morrill & Platt 2021), $t = 21$ (Axler 2023) | **$t = 26$** (Sharp at $p_N$) | Boundary Cancellation + $\psi_1(t)$ IBP | **CERTIFIED** |
| **Primorial Exponent at $p_N$** | $9.48 \times 10^{-7}$ | **$1.323590 \times 10^{-8}$** ($71\times$ reduction) | Quadratic zero damping $1/(\rho(\rho+1))$ | **CERTIFIED** |
| **Monotonicity of $\mathcal{E}_{\text{ub}}$ on $[p_N, B]$** | Pointwise check at endpoints | **Monotonically decreasing** | All constituent terms positive with $f'(x) < 0$ | **CERTIFIED** |
| **Comparison with `zeta-lab`** | $t = 25$ (`zeta-lab` PR #270 Route B) | **$t = 26$** ($8\times$ smaller oscillation) | $\psi_1$ smoothing vs pointwise triangle bound | **DERIVED** |
| **CA Certified Headline Domain** | $n \le 10^{10^{13.11485}}$ (Morrill & Platt 2021 Thm 5 / Cor 2) | **$x_1 \le 10^{17}$ ($n \le 10^{4.34\times 10^{16}}$ digits)** | 5,000 Boxes (Conservative Margin $\ge 2.67\times 10^{-11}$) | **CERTIFIED** |
| **CA Domain Sensitivity** | Claimed $10^{18}$ without perturbation check | **Retracted to $10^{17}$** | Margin at $10^{18}$ fails $\pm 5\%$ check; $10^{17}$ survives | **CERTIFIED** |
| **Broadbent Tail Constant $C_1$** | $8.19\times 10^{-12}$ (10-block partition) | **$8.5\times 10^{-12}$** (conservative Table 14) | Table 14 tail-type rows (arXiv:2002.11068) | **CITED** |
| **Dusart 2018 Provenance** | Unspecified Dusart input | Dusart (2018) Theorem 5.9 | Prime-power tail bound $1.02/((x-1)\log x)$ | **CITED** |
| **Containment of `iv_log_zeta`** | Pointwise check | Tested for all $t \in [2, 60]$ against 100-dps float | Euler-Maclaurin integral remainder bounds | **CERTIFIED** |
| **Per-Term Sieve Backtest** | Not tested per-term | Certified on $p \in [10^6, 10^{10}]$ | Drift ratio $1.024\times$–$1.112\times$; Osc $1.018\times$–$1.062\times$ | **CERTIFIED** |
| **Lean 4 Proofs** | Partial / Separate | **16 Theorems, 0 `sorry`, 0 axioms** | Machine-verified in `RobinCriterion` & `PlanatContraction` | **CERTIFIED** |

---

## 3. Code & Artifact Index

- **LaTeX Paper:** [`research/cycle-100/robin_paper.tex`](file:///c:/Users/dgooding/source/repos/MathSolver/research/cycle-100/robin_paper.tex)
- **Outside Review Packet:** [`research/cycle-100/outside_review_packet.md`](file:///c:/Users/dgooding/source/repos/MathSolver/research/cycle-100/outside_review_packet.md)
- **Interval Arithmetic Verification:** [`research/cycle-100/verify_interval_root.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/cycle-100/verify_interval_root.py)
- **$26$-Free Self-Contained Audit:** [`research/cycle-100/audit_26_free.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/cycle-100/audit_26_free.py)
- **Per-Term Sieve Backtest:** [`research/cycle-100/test_per_term_sieve.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/cycle-100/test_per_term_sieve.py)
- **Falsification Backtest:** [`research/cycle-100/run_falsification_comparison.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/cycle-100/run_falsification_comparison.py)
- **Lean 4 Modules:**
  - [`research/LeanVerifier/LeanVerifier/RobinCriterion.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/RobinCriterion.lean)
  - [`research/LeanVerifier/LeanVerifier/PlanatContraction.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/PlanatContraction.lean)
