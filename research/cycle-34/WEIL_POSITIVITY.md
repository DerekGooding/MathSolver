# WEIL_POSITIVITY.md: The Formal Singularity

## Phase 2: Precise Definition

Weil's criterion for the Riemann Hypothesis provides an exact, rigorous algebraic translation of horizontal zero localization into functional analysis.

### The Explicit Formula Quadratic Form
Let $f \in C_c^\infty(0, \infty)$ (smooth functions with compact support on the positive reals). 
Define the convolution-like involution:
$$ \tilde{f}(x) = \frac{1}{x} \overline{f(1/x)} $$
and the combined function $g = f \ast \tilde{f}$.

The Riemann-Weil explicit formula evaluates the sum over the non-trivial zeros $\rho$:
$$ W(f) = \sum_{\rho} \hat{g}(\rho) $$
where $W(f)$ can be computed purely arithmetically without knowing the zeros, using the prime terms:
$$ W(f) = \int_0^\infty g(x) dx + \int_0^\infty g(x) x^{-1} dx - \sum_{n,p} \frac{\log p}{p^{n/2}} \left( g(p^n) + g(p^{-n}) \right) + \text{archimedean term} $$

### The Positivity Statement
Weil Positivity is the statement that for all admissible test functions $f$:
$$ W(f) \ge 0 $$

### The Exact Equivalence
**Theorem (Weil, 1952):** The Riemann Hypothesis is true **if and only if** $W(f) \ge 0$ for all admissible test functions $f$.
- **$RH \implies$ Weil Positivity:** If RH is true, $\rho = 1/2 + i\gamma$. The terms in the sum become $\hat{g}(1/2 + i\gamma) = |\hat{f}(1/2 + i\gamma)|^2 \ge 0$. A sum of non-negative reals is non-negative.
- **Weil Positivity $\implies RH$:** If $W(f) \ge 0$, then the distribution $\sum \delta_\rho$ is positive-definite, which analytically forces all $\rho$ to lie on the line $\Re(s)=1/2$.

**Conclusion:** Weil Positivity is not an approximation of RH. It is the exact translation of RH into the language of inner products, quadratic forms, and metrics. Any architecture attempting to prove a metric space is positive-definite using the explicit formula is doing exactly Weil Positivity.
