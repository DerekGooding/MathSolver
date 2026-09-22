# Synthetic Counterexamples: Off-line Zeroes Hiding in the Limit

A major obstruction in the finite-to-infinite convergence is the possibility that finite approximants possess the zero-location property (zeroes strictly on the critical line), but the limit function develops an off-line zero. Conversely, finite approximants might have off-line zeroes that are "pushed" to the critical line or vanish in the limit.

## Example Construction

Consider a sequence of functions $f_N(s)$ constructed as follows:
$f_N(s) = \zeta(s) + \frac{1}{N} (s - (3/4 + i\gamma_0))$
where $\gamma_0$ is a known ordinate of a zeta zero.

For any finite $N$, the function $f_N(s)$ is perturbed. By Rouché's Theorem, if $N$ is sufficiently large, $f_N(s)$ will have a zero very close to $3/4 + i\gamma_0$.
Thus, $f_N(s)$ has an off-line zero.

However, as $N \to \infty$, the term $\frac{1}{N} (s - (3/4 + i\gamma_0))$ vanishes uniformly on compact subsets. The limit function is $\zeta(s)$. Assuming the Riemann Hypothesis, $\zeta(s)$ has no zero at $3/4 + i\gamma_0$.

This demonstrates how a sequence of functions with off-line zeroes can converge uniformly to a function where that off-line zero completely vanishes.
