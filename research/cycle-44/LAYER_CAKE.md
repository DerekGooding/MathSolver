# LAYER_CAKE.md

## Phase 6 & 7: Layer-Cake Representation

Using the staircase identity $\log n = \sum_{m \ge 1} \theta(Q_m(\epsilon))$, we return to the fractional phase sum:
$$ F(\epsilon) = S(\epsilon) - \log n - \theta(P) $$
Substitute the staircase:
$$ F(\epsilon) = S(\epsilon) - \theta(P) - \theta(P) - \sum_{m=2}^\infty \theta(Q_m(\epsilon)) $$

### The Stieltjes Integral for S(e)
The smooth envelope $S(\epsilon) = \sum_{q \le P} x_q(\epsilon) \log q$ can be written as a Stieltjes integral:
$$ S(\epsilon) = \int_{2^-}^P x_t(\epsilon) d\theta(t) $$
Using integration by parts:
$$ \int_2^P x_t d\theta(t) = x_P(\epsilon)\theta(P) - \int_2^P \theta(t) x'_t(\epsilon) dt $$
At the active boundary, $x_P(\epsilon) \approx 2$. For an exact CA transition where $P$ is the largest prime, $x_P = 2$.
Thus:
$$ S(\epsilon) = 2\theta(P) - \int_2^P \theta(t) x'_t(\epsilon) dt $$

### The Fundamental Integration Error Identity
Substitute $S(\epsilon)$ back into $F(\epsilon)$:
$$ F(\epsilon) = \left( 2\theta(P) - \int_2^P \theta(t) x'_t(\epsilon) dt \right) - 2\theta(P) - \sum_{m=2}^\infty \theta(Q_m(\epsilon)) $$
The $\theta(P)$ boundaries perfectly cancel!
$$ F(\epsilon) = - \int_2^P \theta(t) x'_t(\epsilon) dt - \sum_{m=2}^\infty \theta(Q_m(\epsilon)) $$

### Significance
This is the core identity of Cycle 44. $F(\epsilon)$ is no longer a chaotic sum of fractional parts. It is the exact difference between the continuous integral of the prime density against the phase derivative, and the discrete sum over higher-order threshold primes. It is purely an integration error.
