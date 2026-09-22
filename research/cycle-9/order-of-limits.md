# Order of Limits in Convergence

The convergence of finite approximations to the infinite Riemann zeta function or general L-functions involves several parameters:
*   $N$: Number of terms in partial sums or Euler products.
*   $P$: Prime cutoff for Euler products.
*   $T$: Height in the critical strip (imaginary part).
*   $L$: Degree of the L-function (or some truncation degree).

Taking these limits to infinity in different orders can produce profoundly different behaviors, representing a significant obstruction in finite-to-infinite extrapolation.

## Variations by Order

1.  **$\lim_{N \to \infty} \lim_{T \to \infty}$ vs. $\lim_{T \to \infty} \lim_{N \to \infty}$**:
    When fixing $N$ and letting $T \to \infty$, the finite Dirichlet polynomial $\sum_{n=1}^N n^{-s}$ will have zeroes that eventually deviate from the critical line. Taking the limit $N \to \infty$ afterwards requires delicate bounds. Reversing the order gives the standard zeta function which ostensibly has zeroes on the line (Riemann Hypothesis), but the analytic properties are fundamentally altered.

2.  **$\lim_{P \to \infty}$ and $\lim_{N \to \infty}$**:
    The Euler product truncated at prime $P$ and the Dirichlet sum truncated at $N$ agree if $N$ contains only prime factors up to $P$. Mismatched limits can lead to spurious zeroes outside the critical strip, violating the expected zero-free regions.
