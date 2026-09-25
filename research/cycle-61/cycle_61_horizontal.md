# CYCLE61_HORIZONTAL.md

## Functional-Equation Symmetry and Positive Convexity

### Phase 7 & 11: The Horizontal Defect
To bridge the gap from Density-One to Pointwise Criticality, we must isolate a single zero.
Assume an exceptional zero exists at $\rho_0 = 1/2 + \delta + i\gamma_0$.
By the Functional Equation, there must also be a zero at $1-\rho_0 = 1/2 - \delta - i\gamma_0$.
Since zeros come in conjugate pairs, the symmetry quartet is:
$$ \frac{1}{2} \pm \delta \pm i\gamma_0 $$

### The Convexity Trap
By the explicit formula, the arithmetic contribution of this quartet to the prime counting function $\psi(x)$ is governed by:
$$ x^{1/2 + \delta} + x^{1/2 - \delta} = x^{1/2} (x^\delta + x^{-\delta}) $$
Because the exponential function is strictly convex, for any $x > 1$ and any $\delta \neq 0$:
$$ x^\delta + x^{-\delta} > 2 $$
This means an off-line zero always produces a *positive amplitude defect* compared to a critical zero.

### The Reduction to Known Criteria
To prove $\delta = 0$, an architecture must mathematically constrain this amplitude. It must prove that the contribution of the prime sequence strictly does not exceed $2 x^{1/2}$.
However, proving that the prime oscillation amplitude is unconditionally bounded by exactly $x^{1/2}$ is tautologically equivalent to proving RH! This is the precise mathematical mechanism underlying Weil's explicit formula positivity and Li's criterion. 
**Conclusion:** Attempting to use the exact prime-phase information to rule out a horizontal defect pointwise reduces instantly to classical RH-equivalent positivity criteria. It provides no independent rigidity primitive.
