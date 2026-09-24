# SELF_ADJOINTNESS_AUDIT.md

## Phase 2: Audit the Self-Adjointness Claim

The authors state that the finite operator $D_{\log}^{(\lambda,N)}$ is self-adjoint *under the assumption* that the smallest eigenvalue $\varepsilon_N$ is simple and the corresponding eigenvector $\xi_N$ is even. 

### Is $\varepsilon_N$ unconditionally simple and even?
1. **Simplicity:** For a generic Hermitian matrix, eigenvalues do not cross (Wigner-von Neumann theorem). Since $QW_\lambda^N$ depends smoothly on $\lambda$, eigenvalues will be simple almost everywhere. However, without a strict positivity-preserving property (like the Perron-Frobenius theorem for matrices with strictly positive entries), one cannot unconditionally rule out accidental degeneracies at specific values of $\lambda$.
2. **Parity (Evenness):** The Weil quadratic form is invariant under $x \mapsto -x$ due to the symmetry of the explicit formula. Thus, $QW_\lambda^N$ commutes with the parity operator, meaning its non-degenerate eigenvectors must have definite parity (either strictly even or strictly odd).
3. **Ground State Parity:** Does the absolute minimum energy state have even parity? In continuous local Schrödinger operators, the ground state is always nodeless and hence even. $QW_\lambda^N$, however, is a non-local integral operator derived from primes. While numerically it appears to always be even, a rigorous proof would require demonstrating that the off-diagonal terms of the Weil form satisfy specific sign conditions.

**Verdict:** The self-adjointness of the finite approximants relies on properties of the finite Weil matrix that are generically true and numerically overwhelming, but which currently lack a rigorous unconditional proof. However, this is a minor technical gap compared to the massive circularity hidden in the limit theorem (see Phase 3).
