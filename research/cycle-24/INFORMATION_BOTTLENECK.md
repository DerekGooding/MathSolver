# Information Bottleneck in L-Function Axiomatics

Research Cycle 24 focuses on the "information bottleneck" that forces all non-trivial zeroes of an L-function onto the critical line. By isolating the information provided by each of the Selberg class axioms, we determine where this bottleneck occurs.

## Axiomatic Information Content

### 1. The Functional Equation
The functional equation provides a symmetry between $s$ and $1-s$. 
- **Information**: It restricts the zeroes to be symmetric about the critical line $\Re(s) = 1/2$. It does *not* force them onto the line, as seen in the Davenport-Heilbronn countermodel.

### 2. The Euler Product
The Euler product encodes the fundamental theorem of arithmetic.
- **Information**: It ensures non-vanishing in the half-plane $\Re(s) > 1$. When combined with the functional equation, it creates a rigid structure that heavily restricts the location of zeroes.

### 3. The Ramanujan Conjecture
The Ramanujan conjecture bounds the coefficients of the Dirichlet series.
- **Information**: It controls the growth of the function and prevents the Euler product from introducing artificial poles or zeroes near the critical strip's edges.

## The Bottleneck: Unifying Symmetry and Multiplicativity
The minimal synthetic L-function attempts to pass through this bottleneck by satisfying the functional equation and possessing an Euler product over a Beurling generalized prime system. 

If the Beurling system's integer counting function $N_{\mathcal{B}}(x) = c x + O(x^{\theta})$ has an error term where $\theta$ is too large, the analytic continuation is obstructed or the zeroes spill off the critical line. The true bottleneck for the Riemann Hypothesis lies in the precise quasi-periodic interference pattern between the primes, forcing a rigid cancellation that prevents off-line zeroes.
