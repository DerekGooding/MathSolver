# Further Counterexamples

## Approximants with Zeroes on the Line, Limit Off the Line

Consider a hypothetical setup where $g_N(s)$ are finite Dirichlet polynomials. It's known from the work of Turán that if certain finite partial sums of the zeta function had no zeroes in $\Re(s) > 1$, it would imply the Riemann Hypothesis.

However, Montgomery demonstrated that the partial sums $\sum_{n=1}^N n^{-s}$ actually *do* have zeroes in $\Re(s) > 1$ for large $N$.

Suppose we modify the partial sums to force their zeroes onto the critical line using a regularizer $R_N(s)$:
$h_N(s) = \sum_{n=1}^N n^{-s} + R_N(s)$
If $R_N(s)$ is chosen to shift zeroes precisely to $\Re(s) = 1/2$, but $R_N(s) \to 0$ as $N \to \infty$, we might have a sequence of functions satisfying the "zeroes on the line" property for all finite $N$.
Yet, the limit function $\zeta(s)$ might have off-line zeroes (if RH is false), meaning the property is lost in the limit. The tiny off-line zeroes in the limit were "hidden" by the artificial regularization at finite stages.
