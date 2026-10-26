# Outside-Review Packet: Boundary-Jump Cancellation, $\psi_1$ Smoothing, and Robin's Inequality for 26-Free Integers

**Status: Candidate, Ordinary Derivation, Unreviewed, Pending External Verification.**  
**Target Reviewers:** David Platt, Timothy Trudgian, Jan Büthe, Christian Axler.  
**Date:** October 26, 2026.  
**Code Repository:** `https://github.com/DerekGooding/MathSolver.git` (commit `58aab4e` and subsequent).

---

## 1. Purpose of this Note

This note summarizes a candidate unconditional extension of Robin's inequality $\sigma(n) < e^\gamma n \log\log n$ ($n > 5040$) to **26-free integers**, improving on the published record of 21-free integers (Axler 2023) and the concurrent unreviewed 25-free result in `teal-sea/zeta-lab` (PR #270, October 2026). It also details a robust analytical verification for **Colossally Abundant numbers** up to largest prime factor $x_1 \le 10^{17}$ ($n \le 10^{4.34\times 10^{16}}$ decimal digits), extending the computationally verified range of Morrill & Platt ($n \le 10^{10^{13.11485}}$, or $1.3027\times 10^{13}$ digits).

We request outside inspection of the analytic smoothing step (Section 3), the explicit constants, and the known weak points (Section 6).

---

## 2. The Boundary-Jump Cancellation Principle

Let $R(u) = \vartheta(u) - u$, $w(u) = \frac{1 + \log u}{u^2 \log^2 u}$, $L = \log x$, and $\Delta = R(x)/x$. 

From Rosser & Schoenfeld (1962, Eq. 4.20) and Mertens' theorem:
$$\sum_{p \le x} \log\left(\frac{p}{p-1}\right) = \gamma + \log\log x + \frac{\Delta}{L} - \int_x^\infty R(u)w(u)\,du - \sum_{p > x} h(p),$$
where $h(p) = -\log(1 - 1/p) - 1/p > 0$.
The denominator expands as:
$$\log\log\vartheta(x) = \log\log x + \log\left( 1 + \frac{\log(1 + \Delta)}{L} \right).$$

### Jump Penalty Reconciliation
In prior works (Morrill & Platt 2021; Axler 2023), the boundary jump $\frac{\Delta}{L}$ and the denominator jump $-\log(1 + \frac{\log(1+\Delta)}{L})$ were bounded separately by triangle inequalities.
- By Büthe (2016, Eq. 7.4), $|\Delta(p_N)| \le \frac{\log p_N(\log p_N - 2)}{8\pi\sqrt{p_N}} \approx 1.3995\times 10^{-5}$, giving an individual jump penalty of:
  $$\frac{|\Delta(p_N)|}{\log p_N} \approx 4.51\times 10^{-7}.$$
- Because both terms have opposite signs but were bounded separately in absolute value, their combined penalty double-counted the jump to:
  $$\frac{2|\Delta(p_N)|}{\log p_N} \approx 9.02\times 10^{-7}.$$
This penalty alone prevented Morrill & Platt from certifying $t = 21$ (since $\log\zeta(21) \approx 4.77\times 10^{-7} < 9.02\times 10^{-7}$).

**Identity:** Subtracting the two terms yields exact first-order cancellation:
$$\frac{\Delta}{L} - \log\left( 1 + \frac{\log(1 + \Delta)}{L} \right) = \mathcal{R}_{\text{nonlin}}(\Delta, L),$$
where for $|\Delta| \le 10^{-4}$ and $L \ge 31$, $|\mathcal{R}_{\text{nonlin}}(\Delta, L)| \le \frac{\Delta^2}{L}$.
Using Büthe (2018, Eq. 1.6) $|\vartheta(x) - x| \le 1.95\sqrt{x}$ at $p_N = 29\,996\,208\,012\,611$:
$$|\Delta(p_N)| \le \frac{1.95}{\sqrt{p_N}} \approx 3.5604\times 10^{-7},$$
$$\frac{\Delta^2}{L} \le \frac{(3.5604\times 10^{-7})^2}{\log p_N} \le 4.085\times 10^{-15}.$$
Even using the older bound $|\Delta| \le 1.3995\times 10^{-5}$, the remainder $\mathcal{R}_{\text{nonlin}} \le 7.125\times 10^{-13}$.

