# FUNCTIONAL_EQUATION_RECOVERY.md

## Phase 17 & 18: Functional Equation and Zero Correspondence

How does the finite operator "know" the functional equation?

### Operator Symmetry
The explicit formula distribution is exactly symmetric under $x \mapsto -x$, which corresponds to the functional equation $s \leftrightarrow 1-s$ (or $z \leftrightarrow -z$ for the $\Xi$ function).
Because the finite Weil matrix $QW_\lambda^N$ is built using a symmetric basis $V_k, V_{-k}$ and a symmetric interval $[-L/2, L/2]$, the matrix inherits this symmetry perfectly. 
Thus, the finite eigenvectors have strict parity (even or odd). 

### Real Zeros vs Geometric Identity
Because the ground state $\xi_N$ is chosen to be even, its Fourier transform $\Xi_{\lambda,N}(z)$ is strictly an even function:
$$ \Xi_{\lambda,N}(z) = \Xi_{\lambda,N}(-z) $$
Therefore, the finite approximants obey the functional equation *exactly* for every finite $N$ and $\lambda$.

### The Limitation
The exact functional equation symmetry is a trivial consequence of building the operator using symmetric boundary conditions. It guarantees the zeros are symmetric about the origin. But as we proved in `FINITE_POSITIVITY.md`, a real-rooted even entire function is not necessarily the Riemann $\Xi$ function. 

**Verdict:** The functional equation is rigorously and exactly recovered in the finite operators because parity symmetry is manually enforced. However, this symmetry does not confer zero localization (RH) because false Riemann hypotheses can also possess exact functional equations (e.g., linear combinations of L-functions).
