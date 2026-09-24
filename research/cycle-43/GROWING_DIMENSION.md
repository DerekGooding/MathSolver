# GROWING_DIMENSION.md

## Phase 8: Growing Dimension

Even if we ignored the discrete sampling bias and possessed a hypothetical proof that $1/\log q$ were linearly independent, Weyl's criterion would still fail to produce the bound Cycle 42 claimed.

### The Dimensionality Curse
Weyl's equidistribution theorem for a fixed number of frequencies $r$ states that the discrepancy $D_N(T)$ decays to zero as $T \to \infty$. 
However, for CA numbers, the number of frequencies is exactly the number of primes in the support: $r = \pi(P)$.
As $P \to \infty$, the dimension $r \to \infty$.

### The Required Averaging Time
To achieve a low discrepancy in $r$ dimensions, the time interval $T$ must be large enough to allow the trajectory to densely fill the $r$-dimensional hypercube. The standard volume-filling requirement demands $T \sim \exp(c \cdot r \log r)$.
Here, $r = \pi(P) \sim \frac{P}{\log P}$. 
Thus, to achieve equidistribution, one would need to average over $T \sim \exp(P)$.
But the actual CA parameter time is $T = \log(1/\epsilon_k) \sim \log(P \log P)$.
Since $\log P \ll \exp(P)$, the system simply does not have enough "time" to equidistribute. The phase vector barely moves a fraction of a millimeter in the hypercube before the support changes and the dimension increments again.

**Conclusion:** Fixed-dimensional equidistribution theorems are mathematically useless for the CA fractional part sum. The dimension grows astronomically faster than the parameter time required to explore it. The sequence is fundamentally pre-asymptotic.
