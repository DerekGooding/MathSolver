# POLYMATH_MECHANISM.md: How the Polymath 15 Upper Bound Works

## Overview

The Polymath 15 project established Lambda <= C (approximately 0.22) by proving that H_C
has no complex zeros. The argument decomposes the complex plane into three regions and
handles each separately.

---

## The Core Goal

Show: for t = t_0 (approximately 0.22), H_{t_0}(x + iy) != 0 for all y != 0.

Since H_{t_0} is entire and real on the real axis, complex zeros must come in conjugate pairs.
It suffices to show H_{t_0}(x + iy) != 0 for y > 0.

---

## The Three-Region Decomposition

### Region 1: Large |y| (Outer Region in y)

**Claim:** For y >= y_0 (some explicit y_0 > 0), H_{t_0}(x + iy) != 0 for all real x.

**Mechanism:** For large y, e^{t_0 u^2} Phi(u) e^{-yu} decays very rapidly (the cosine
integral is dominated by the rapid oscillation and the Phi decay). The function H_t(x+iy)
can be bounded below in absolute value by its leading asymptotic term minus error terms.
Specifically:

  |H_t(x + iy)| >= |leading_term(x, y, t)| - |error(x, y, t)|

For y >= y_0, the leading term dominates and the bound is positive.

**Integer-square structure:** Phi(u) = sum_n f(n, u) where f involves n^2. The dominant
term for large y comes from n = 1 (the smallest integer square). The gap between n=1 and n=2
terms (which is the gap between 1^2=1 and 2^2=4) creates a "spectral gap" that quantitatively
controls the leading term vs. error ratio.

**Dependency on t_0:** The threshold y_0 decreases as t_0 increases. For t_0 = 0, the
leading-term analysis fails because Phi itself has no spectral gap (or rather, the Gaussian
factor e^{t_0 u^2} that creates separation is absent). This is one reason the method cannot
reach t_0 = 0.

---

### Region 2: Large |x|, Moderate y (Outer Region in x)

**Claim:** For x with |x| >= X_0, 0 < y <= y_0, H_{t_0}(x + iy) != 0.

**Mechanism:** For large |x|, H_t(x + iy) can be bounded using the explicit Fourier representation:
H_t(x + iy) = integral_0^{inf} e^{tu^2} Phi(u) e^{-yu} cos(xu) du.

For large |x|, the cosine integral has rapid oscillation. The function e^{tu^2} Phi(u) e^{-yu}
is positive and well-controlled, and by the Riemann-Lebesgue lemma the integral tends to 0.
But for the nonvanishing proof, a more quantitative estimate is needed.

The Polymath approach uses the fact that H_t(x + iy) is approximately a Gaussian (in x) for
large t, times the leading-order theta contribution. For large x, the Gaussian factor dominates.

**Dependency on t_0:** The Gaussian-like decay in x is driven by the e^{tu^2} factor. As
t -> 0, the Gaussian suppression weakens and the large-x region requires more work.

---

### Region 3: Compact Region (Inner Region)

**The numerically handled region:**

For |x| <= X_0 and 0 < y <= y_0, a FINITE NUMERICAL COMPUTATION is performed.

The computation:
1. Evaluates H_{t_0}(x + iy) at a fine grid of points (x, y) in the inner region.
2. Uses interval arithmetic (or verified floating-point computation) to prove |H_{t_0}(x+iy)| > 0
   at each grid point.
3. Uses a Lipschitz/continuity bound between grid points to cover the entire region.

The computation is RIGOROUS: the error bounds are certified, not estimated.

**Dependency on t_0:** As t_0 decreases, the inner region may need to be LARGER (y_0 and X_0
increase), and the function H_{t_0} may have zeros closer to the real axis (since at t=0 it
might have complex zeros). The numerical computation becomes more intensive and less certifiable
as t_0 -> 0.

---

## The Logical Chain

    [Region 1 analytic bound] AND [Region 2 analytic bound] AND [Region 3 numerical verification]
    =>
    H_{t_0}(x + iy) != 0 for all x in R, y > 0
    =>
    H_{t_0} has only real zeros
    =>
    Lambda <= t_0.

---

## What Controls the Threshold t_0

The threshold t_0 (approximately 0.22 in Polymath 15) is determined by:
1. The quality of the analytic bounds in Regions 1 and 2.
2. The computational power available for Region 3.
3. The rigorous error estimates in Region 3.

Improvements from Polymath 15 (t_0 ~ 0.22) to subsequent bounds (t_0 ~ 0.2):
- Better analytic estimates using more terms of the theta series.
- Extended numerical computation (more zeros verified = smaller inner region at given t_0).
- Better rigorous error bounds in the computation.

---

## The Exact Role of Integer Squares

The integer-square sequence {n^2} enters via Phi(u) = sum_n f(n, u). The key places:
- The spectral gap (n=1 vs. n=2 terms) in Region 1 bounds.
- The rate of decay of Phi (determined by pi*n^2) in the Gaussian factors.
- The modular symmetry of the theta function (which gives the functional equation).

**What is generic:** The three-region decomposition strategy is generic for functions of the
form integral e^{tu^2} K(u) cos(zu) du.

**What is specific to Phi:** The exact values of n^2, the modular symmetry, and the specific
decay rate pi*n^2*e^{4u} that makes Region 1 bounds effective. A generic kernel K with
similar decay might give different threshold constants.

---

## Why the Method Cannot Reach t = 0

At t = 0:
- Region 1 (y >= y_0): the bound requires the leading term of H_0(x+iy) to dominate. For H_0 = Xi,
  the leading-term analysis becomes the question of whether Xi has zeros -- i.e., whether zeros
  have large imaginary part. This is NOT known unconditionally (complex zeros of Xi with large
  imaginary part would correspond to off-line zeros of zeta with large imaginary parts, which
  are consistent with current knowledge).
- Region 3 (inner region): The numerical verification of H_0(x+iy) != 0 in the inner region
  IS equivalent to verifying that Xi has no complex zeros with |y| <= y_0 and |x| <= X_0.
  This is a numerical RH verification in a specific range.

At t = t_0 > 0: the Gaussian factor e^{t_0 u^2} suppresses the high-frequency components,
creating a "regularized" version of Xi. As t_0 -> 0, this regularization disappears, and the
problem reverts to Xi itself.

**The exact failure mode:** The analytic bound in Region 1 requires:

    |H_t(x + iy)|   (at t = t_0 > 0) >= (leading_term - error_terms) > 0

For t = 0, the leading term is no longer dominant unless the zeros of Xi already satisfy
Re(zero) < y_0 (i.e., unless RH holds for the specific region). The bound becomes circular:
showing H_0 has no complex zeros requires knowing H_0 has no complex zeros.
