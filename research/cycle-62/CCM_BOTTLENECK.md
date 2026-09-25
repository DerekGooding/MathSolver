# CCM_BOTTLENECK.md

## The CCM Zeta Spectral Triple Bottleneck

### 1. The Theorem CCM Needs
To complete the proof of RH, the program requires:
**The locally uniform convergence of the regularized determinants $\det_{\mathrm{reg}}(D_{\lambda, N} - z)$ to $C \cdot \Xi(z)$ on compact subsets of $\mathbb{C}$ as $\lambda, N \to \infty$.**

### 2. What is Already Proved
- The finite operators $D_{\lambda, N}$ are self-adjoint (using Carathéodory-Fejér Toeplitz compression).
- The low eigenvalues numerically coincide with the low Riemann zeros.
- The trace formulas of the operators match the Guinand-Weil explicit formula on suitable test functions.

### 3. The Smallest Missing Estimate
Because the operator relies on primes $p \le \lambda^2$, the regularized determinant explicitly factors as $\Xi(z) \cdot P_{\lambda}(z)$, where $P_\lambda(z)$ is the truncated prime tail error.
The smallest missing estimate is the pointwise supremum bound:
$$ \sup_{z \in K} \left| \sum_{p > \lambda^2} \frac{\log p}{p^{1/2 + iz}} \right| \to 0 \quad \text{as } \lambda \to \infty $$

### 4. Do Current 2026 Results Imply It?
No. Current 2026 results (Guth-Maynard) are $L^2$/$L^{2k}$ mean-value bounds. The convergence requires an $L^\infty$ supremum bound, which zero-density estimates mathematically cannot provide.

### 5. Is the Estimate RH-Equivalent?
**Yes.** Proving that the truncated prime sum converges uniformly on the critical line is tautologically equivalent to proving RH. The requirement that the operator determinant converges to exactly $\Xi(z)$ is mathematically isomorphic to proving that the global Weil trace quadratic form is positive-definite. 

### 6. Target for Cycle 63
The CCM Spectral Triple program perfectly geometrically reformulates the explicit formula, but it provides no new arithmetic primitive to cross the prime-tail bottleneck. 
The absolute last remaining mathematical structure known to successfully bridge this gap is Deligne's geometric proof for finite fields. 
**Cycle 63 Target:** The Weil-to-Riemann Translation Barrier. Isolate the exact geometric cohomological invariant that Deligne used to bypass the prime-tail obstruction over finite fields, and formally prove why that absolute geometry does not lift to $\mathrm{Spec}(\mathbb{Z})$.
