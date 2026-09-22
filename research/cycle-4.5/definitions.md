# Definitions for Nyman-Beurling and Weil Gram Matrix Analysis

## 1. The Space $L^2(0,1)$
We work in the Hilbert space $L^2(0,1)$ equipped with the standard inner product:
$$ \langle f, g \rangle = \int_0^1 f(x) \overline{g(x)} dx $$

## 2. Nyman-Beurling-Báez-Duarte Basis Functions
For an integer $k \ge 1$, we define the functions:
$$ e_k(x) = \rho\left(\frac{1}{k x}\right) $$
where $\rho(y) = y - \lfloor y \rfloor$ is the fractional part function.
By the Nyman-Beurling criterion, the Riemann Hypothesis is true if and only if the constant function $1$ belongs to the closure of the linear span of $\{ e_k \}_{k=1}^\infty$ in $L^2(0,1)$.

## 3. The Bez-Duarte Gram Matrix $G_N$
For a given integer $N \ge 1$, the standard Bez-Duarte Gram matrix $G_N$ is the $N \times N$ matrix with entries:
$$ [G_N]_{k, j} = \langle e_k, e_j \rangle = \int_0^1 \rho\left(\frac{1}{kx}\right) \rho\left(\frac{1}{jx}\right) dx $$
for $1 \le k, j \le N$.

## 4. Projection Operator
Let $V_N = \text{span}\{ e_1, e_2, \dots, e_N \}$. The orthogonal projection operator onto $V_N$ is denoted by $P_N: L^2(0,1) \to V_N$. The distance squared from the constant function $1$ to $V_N$ is given by $d_N^2 = 1 - \mathbf{c}_N^T G_N^{-1} \mathbf{c}_N$, where $[\mathbf{c}_N]_k = \langle 1, e_k \rangle$.

## 5. Weil Explicit Formula and Parameters $N, P, L$
The Weil Explicit Formula connects sums over the non-trivial zeros $\gamma$ of the Riemann zeta function to sums over prime powers. 
- **$N$**: The dimension of the basis space or cutoff for the Gram matrix / test functions.
- **$P$**: A truncation parameter for primes. A "finite-prime perturbed Weil-Gram matrix" restricts the sum over prime powers $p^k \le P$.
- **$L$**: The length scale or support parameter for the test functions $A_L(T)$ used in the Weil explicit formula (often related to the Mellin transform support).

## 6. Test Functions $A_L(T)$
For the Weil Explicit Formula, we evaluate an integral using test functions $A_L(T)$. A typical choice in this context is related to the Mellin transform of the fractional part functions or mollifiers supported in a bounded interval, with $L$ denoting the scale factor.
