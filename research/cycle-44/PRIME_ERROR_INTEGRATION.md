# PRIME_ERROR_INTEGRATION.md

## Phase 10 & 20: Prime Error Integration and Representational Collapse

We separate the exact telescoping identity into its smooth and discrepancy components.
$$ \log n_k = S(\epsilon) - F_k - \theta(P_k) $$

### The Exact Decomposition
Substitute $F_k = F_{smooth} + F_{error}$:
$$ \log n_k = \left[ S(\epsilon) - F_{smooth} \right] - F_{error} - \left[ P_k + E_\theta(P_k) \right] $$

Let's evaluate the sizes of these error terms:
1. $E_\theta(P_k)$ is the raw prime-counting error evaluated at the endpoint. Its scale is precisely the boundary of the Riemann Hypothesis ($P^{1/2+\delta}$ vs larger unconditional bounds).
2. $F_{error} = \int_2^P E_\theta(t) K(t) dt$. As shown in `KERNEL_ANALYSIS.md`, this integral is a strongly damped smoothing operation. It is asymptotically strictly smaller than the endpoint error $E_\theta(P_k)$.

### The Collapse of the Phase Argument
Cycle 42 hypothesized that $F_k$ contained the hidden structural arithmetic variation that could shield Robin's inequality. 
The integration identity proves the exact opposite.
Because $F_{error} = o(E_\theta(P_k))$, the fractional phase sum $F_k$ is practically inert with respect to prime discrepancy!
The entire variation of $\log n_k$ is driven exactly, purely, and nakedly by the endpoint term $E_\theta(P_k)$.

**Conclusion:** The exact integration of the CA staircase proves that the discrete floor structure fails to absorb the prime-counting error. The floor mechanics collapse into a smooth secondary term $c \frac{P}{\log P}$ and a damped integral. The Robin criterion remains completely equivalent to the raw oscillation of $E_\theta(P_k)$, and the CA arithmetic provides zero structural shielding against it.
