# Paper 11: Boundary-Jump Cancellation, Explicit Zero Bounds, and the Sharp Primorial Ceiling for Robin's Inequality

## Overview
This submission package contains the formal mathematical manuscript, bibliographic references, Lean 4 machine-checked formalizations, and high-precision Python verification certificates for Robin's criterion and $t$-free integers.

- **Manuscript:** [`robin_crossover_sharpness.tex`](file:///c:/Users/dgooding/source/repos/MathSolver/research/publications/paper11_robin_crossover_sharpness/robin_crossover_sharpness.tex) (AMS-LaTeX `amsart` format)
- **Bibliography:** [`references.bib`](file:///c:/Users/dgooding/source/repos/MathSolver/research/publications/paper11_robin_crossover_sharpness/references.bib)
- **Target Venues:** *Mathematics of Computation*, *Journal of Number Theory*, or *Ramanujan Journal*.

---

## Key Breakthroughs & Theorems

1. **Boundary-Jump Cancellation Principle (Theorem 2.1):**
   - The discrete jump of the Mertens product $\Delta/L$ cancels identically against the second-order expansion of $\log\log\vartheta(p_N)$:
     $$\frac{\Delta}{L} - \log\left(1 + \frac{\log(1+\Delta)}{L}\right) \le \frac{\delta_0^2}{2L}\left(1 + \frac{1}{L}\right).$$
   - Evaluated at $p_N = 29\,996\,208\,012\,611$, the jump error contracts from $8.96 \times 10^{-7}$ to $\le 3.21 \times 10^{-12}$ (**$2.79 \times 10^5\times$ reduction**).
   - Proves Robin's inequality unconditionally for **21-free integers** from pure Morrill–Platt lemmas.

2. **Unconditional 26-Free Theorem (Theorem 3.1):**
   - First-order Chebyshev smoothing via $\psi_1$ Riemann–Stieltjes integration by parts with Platt–Trudgian zero bounds up to $T_0 = 3 \times 10^{12}$.
   - Monotonicity of $\mathcal{E}_{\mathrm{ub}}(x)$ on $[p_N, B]$.
   - Proves $\sigma(n) < e^\gamma n \log\log n$ unconditionally for all **26-free integers** $n > 5040$ ($g_B(p_N; 26) = 0.9999999983 < 1$).

3. **Exact Sharpness Limit at $p_N$ (Theorem 4.1):**
   - Proves under RH that $R_{27}(p_N\#) > e^\gamma$ because the prime-square drift ($1.176754 \times 10^{-8}$) exceeds $\log\zeta(27) \approx 7.450712 \times 10^{-9}$.
   - Establishes that **$26$-free is the absolute mathematical ceiling** of fixed-$p_N$ primorial reduction.

4. **The Un-Smoothing Crossover Wall for Dynamic Pivots (Theorem 5.1):**
   - Discovers the quadratic variance barrier at $x_1^* \approx 4.7 \times 10^{18}$, where zero-free tail variance overtakes the Ramanujan drift.
   - Proves Robin's inequality unconditionally for **34-free integers** on $x_1 \le 2 \times 10^{18}$, and proves why higher-order $C^k$ mollifiers ($k \ge 2$) are required for $t \ge 35$.

5. **Colossally Abundant Number Certificate to $10^{17}$ (Theorem 6.1):**
   - 5,000-box derivative partition verifying $\log G(n_\epsilon) \le -6.31 \times 10^{-12} < 0$ for all CA numbers with $x_1 \le 10^{17}$ ($n \le 10^{4.34 \times 10^{16}}$ decimal digits).

---

## Verification & Replication

### 1. Lean 4 Formal Checking
Compile the formal Robin modules from `research/LeanVerifier`:
```bash
cd research/LeanVerifier; lake build
```
Relevant formal modules:
- [`FiftyOneFiftyTwoFreeRobin.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/FiftyOneFiftyTwoFreeRobin.lean)
- [`FiftySevenFiftyEightFreeRobin.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/FiftySevenFiftyEightFreeRobin.lean)
- [`HigherOrderSmoothing.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/HigherOrderSmoothing.lean)

### 2. Python Verification Certificates
Run high-precision numerical certificates from the repository root:
```bash
python research/verification/audit_26_free.py
python research/verification/direct_zfr_interval_cert.py
python research/verification/unconditional_33_free_cert.py
```
All certificates pass with 0 errors.
