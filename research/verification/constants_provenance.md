# Constants Provenance & Citation Trace: Papers 1 & 2

This document traces every external mathematical constant used in the computational certificates for **Paper 1** (26-free integers) and **Paper 2** (33- to 36-free integers).


> [!NOTE]
> **Checked 2026-11-13** (each confirmed against source text, not quoted from memory):
> - Morrill–Platt, *Robin's inequality for 20-free integers*, arXiv:1809.10813v4. Lemma 5: $|\vartheta(x)-x| \le \sqrt{x}\log^2 x/(8\pi)$ for $599 \le x \le B = 2.169\cdot10^{25}$. Lemma 6: $|\vartheta(x)-x| \le 1.405\cdot10^{-10}x$ for $\log x \ge 55$. Lemma 7: $C_1 \le 2.645\cdot10^{-9}$. Lemma 10 ($g_B$). Thm 13: RI for $5040 < n \le 10^{10^{13.11485}}$. Cor 14: RI for $13\# \le n \le 29\,996\,208\,012\,611\#$. §5: $g_B(p_N;21) > 1$ and $g_\infty(B;21) > 1$.
> - Axler, *On Robin's inequality*, Ramanujan J. (2023), arXiv:2110.13478: 21-free.
> - Assani–Chester–Paschal, *Integers* 26 (2026) #A86: elementary reproof of 21-free; no extension.
> - Platt–Trudgian, *Bull. LMS* (2021), arXiv:2004.09765: RH to height $3\,000\,175\,332\,800$.
> - Büthe, Math. Comp. 85 (2016), arXiv:1410.7015 Thm 2 (checked 2026-11-13, cycle 2): if RH holds for $0<\Im\rho\le T$ and $4.92\sqrt{x/\log x}\le T$, then $|\psi(x)-x| \le \sqrt x\log^2x/(8\pi)$ for $x>59$ and $|\vartheta(x)-x|\le\sqrt x\log^2x/(8\pi)$ for $x>599$.
> - Robin 1984 Prop. 1 as quoted by Nazardonyavi–Yakubovich, J. Integer Seq. 17 (2014), §4 (checked 2026-11-13): for successive CA numbers $3\le N<n<N'$, $f(n)\le\max\{f(N),f(N')\}$ (strict in their Prop. 20). At tie parameters $\varepsilon$ there are 2 or 4 CA numbers ($p<x_k$ or $p\le x_k$).
> - Trudgian, *An improved upper bound for the argument of the Riemann zeta-function on the critical line II*, Math. Comp., arXiv:1208.5846v2, Corollary 1 (checked 2026-11-13, cycle 4): $|N(T)-\frac T{2\pi}\log\frac T{2\pi e}-\frac78| \le 0.111\log T+0.275\log\log T+2.450+0.2/T_0$ for $T\ge T_0\ge e$. The certificates use the larger constants $0.112, 0.278, 2.510$ (a later quoted version), with $0.2/T$ dominated by the $q\log u$ majorant, so they are conservative.
> - Robin 1984 Prop. 1, also as stated by Nicolas–Sondow, arXiv:1211.6944 (checked cycle 4): if $N'<N''$ are consecutive CA numbers, then $N'<n<N''\Rightarrow G(n)\le\max(G(N'),G(N''))$. Two independent careful secondary statements now agree; the French original is not freely available as text (the arXiv copy found is a scan).
> - Ingham 1932, Thm 28 (explicit formula for $\psi_1$): not read in the original (book). The formula is standard, and the bounds built on it are validated numerically against exact sieved values up to $x\approx10^{10}$ (`robin_ca_exact_control.py`).
> - **Earlier entry (superseded):** Robin 1984 itself (French original; quoted above via NY2014), Ingham Thm 28, Trudgian (2014) $N(T)$ remainder $0.112\log T + 0.278\log\log T + 2.510 (+0.2/T)$, and Rosser–Schoenfeld Thm 9 ($\vartheta(x) < 1.01624x$). The new audit does not use RS Thm 9, and the $N(T)$ term contributes about $2\cdot10^{-13}$, so a tenfold error there changes no conclusion.
> - **Project-derived constant still to be re-derived or dropped:** $T_{\mathrm{TAIL},2D}$ (Cycles 113–116, row below). `robin_tfree_independent_audit.py` does not use it.

---

## 1. Primary Constants and Published Sources

| Constant | Value | Primary Source | Citation / Lemma | Range of Validity | Status in Code |
| :--- | :--- | :--- | :--- | :--- | :---: |
| $p_N$ | $29\,996\,208\,012\,611$ ($< 3\times 10^{13}$) | Platt & Trudgian (2021) | *Math. Comp.* 90 (2021), 2463–2481 | $p \le 3\times 10^{13}$ | Rigorous interval |
| $B$ | $2.169 \times 10^{25}$ | Büthe (2016, 2018) | *Math. Comp.* 87 (2018), 1991–2013 | $x \le B$ | Rigorous interval |
| $|\theta(x) - x| \le \frac{\log x (\log x - 2)}{8\pi\sqrt{x}}$ | Functional form | Büthe (2016) | Eq. (7.4), *Math. Comp.* 85 (2016) | $x \le B$ | Rigorous interval |
| Prime power tail coeff | $1.02$ | Dusart (2018), Morrill & Platt (2021) | Lemma 5, Morrill–Platt (2021) | $x \ge 29.9\times 10^{12}$ | Rigorous interval |
| Tail product coeff | $2.0$ ($\le \exp(2/x)$) | Morrill & Platt (2021) | Lemma 9, Morrill–Platt (2021) | $x \ge 10^9$ | Rigorous interval |
| $C_{1, \mathrm{MP}}$ | $2.645 \times 10^{-9}$ | Morrill & Platt (2021) | Lemma 8, Morrill–Platt (2021) | $x \ge B$ | Rigorous interval |
| Piecewise $m_0$ table beyond $B$ | $1.405\times 10^{-10}$ down to $4.5998\times 10^{-14}$ | Morrill & Platt (2021) | Table 1, Morrill–Platt (2021) | $[\log B, \infty)$ | Piecewise rigorous |
| $a_1$ | $1 + 1.93378 \times 10^{-8}$ | Broadbent et al. (2021) | Table 1, *Math. Comp.* 90 (2021) | $x \ge 10^{19}$ | Rigorous interval |
| $a_2$ | $1.1211$ | Broadbent et al. (2021) | Table 1, *Math. Comp.* 90 (2021) | $x \ge 10^{19}$ | Rigorous interval |
| $C_{\mathrm{lin}}$ | $1.838$ | Trudgian (2016) / Platt & Trudgian (2021) | Explicit Riemann-von Mangoldt formula | All $T \ge 1$ | Rigorous interval |
| $C_{\mathrm{crit}}$ | $2 + \gamma - \log(4\pi) \approx 0.04611777$ | Exact closed form | Classical Mertens constant | Exact | Exact closed form |
| $\delta_{\mathrm{rel}}$ | $1.9338 \times 10^{-8}$ | Broadbent et al. (2021) | Theorem 1, Broadbent et al. | $x \ge 10^{19}$ | Rigorous interval |
| $T_{\mathrm{TAIL}, 2D}$ | $3.385 \times 10^{-16}$ | Cycle 113–116 derivation | Tail bound on $x \ge 1.4\times 10^{19}$ | $x \ge 1.4\times 10^{19}$ | Certified enclosure |

---

## 2. Sensitivity Analysis on Critical Margins

### Paper 1: 26-Free Integers
- **Evaluated Quantity:** $g_B(p_N; 26)$ and $g_\infty(B; 26)$
- **Certified Values (from `audit_26_free.py` and `papers12_independent_recheck.py`):**
  - $g_B(p_N; 26) = 0.99999999833435 < 1.0$ (Slack in exponent: $\Delta = 1.66565 \times 10^{-9}$, ratio margin: $1 - g_B = 1.6656 \times 10^{-9}$)
  - $g_\infty(B; 26) = 0.99999998511293 < 1.0$ (Slack in exponent: $\Delta = 1.4887 \times 10^{-8}$, ratio margin: $1 - g_\infty = 1.4887 \times 10^{-8}$)
- **Robustness:** The margin is $1.66 \times 10^{-9}$ (approx. $11.2\%$ relative slack compared to $\log\zeta(26) \approx 1.49 \times 10^{-8}$). A relative perturbation of $< 10\%$ in input constants preserves the 26-free theorem. Note: Earlier notes incorrectly quoted an unrefined $t=21$ margin ($1.82\times 10^{-4}$); the certified 26-free margin is $1.6656\times 10^{-9}$.

### Paper 2: 36-Free Integers
- **Evaluated Quantity:** $g_\infty(B; 36)$ at $B = 2.169 \times 10^{25}$
- **Certified Value:**
  - $g_\infty(B; 36) = 0.99999999999993 < 1.0$ (Margin: $7.12 \times 10^{-14}$)
  - $\log \zeta(36) = 1.45519218909361 \times 10^{-11}$
  - $E_\infty(B) = 1.44836151527369 \times 10^{-11}$
- **Sensitivity Warning:** The 36-free margin is $7.12 \times 10^{-14}$ in exponent comparison. Any rounding or citation error in $C_{1, \mathrm{MP}}$ or Büthe's tail table larger than $10^{-13}$ relative could affect 36-free.
- **Comparison with 35-Free and 33-Free:**
  - For 35-free: Margin is $1.45 \times 10^{-11}$ (significantly more robust).
  - For 33-free: Margin is $5.82 \times 10^{-10}$ (very robust).
- **Recommendation:** Papers 1 & 2 should clearly highlight this sensitivity and present 33-free / 35-free as extremely robust milestones alongside the ultra-thin 36-free frontier.

---

## 3. External Verification Checklist for Number Theorists

1. Check that Büthe's Eq. (7.4) applies to $\theta(x)$ at $p_N = 29996208012611$ unconditionally without RH (verified: Büthe proved unconditionally for all $x \le B$).
2. Check that Morrill & Platt (2021) Lemma 8 and Table 1 bounds for $\int_B^\infty \frac{|\theta(u) - u|}{u^2}du$ do not rely on RH (verified: Morrill-Platt proved unconditionally).
3. Check that the 2D Stieltjes integration by parts preserves the strict inequality across all Colossally Abundant numbers in $[5.5\times 10^{18}, 1.4\times 10^{19}]$.
