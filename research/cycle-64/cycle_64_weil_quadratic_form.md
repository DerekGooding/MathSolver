# Cycle 64: The Weil Positivity Quadratic Form — Structure Audit

## What Weil Positivity Is

The Guinand-Weil explicit formula, for a Schwartz test function $\phi$, reads:

$$
W(\phi) = \phi(0)\log\pi + \sum_{p \text{ prime}}\sum_{k=1}^\infty \frac{\log p}{p^{k/2}}\bigl[\phi(k\log p) + \phi(-k\log p)\bigr] - \sum_\rho \phi(\gamma_\rho) - \phi(-\gamma_\rho)
$$

where $\rho = 1/2 + i\gamma_\rho$ ranges over non-trivial zeros.

**Theorem (Weil 1952; Bombieri reformulation):** $W(\phi) \geq 0$ for all admissible $\phi \geq 0$ if and only if the Riemann Hypothesis holds.

## Why This Is a Hard Signed Distribution

$W(\phi)$ is the difference between a prime-arithmetic term (positive by definition for $\phi \geq 0$) and a spectral term (sum over zeros). The RHS depends on *exact cancellation* between these two sides:

- If all zeros are on the critical line, the spectral term is controlled by the oscillatory prime sums: they cancel up to the square-root.
- If one zero drifts to $\sigma = 1/2 + \delta$, the spectral term for that zero grows as $\sim X^\delta$ — faster than prime side can absorb.

This means:
1. Proving $W(\phi) \geq 0$ **requires controlling the prime side to $O(X^{1/2})$ precision**.
2. That precision IS the Riemann Hypothesis.

## Li's Criterion as a Special Case

Li's criterion $\lambda_n > 0\ \forall n \geq 1$ is exactly $W(f_n) \geq 0$ for the polynomial family $f_n(t) = t^n e^{-t}$. 

From our computations:

| $n$ | $\lambda_n$ (pure zeros) | Growth ratio $\lambda_n / (n \log n)$ |
|-----|--------------------------|---------------------------------------|
| 5   | 0.397                    | 0.049                                 |
| 10  | 1.566                    | 0.068                                 |
| 20  | 5.919                    | 0.099                                 |
| 30  | 12.152                   | 0.119                                 |

The growth is $\sim c \cdot n \log n$ (Maslanka 2004), which matches the prediction from the Euler-Maclaurin formula for the zero sum.

## The Signed Obstruction — Detailed

The Li coefficients can be written via the explicit formula as:

$$
\lambda_n = \frac{1}{2}n(n-1)B_1 + \text{prime contributions} - \text{spectral contributions}
$$

where $B_1$ involves $\log(4\pi) + \gamma - 2$ and prime contributions arise from $\sum_{p,k} \frac{(\log p)^n \log p}{p^{k/2}}$.

To prove $\lambda_n > 0$ unconditionally:
- The prime term is **positive** but **analytically opaque**: it requires controlling $\sum_{p \leq X} \log^n p \cdot p^{-1/2}$ to precision $\ll X^{1/2}$
- This precision level requires $\psi(X) - X = O(X^{1/2+\epsilon})$ — which is RH.

No Selberg sieve, Brun–Titchmarsh, or zero-free-region bound achieves this.

## The Quadratic Form Decomposition

The Weil distribution defines a Hermitian form on test functions via:
$$
B(\phi, \psi) = W(\phi * \psi^\vee) = \sum_\rho \hat\phi(\rho)\overline{\hat\psi(\rho)}
$$

This is automatically Hermitian and formally positive semi-definite. The eigenvalues of the associated operator are exactly $|\hat\phi(\rho)|^2$ for each zero $\rho$.

**Critical distinction:** This sum-of-squares formula is trivially non-negative ($\sum |a_\rho|^2 \geq 0$). It does not encode RH.

RH is encoded in the **other representation** of $W$: as a prime-side distribution. The equivalence between these two representations is the explicit formula itself — and proving the prime-side is non-negative is exactly RH.

## Why No Majorant Exists Without RH

A positive-definite arithmetic majorant $Q(\phi) \geq W(\phi)$ with $Q(\phi) \geq 0$ unconditionally would require:

$$
\sum_{p,k} \frac{\log p}{p^{k/2}} [\phi(k\log p) + \phi(-k\log p)] \geq 2\sum_\rho \phi(\gamma_\rho) - C\|\phi\|
$$

The right side involves a sum over an infinite sequence with no known unconditional upper bound better than $O(X)$ (trivial). Improving to $O(X^{1/2})$ is RH.

**This is the irreducible barrier.**
