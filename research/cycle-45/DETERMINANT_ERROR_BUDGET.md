# DETERMINANT_ERROR_BUDGET.md

## Phase 15 & 16: Determinant Error Budget and Euler Operator Error

We decompose the exact error between the finite approximant $\Xi_{\lambda,N}(z)$ and the target $\Xi(z)$.

### Error Decomposition
$$ \Xi_{\lambda,N}(z) - \Xi(z) = E_{truncate} + E_{dim} + E_{shift} $$
1. **$E_{truncate}$ (Finite Prime Cutoff):** The restriction of the Weil form to $[-L/2, L/2]$. This error scales exactly as the tail of the explicit formula for $t > \log \lambda$. This is unconditionally bounded by generic PNT error terms.
2. **$E_{dim}$ (Finite Spectral Dimension):** The error from representing $L^2([-L/2, L/2])$ using only $2N+1$ Fourier modes. This error decays exponentially fast in $N/\lambda$ for smooth test functions, thanks to spectral convergence.
3. **$E_{shift}$ (The Ground State Shift):** The error introduced by subtracting $\varepsilon_N I$ to force positivity. As proved in `FINITE_POSITIVITY.md`, if RH is false, $E_{shift}$ diverges massively, because $\varepsilon_N$ drops below zero and violently alters the ground state $\xi_N$.

### The Dominant Term
If RH is true, $E_{shift} \to 0$ and the error is dominated by the prime cutoff tail $E_{truncate}$.
If RH is false, $E_{shift}$ is the dominant term, overpowering the approximation and driving the limit to $F_{false}(z)$.

**Verdict:** Standard Euler product and Fourier truncation errors ($E_{truncate}$ and $E_{dim}$) are fully controllable via classical harmonic analysis. The single uncontrollable term in the entire error budget is $E_{shift}$, which algebraically encodes the exact Riemann Hypothesis.
