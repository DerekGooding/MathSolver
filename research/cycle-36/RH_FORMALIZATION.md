# RH_FORMALIZATION.md

## Exact Mathematical Target

### The Continuous Formulation (Riemann, 1859)
- **Statement:** For all $s \in \mathbb{C}$ such that $0 < \Re(s) < 1$ and $\zeta(s) = 0$, $\Re(s) = 1/2$.
- **Quantifier Structure:** Universal over $\mathbb{C}$. Not directly arithmetic.
- **Exposes Complex Analysis:** Yes.

### The Arithmetic Formulation (Lagarias, 2002)
- **Statement:** For all integer $n \ge 1$, $\sigma(n) \le H_n + e^{H_n} \log H_n$, where $H_n = \sum_{k=1}^n \frac{1}{k}$ and $\sigma(n)$ is the sum of divisors.
- **Quantifier Structure:** $\forall n \in \mathbb{N}$, bounded arithmetic predicate. Logically $\Pi_1^0$.
- **Exposes Complex Analysis:** No. Purely discrete arithmetic.

### The Analytic Metric Formulation (Weil, 1952)
- **Statement:** For all admissible test functions $f \in C_c^\infty(0,\infty)$, the explicit formula quadratic form $W(f) \ge 0$.
- **Quantifier Structure:** Universal over a function space.
- **Exposes Complex Analysis:** Yes.

### The Discrete Sequence Formulation (Li, 1997)
- **Statement:** For all integers $n \ge 1$, $\lambda_n > 0$, where $\lambda_n$ is the $n$-th Taylor coefficient of $\xi(1/(1-z))$ at $z=0$.
- **Quantifier Structure:** $\forall n \in \mathbb{N}$. Logically $\Pi_1^0$ if computing $\lambda_n$ is recursive.
- **Exposes Complex Analysis:** No in statement, Yes in the definition of $\lambda_n$.

### The Heat Flow Formulation (de Bruijn-Newman, 1950, 1976)
- **Statement:** The constant $\Lambda \le 0$.
- **Quantifier Structure:** Single real inequality.
- **Exposes Complex Analysis:** Yes.

**Primary Chosen Formalization for Audit:** The Lagarias Criterion, because it provides the strictest separation between the mathematical truth (discrete arithmetic) and the known proof mechanisms (complex analysis).
