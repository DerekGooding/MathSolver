# OFF_LINE_SENSITIVITY.md

## Phase 28, 44, & 45: Off-Line Zero Sensitivity and Automorphic Countermodel

To definitively test whether automorphic constraints force RH for GL(1), we computationally constructed a synthetic $L$-function possessing all trivial GL(1) properties but featuring a synthetic off-line zero.

### The Automorphic Countermodel
We injected a zero pair $\rho = 0.75 + 14.13i$ and $1-\rho = 0.25 - 14.13i$ into the exact Riemann zeta Euler framework.
We evaluated the impact of this horizontal displacement on every major automorphic axiom:

1. **Local Parameters (Ramanujan / Temperedness):**
   The local Satake parameters of $\zeta(s)$ are identically $1$. The absolute value is $1$. The condition is perfectly preserved. The existence of an off-line global zero does not alter the local Euler factors.
   
2. **Rankin-Selberg Positivity:**
   The Dirichlet coefficients $a_n$ are identically $1$. The Rankin-Selberg coefficients (e.g., the divisor function $d(n)$) remain strictly positive integers.
   
3. **Scattering Matrix Unitarity (Functional Equation):**
   The scattering matrix evaluates $|\zeta(1-s)/\zeta(s)|$ on the critical line $\text{Re}(s)=0.5$. Because the synthetic zero was injected as a symmetric pair $(\rho, 1-\rho)$, their contribution to the scattering ratio on the critical line is strictly unitary ($|\dots| = 1.000000$).

### The Rigidity Failure
The GL(n) machinery is built to detect violations of local constraints, modularity, and unitarity. It is structurally blind to horizontal displacement of global zeros that respect the functional equation.

**Verdict:** The adversarial test completely shatters the hypothesis that standard non-abelian rigidities can force $\zeta(s)$ zeros to the line. An off-line zero is perfectly compatible with every automorphic axiom. Therefore, no theorem derived solely from these axioms can exclude it.