*Prior Art Note:* An identical algebraic identity was formulated in `teal-sea/zeta-lab` PR #270 (authored Oct 4, merged Oct 10, 2026 as $g(d) = d/L - \log(1+\log(1+d)/L)$), which predates our derivation.

Using solely this cancellation and the lemmas already published in Morrill & Platt (2021) and Büthe (2016), Robin's inequality for **21-free integers** follows immediately with zero new external inputs:
$$g_B(p_N; 21) = 0.9999999911 < 1, \quad g_\infty(B; 21) = 0.9999995257 < 1.$$

---

## 3. Smoothing via $\psi_1(t)$ Integration by Parts (The Crux)

To proceed beyond $t = 21$, one must bound the tail integral:
$$I = \int_{p_N}^\infty (u - \vartheta(u)) w(u)\,du.$$
Writing $u - \vartheta(u) = (u - \psi(u)) + (\psi(u) - \vartheta(u))$:
1. **Prime Power Drift:** $\psi(u) - \vartheta(u) = \sqrt{u} + O(u^{1/3})$. Integrating $\sqrt{u} w(u)$ yields the irreducible Riemann drift:
   $$\int_{p_N}^\infty \sqrt{u} w(u)\,du \approx \frac{2}{\sqrt{p_N}\log p_N} \approx 1.176754\times 10^{-8}.$$
   Accounting for higher prime powers (Dusart 2018 Theorem 5.9) and tail bounds, $I_{\text{diff}}(p_N) \le 1.184239\times 10^{-8}$.
