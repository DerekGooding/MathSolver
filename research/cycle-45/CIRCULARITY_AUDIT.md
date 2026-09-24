# CIRCULARITY_AUDIT.md

## Phase 39, 45, & 46: The Exact Logical Dependency Graph and Circularity Confirmation

We can now construct the exact dependency graph of the Zeta Spectral Triples program.

1. **Finite Arithmetic Inputs $\to$ $QW_\lambda$**: PROVED (via explicit formula).
2. **Finite Eigenvalue Exists ($\varepsilon_N$)**: PROVED (finite Hermitian matrix).
3. **$\varepsilon_N$ Simple and Even**: ASSUMED/NUMERICAL (highly generic but structurally unproved).
4. **Shifted Positivity ($Q_{shifted} \ge 0$)**: PROVED (algebraic tautology by shifting by minimum).
5. **Real Finite Spectrum**: PROVED (Carathéodory-Fejér theory on positive Toeplitz forms).
6. **Limit $N \to \infty$ Exists**: PROVED (standard finite-rank approximation).
7. **Limit Operator is Self-Adjoint**: PROVED (strong resolvent convergence of positive forms).
8. **Limit Determinant is $\Xi(z)$**: **RH-EQUIVALENT.**

### The Circularity
Step 8 requires the shifted ground state $\xi_N$ to converge to the canonical scaling state that yields $\Xi(z)$. 
This occurs if and only if the unshifted quadratic form has a global minimum of exactly 0.
If RH is false, the unshifted form has a negative minimum ($\varepsilon_\infty < 0$). In this case, Steps 4, 5, 6, and 7 remain perfectly valid! The sequence of finite operators successfully converges to a self-adjoint limit operator whose determinant is strictly real-rooted.
However, because the ground state fell into the negative subspace, that limit determinant is $F_{false}(z)$, not $\Xi(z)$.
Therefore, the statement "The finite operators converge to the correct limit $\Xi(z)$" is absolutely mathematically identical to the statement "The unshifted form has no negative minimum."
This is precisely global Weil Positivity.

**Verdict (Outcome G):** CIRCULARITY CONFIRMED. The Zeta Spectral Triples perfectly mask the Weil Positivity obstruction inside the unproved convergence target. The construction is a flawless representation of the explicit formula but does not provide an independent theorem to escape the Cycle 31 obstruction.
