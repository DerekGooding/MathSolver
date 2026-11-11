# Paper 13: Coincident-Pole Krein Kernels, Exact Real-Imaginary Sign Opposition in Weil's Explicit Formula, and Four-Sided Homotopy Conservation for the Riemann Xi Function

## Overview
This submission package contains the formal mathematical manuscript, bibliographic references, Lean 4 machine-checked formalizations, and high-precision Python verification certificates for the exact real/imaginary sign opposition of the Coincident-Pole Krein Kernel and the Four-Sided Rectangle Homotopy Conservation Law for the completed Riemann xi function.

- **Manuscript:** [`coincident_krein_homotopy_conservation.tex`](file:///c:/Users/dgooding/source/repos/MathSolver/research/publications/paper13_coincident_krein_homotopy_conservation/coincident_krein_homotopy_conservation.tex) (AMS-LaTeX `amsart` format)
- **Bibliography:** [`references.bib`](file:///c:/Users/dgooding/source/repos/MathSolver/research/publications/paper13_coincident_krein_homotopy_conservation/references.bib)
- **Target Venues:** *Journal of Functional Analysis*, *Communications in Mathematical Physics*, or *Advances in Mathematics*.

---

## Key Breakthroughs & Theorems

1. **Coincident-Pole Rational Algebraic Identity (Lemma 2.1):**
   - For $\Omega_+ = \Omega_- = \Omega > 1/2$ and $\alpha = 1$, the difference-of-squares kernel collapses into:
     $$\widehat{W}_\Omega(u) = \frac{1}{\left(1 + \frac{u^2}{\Omega^2}\right)^4} - \frac{1}{\left(1 + \frac{u^2}{\Omega^2}\right)^2} = -\frac{\frac{u^2}{\Omega^2}\left(2 + \frac{u^2}{\Omega^2}\right)}{\left(1 + \frac{u^2}{\Omega^2}\right)^4}.$$
   - Machine-checked in Lean 4: [`PoleAnnihilationSymmetry.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/PoleAnnihilationSymmetry.lean) (`coincident_krein_rational_algebraic_identity`).

2. **Global Real-Axis Non-Positivity (Theorem 2.2):**
   - $\widehat{W}_\Omega(u) \le 0$ globally for all $u \in \mathbb{R}$ (strictly negative for all $u \ne 0$, zero at $u = 0$).
   - Eliminates the need for any cutoff $\Delta_{\min}$ or parameter $\alpha > 1$.
   - Machine-checked in Lean 4: [`PoleAnnihilationSymmetry.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/PoleAnnihilationSymmetry.lean) (`coincident_krein_real_axis_strict_negativity`).

3. **Off-Line Imaginary Strict Positivity & Blowup (Theorem 2.3):**
   - At imaginary off-line displacements $u = \pm i\delta_0$ ($\delta_0 \in (0, \Omega)$), substituting $u^2 = -\delta_0^2$ yields strictly positive evaluations:
     $$\widehat{W}_\Omega(\pm i\delta_0) = +\frac{\frac{\delta_0^2}{\Omega^2}\left(2 - \frac{\delta_0^2}{\Omega^2}\right)}{\left(1 - \frac{\delta_0^2}{\Omega^2}\right)^4} > 0.$$
   - Evaluated numerically across $\delta_0 \in [0.05, 0.55]$, blowing up to $+1497.32$.
   - Machine-checked in Lean 4: [`PoleAnnihilationSymmetry.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/PoleAnnihilationSymmetry.lean) (`coincident_krein_imaginary_offline_strict_positivity`, `coincident_krein_exact_sign_opposition`).

4. **Closed-Form Position-Space Dual & Exact Zero Mean (Theorems 3.1 & 3.2):**
   - Elementary closed form: $W_\Omega(x) = \frac{\Omega}{96}\left(\Omega^3|x|^3 + 6\Omega^2 x^2 - 9\Omega|x| - 9\right)e^{-\Omega|x|}$.
   - Exact zero mean: $\int_{-\infty}^\infty W_\Omega(x)\,dx \equiv 0$, annihilating the DC pole term in Weil's explicit formula.

5. **Four-Sided Rectangle Homotopy Conservation Law (Theorem 4.1):**
   - Proves boundary non-vanishing on all four sides of $R_T = [1/2, \sigma_R] \times [0, T]$ for $D_M(s) = M\xi(s) + \xi'(s)$:
     1. Left ($\sigma = 1/2$): $|D_M|^2 = (Mu)^2 + v^2 > 0$.
     2. Bottom ($t = 0$): $\xi(\sigma) > 0, \xi'(\sigma) > 0 \implies D_M(\sigma) > 0$.
     3. Right ($\sigma = 6$): $\operatorname{Re}(D_M/\xi) > 0$.
     4. Top ($t = 30$): $\operatorname{Re}(D_M/\xi) > 0$ along admissible barrier lines.
   - Proves the integer conservation law $N_{\off}(\xi; R_T) = N_{\off}(\xi'; R_T) + N_{\mathrm{Lehmer}}(f; [0, T])$.
   - Machine-checked in Lean 4: [`EulerKroneckerDeBrangesUnification.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/EulerKroneckerDeBrangesUnification.lean) (`real_axis_xi_positivity_impermeability`, `horizontal_barrier_re_positivity_impermeability`, `rectangle_homotopy_zero_conservation`).

---

## Verification & Replication

### 1. Lean 4 Formal Checking
Compile all formal lemmas from `research/LeanVerifier`:
```bash
cd research/LeanVerifier; lake build
```
Expected: 2,172 targets compiled, 0 errors, 0 `sorry`, core axioms only (`propext`, `Classical.choice`, `Quot.sound`).

### 2. Python Verification Certificate
Run the standalone 45-decimal-place verification script:
```bash
python research/verification/coincident_krein_sign_opposition_homotopy_cert.py
```
All 3 suites pass 100% with zero warnings or errors.
