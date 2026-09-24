# FIXED_LAMBDA_LIMIT.md

## Phase 5: The $N \to \infty$ Limit at Fixed $\lambda$

To untangle the convergence, we first hold the prime cutoff $\lambda$ fixed and let the spectral dimension $N \to \infty$.

### Fixed Prime Data
For fixed $\lambda$, the explicit formula distribution $W$ is truncated to the interval $[-L/2, L/2]$ where $L = 2\log \lambda$. This means only a finite number of prime powers $p^m \le \lambda^2$ are active.
Because the prime data is strictly finite, the restricted Weil functional $QW_\lambda$ is bounded below on the full space $L^2([-L/2, L/2])$. 
Let $\varepsilon_\infty(\lambda)$ be the absolute minimum of $QW_\lambda$. 

### Convergence as $N \to \infty$
As the Fourier dimension $N \to \infty$, the space $E_N$ becomes dense in $L^2$. 
By the Rayleigh-Ritz principle for lower-bounded forms, the finite minimum eigenvalue $\varepsilon_N(\lambda)$ converges monotonically down to $\varepsilon_\infty(\lambda)$.
The finite eigenvector $\xi_N$ converges (in $L^2$) to the true ground state $\xi_\infty^{(\lambda)}$ of the truncated quadratic form.
Correspondingly, the finite determinant $\Xi_{\lambda,N}(z)$ converges locally uniformly to the Fourier transform of $\xi_\infty^{(\lambda)}$, which we denote $\Xi_\lambda(z)$.

**Verdict:** The limit $N \to \infty$ at fixed $\lambda$ is completely well-behaved and governed by standard compact/finite-rank approximation theory. The limit exists, the resulting operator is self-adjoint, and the determinant $\Xi_\lambda(z)$ is entire and strictly real-rooted. However, this limiting function $\Xi_\lambda(z)$ is merely a finite-prime artifact; it is not the Riemann $\Xi$ function.