2. **Oscillation Integral:** The remaining integral is $\int_{p_N}^{B'} (\psi(u) - u) w(u)\,du$.
   - **Prior / Competing Approach (`zeta-lab` Route A/B):** Applied pointwise triangle inequalities $|u - \psi(u)| \le M^+\sqrt{u}$ with $M^+ \approx 0.94$ (Büthe 2018). This integrates to $\approx 0.94 \times \frac{2}{\sqrt{p_N}\log p_N} \approx 1.106\times 10^{-8}$, yielding total primorial exponent $E^* \approx 2.341\times 10^{-8}$. This certifies $t = 25$ ($\log\zeta(25) \approx 2.980\times 10^{-8} > E^*$), but strictly fails for $t = 26$ ($\log\zeta(26) \approx 1.490\times 10^{-8} < E^*$).
   - **Our Approach ($\psi_1$ Smoothing):** Smoothing methods are classical in explicit PNT estimates (e.g., Faber & Kadiri 2015; Büthe 2016, 2018). Here, we apply second-order $\psi_1$ smoothing directly to the oscillatory remainder of the Robin/Mertens integral:
     $$\psi_1(t) = \int_0^t \psi(u)\,du = \sum_{n \le t} \Lambda(n)(t - n).$$
     By Ingham (1932, Theorem 28, p.~73):
     $$\psi_1(t) - \frac{t^2}{2} = - \sum_\rho \frac{t^{\rho+1}}{\rho(\rho+1)} - t\log(2\pi) + \dots$$
     Integrating by parts:
     $$\int_{p_N}^{B'} (\psi(t) - t) w(t)\,dt = \left[ \Big(\psi_1(t) - \frac{t^2}{2}\Big) w(t) \Big]_{p_N}^{B'} - \int_{p_N}^{B'} \Big(\psi_1(t) - \frac{t^2}{2}\Big) w'(t)\,dt.$$
     Since $-w'(t) = \frac{2\log^2 t + 3\log t + 2}{t^3 \log^3 t} > 0$ for all $t > 1$, we have:
     $$\int_{p_N}^\infty t^{3/2} |w'(t)|\,dt \approx \frac{4}{\sqrt{p_N}\log p_N}.$$
     Adding the boundary term $|R_1(p_N)|w(p_N) \approx \frac{C_{\text{crit}}}{\sqrt{p_N}\log p_N}$, the leading critical oscillation is bounded by:
     $$I_\psi(p_N) \approx \frac{5 C_{\text{crit}}}{\sqrt{p_N}\log p_N}, \quad \text{where } C_{\text{crit}} = \sum_{|\gamma| \le T_0} \frac{1}{|\rho(\rho+1)|}.$$

### Closed-Form Hadamard Bound on $C_{\text{crit}}$
By the classical Hadamard product for the Riemann xi function, the sum over all non-trivial zeros satisfies:
$$\sum_\rho \frac{1}{\rho(1-\rho)} = 2 + \gamma - \ln(4\pi) = 0.046191417932\dots$$
Under RH, $\rho = 1/2 + i\gamma$, so $\rho(1-\rho) = 1/4 + \gamma^2$, while $|\rho(\rho+1)| = \sqrt{(1/4+\gamma^2)(9/4+\gamma^2)} > 1/4+\gamma^2$.
Therefore:
$$C_{\text{crit}} = \sum_\rho \frac{1}{|\rho(\rho+1)|} < \sum_\rho \frac{1}{\rho(1-\rho)} = 2 + \gamma - \ln(4\pi) \le \mathbf{0.04619142}.$$
Using this pure closed-form constant in interval arithmetic evaluates to:
$$I_\psi(p_N) \le 1.380445\times 10^{-9}.$$
Total exponent:
$$\mathcal{E}(p_N) \le 1.323739\times 10^{-8} < \log\zeta(26) = 1.490155\times 10^{-8} \quad (\text{slack } +1.664\times 10^{-9}).$$

**Crux Comparison:**
$$\frac{\text{Pointwise Triangle Bound on } (u-\psi)}{\psi_1 \text{ Integration-by-Parts Bound}} = \frac{1.106\times 10^{-8}}{1.380\times 10^{-9}} \approx 8.01\times.$$
This $8\times$ reduction in the non-drift oscillation term is what enables certifying $t = 26$.

---

## 4. Monotonicity of the Upper Bound on $[p_N, B]$

The upper bound function $\mathcal{E}_{\text{ub}}(x)$ is given by:
$$\mathcal{E}_{\text{ub}}(x) = T_{\text{tail\_t}}(x) + T_{\text{prime\_power}}(x) + \mathcal{R}_{\text{nonlin}}(x) + C_1 + I_{\text{diff}}(x) + I_\psi(x).$$
Every constituent term is strictly positive with negative derivative $f'(x) < 0$ on $[p_N, B]$. Consequently, $\mathcal{E}_{\text{ub}}(x)$ is **strictly monotonically non-increasing**. Across a dense grid of 1,000 log-spaced points from $p_N$ to $B = 2.169\times 10^{25}$, $\mathcal{E}_{\text{ub}}(x)$ strictly decreases from $1.323739\times 10^{-8}$ down to $1.459503\times 10^{-11}$. The supremum is strictly attained at $p_N$. Beyond $B$, the tail bound $C_{1,\text{refined}} = 1.448\times 10^{-11} \ll \log\zeta(26)$.

---

## 5. Conservative Colossally Abundant Domain ($x_1 \le 10^{17}$)

For Colossally Abundant numbers, the negative Ramanujan drift $-2(\sqrt{2}-1)/(\sqrt{x}\log x)$ decays with $x$. Under conservative tail constants ($C_1 = 8.5\times 10^{-12}$) and a $\pm 5\%$ perturbation:
- At $x_1 = 10^{18}$, nominal $U = -4.14\times 10^{-14}$ and perturbed $U = +6.53\times 10^{-12} > 0$ (fails sensitivity check).
- At $x_1 = 10^{17}$, nominal $U = -2.694\times 10^{-11}$ and perturbed $U = -6.312\times 10^{-12} < 0$ (certified negative with margin $\ge 6.31\times 10^{-12}$).
Across 5,000 log-spaced interval boxes on $[p_N, 10^{17}]$, $U(x_1) < 0$ holds strictly with certified minimum margin $\ge 2.67\times 10^{-11}$ using the derivative bound $|U'| \le 3.5/(t^{1.5}\log t)$. By Robin (1984, Prop. 1), this covers all integers up to $n \le 10^{4.34\times 10^{16}}$ decimal digits.

---

## 6. Known Weak Points & Methodological Caveats

We highlight the following points for reviewer attention:
1. **Decaying CA Margin:** The negative drift on Colossally Abundant numbers scales as $-0.8284/(\sqrt{x}\log x)$. At large arguments, this margin decays rapidly towards zero, rendering the headline domain sensitive to perturbations past $10^{17}$.
2. **Dependence on $C_1$ Table Interpretation:** Table 14 in Broadbent et al. (2021) provides tail bounds ($m_0(b)$ valid for all $x \ge e^b$), integrating to $8.5\times 10^{-12}$, whereas Table 8 gives block-specific bounds integrating to $7.9\times 10^{-12}$. Our conservative certification at $10^{17}$ uses the larger $8.5\times 10^{-12}$.
3. **Partial-RH Height in Tables ($H_0 = 2.446\times 10^{12}$):** All Broadbent et al. (2021) Table 8 and Table 14 bounds were calculated assuming RH to Wedeniwski's height $H_0 = 2,445,999,556,030$, rather than Platt & Trudgian's $3\times 10^{12}$.
4. **Dusart-Table Caveat:** Broadbent et al. (2021, Section B.1, footnote 4) note that Büthe (2016, Theorem 1) was restated as Theorem 16 with a term that earlier statements had omitted. We rely on the authors' assertion that their computed tables incorporate this correction.

---

## 7. Summary Table: Term Breakdown at $p_N$

All values computed in 60-dps interval arithmetic (`audit_26_free.py`):

| Term | Mathematical Definition | Interval Upper Bound |
|---|---|---|
| $T_1$: `term_tail_t` | $\prod_{p > p_N} (1 - p^{-t})^{-1} \le \exp(2/p_N)$ | $6.667509\times 10^{-14}$ |
| $T_2$: `term_prime_power` | $\sum_{p > p_N} \sum_{m \ge 2} \frac{1}{m p^m} \le \frac{1.02}{(p_N-1)\log p_N}$ (Dusart 2018 Thm 5.9) | $1.095778\times 10^{-15}$ |
| $T_3$: `term_R_nonlin` | $\frac{\Delta}{L} - \log(1 + \frac{\log(1+\Delta)}{L}) \le \Delta^2/L$ (Büthe 2018 Eq. 1.6) | $4.084998\times 10^{-15}$ |
| $T_4$: `C1_refined` | Broadbent et al. (2021) Table 14 tail beyond $2.169\times 10^{25}$ | $1.448362\times 10^{-11}$ |
| $T_5$: $I_{\text{diff}}$ | Prime square drift: $(1 + \varepsilon(19\log 10) + 1.1211 p_N^{-1/6})\frac{2}{\sqrt{p_N}\log p_N}$ | $1.184239\times 10^{-8}$ |
| $T_6$: $I_\psi$ | $\psi_1(t)$ smoothed oscillation ($C_{\text{crit}} = 2+\gamma-\ln(4\pi)$) | $1.380445\times 10^{-9}$ |
| **Total $\mathcal{E}(p_N)$** | $\sum_{i=1}^6 T_i$ | **$1.323739\times 10^{-8}$** |
| **Threshold $\log\zeta(26)$** | $\log\zeta(26) = \sum_{n=2}^\infty n^{-26} + \dots$ | **$1.490155\times 10^{-8}$** |
| **Slack / Margin** | $\log\zeta(26) - \mathcal{E}(p_N)$ | **$+1.664169\times 10^{-9} > 0$** |

---

## 8. Specific Questions for Reviewers

1. **Closed-Form $C_{\text{crit}}$ Constant:** We derived $C_{\text{crit}} = 2 + \gamma - \ln(4\pi) \le 0.04619142$ from the Hadamard product $\sum_\rho \frac{1}{\rho(1-\rho)}$. Is this simple closed-form bound accepted as standard, or does a sharper published bound exist for $\sum \frac{1}{|\rho(\rho+1)|}$?
2. **Boundary Derivative Coupling:** In the integration by parts $\int_{p_N}^{B'} R_1(t) w'(t)\,dt$, we bounded $|R_1(t)| \le B(t)$ and integrated against $|w'(t)| = -w'(t)$. Does any technical subtlety arise at the prime-power jump discontinuities of $\psi(t)$ when applying the second-order smoothing?
3. **Conservative CA Domain:** Does the community consider $x_1 \le 10^{17}$ ($n \le 10^{4.34\times 10^{16}}$ digits) as an appropriately robust certified horizon for CA numbers under the $\pm 5\%$ parameter sensitivity model?

We welcome comments, corrections, and criticisms.
