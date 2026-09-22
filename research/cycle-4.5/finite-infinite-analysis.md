# Finite-to-Infinite Analysis and The Three-Way Distinction

## 1. Categorization of the Bridge

Based on the rigorous audit, we classify the Cycle 4 Li-Hankel / Nyman-Beurling bridge as follows:

**Category B: Finite-dimensional correspondence** (that fails in the limit).

While the infinite-dimensional analytic equivalence (Category A) holds—Burnol proved that the Weil functional equals the Nyman-Beurling inner product up to a specific operator—the attempt to discretize this into a finite quantitative theorem (Category C) fails.

## 2. Why the Finite-to-Infinite Limit Fails

The failure occurs specifically because the limit $N \to \infty$ (the dimension of the Nyman-Beurling approximation) and the limit $P \to \infty$ (the prime cutoff) cannot be locked together as $P = N$.

To preserve the spectral properties (specifically the inverse $G_N^{-1}$ required for the Báez-Duarte distance), the perturbation must be smaller than the smallest singular value:
$$ \| \Delta_{N,P} \| \ll \sigma_{\min}(G_N) $$
Since $\sigma_{\min}(G_N) \sim e^{-c N}$ and $\| \Delta_{N,P} \| \sim P^{-1/2}$, we require:
$$ P^{-1/2} \ll e^{-c N} \implies P \gg e^{2c N} $$

This means the prime truncation cutoff $P$ must grow *exponentially* faster than the dimension $N$ of the Nyman-Beurling matrix just to maintain a stable approximation.
If $P$ grows slower than this, the finite matrix $G_{N,P}$ is mathematically valid, positive definite, and computationally constructible, but it provides **zero information** about the Nyman-Beurling closure problem in the infinite-dimensional Hilbert space.

## 3. Does the Prime Structure Add Information?

The most important question from the audit: 
*Does the finite-prime structure give us information that an arbitrary finite Nyman-Beurling approximation does not have?*

**NO.** 
The exact prime evaluation merely offers a different way to compute the entries of the Gram matrix. But because the Gram matrix is inherently ill-conditioned, computing its entries via a truncated asymptotic prime series introduces polynomial errors. An arbitrary Nyman-Beurling approximation (computed using exact arithmetic or high-precision gcd formulas) is strictly vastly superior because it avoids the $O(P^{-1/2})$ prime truncation noise.

The proposed bridge is a numerical downgrade. It takes a theoretically exact Nyman-Beurling matrix and injects massive prime-truncation noise into it, destroying its spectral properties. It does not introduce any new rigidity.
