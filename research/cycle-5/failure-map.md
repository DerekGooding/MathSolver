# Failure Map of Riemann Hypothesis Approaches

## 1. Positivity
- **Mechanism Attempted:** Constructing positivity conditions on specific integrals or series (e.g., Weil's explicit formula).
- **Exact Failure Mode:** Positivity often only holds on the critical line. When generalized, the non-negativity of the associated distributions breaks down unless one already assumes the Riemann Hypothesis. Attempts to use positive definite functions fail because the required test functions cannot simultaneously satisfy the support conditions and positivity without circular logic.

## 2. Prime Bounds
- **Mechanism Attempted:** Using tight bounds on prime counting functions (like $\psi(x)$ or $\pi(x)$) to force the zeros onto the critical line.
- **Exact Failure Mode:** The error term in the Prime Number Theorem is inherently tied to the supremum of the real parts of the zeros. Bounding the error term directly requires knowing the zero distribution, leading to a circular argument. Methods to unconditionally bound primes inevitably introduce errors larger than $O(x^{1/2+\epsilon})$.

## 3. Finite Spectral Approximation
- **Mechanism Attempted:** Approximating the hypothetical Hilbert-Polya operator with finite-dimensional matrices whose eigenvalues correspond to the lowest zeros.
- **Exact Failure Mode:** Truncated operators do not preserve the symmetry required for all eigenvalues to be real. The convergence of the finite spectrum to the infinite spectrum fails because the domain of the self-adjoint extension is highly sensitive; small perturbations in the finite approximation cause eigenvalues to scatter off the real line.

## 4. Nyman-Beurling
- **Mechanism Attempted:** Formulating RH as the density of a set of functions (e.g., fractional part functions) in a specific Hilbert space ($L^2(0,1)$).
- **Exact Failure Mode:** While theoretically sound, constructing explicit approximating sequences (Báez-Duarte) yields Gram matrices that are exponentially ill-conditioned. The distance to the indicator function can be made arbitrarily small in theory, but any constructive approach requires extreme precision that effectively obscures the location of zeros, making bounds impossible to compute unconditionally.

## 5. Li Coefficients
- **Mechanism Attempted:** The sequence of Li coefficients $\lambda_n$ being non-negative is equivalent to RH.
- **Exact Failure Mode:** The coefficients $\lambda_n$ can be computed using a sum over zeros or via a Taylor expansion of the $\xi$-function. However, proving $\lambda_n \ge 0$ for all $n$ requires extreme precision. The asymptotic behavior of $\lambda_n$ is dominated by the terms corresponding to zeros close to the critical line, and without already knowing their distribution, isolating the positivity of the sum is intractable.

## 6. Hilbert-Polya Finite Matrices
- **Mechanism Attempted:** Constructing a sequence of finite Hermitian matrices whose characteristic polynomials approximate the Riemann $\xi$ function.
- **Exact Failure Mode:** The classical orthogonal polynomials that arise in such constructions (like Jensen polynomials) only guarantee reality of roots for finite degrees. When taking the limit, the polynomials converge to a function that may have non-real roots (or off-line zeros). The limiting process does not uniformly preserve the reality of zeros.

## 7. Random Matrix Theory
- **Mechanism Attempted:** Modeling the zeros of the zeta function using the eigenvalues of large random matrices (e.g., GUE).
- **Exact Failure Mode:** RMT provides remarkable statistical predictions for the local spacing of zeros and moments of the zeta function. However, it is an asymptotic and statistical model. It inherently cannot rule out the existence of a measure-zero set of zeros off the critical line. It describes the "bulk" behavior but fails to impose the rigid algebraic structure needed for an absolute global constraint.
