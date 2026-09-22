# Uniformity Bounds for Convergence

To guarantee that the zeroes of finite approximations converge to the zeroes of the limit function without escaping the critical line, we need strict uniform bounds.

## Dependence on Parameters

Let $\delta > 0$ be the width of a small vertical strip around the critical line, or a distance from a zero.
The uniform bound must control the error term $E(s) = F(s) - F_N(s)$ where $F$ is the limit and $F_N$ is the approximant.

*   **Dependence on $T$**: The density of zeroes grows as $\frac{T}{2\pi} \log(\frac{T}{2\pi})$. The uniform bound must decay faster than the spacing between zeroes, which is roughly $1/\log T$. Therefore, the error must be $o(1/\log T)$ uniformly.
*   **Dependence on $P$**: The truncation of the Euler product at $P$ leaves a remainder term that scales with $P^{-\sigma}$. For $\sigma = 1/2$, this error is $O(P^{-1/2})$, demanding exponentially large $P$ to achieve small errors.
*   **Dependence on $\delta$**: To ensure no zeroes lie outside the region $\Re(s) \in (1/2-\delta, 1/2+\delta)$, the bound required is typically proportional to $\delta$.
