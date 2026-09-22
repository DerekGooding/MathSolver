# Investigation on Jensen Polynomials

## Overview
Jensen polynomials are defined using the Taylor coefficients of an entire function. For the Riemann $\Xi$-function, or its shifted versions, we define the Jensen polynomials of degree $d$ and shift $n$.

## Unconditional Hyperbolicity and RH
- A polynomial is called *hyperbolic* if all of its roots are real.
- **Pólya's Theorem (1927):** The Riemann Hypothesis is true if and only if all Jensen polynomials $J_{d,n}(X)$ associated with the Riemann $\Xi$-function are hyperbolic for all degrees $d \ge 1$ and all shifts $n \ge 0$.
- **Recent Progress:** In 2019, Griffin, Ono, Rolen, and Zagier proved that for any fixed degree $d$, all but finitely many Jensen polynomials $J_{d,n}(X)$ are hyperbolic. They did this by showing that as $n \to \infty$, these polynomials are approximated by Hermite polynomials, which are known to have only real roots.

## Finite-Index Failure
- If there exists a specific degree $d$ and a shift $n$ for which the Jensen polynomial $J_{d,n}(X)$ is *not* hyperbolic, it would imply that the $\Xi$-function does not belong to the Laguerre-Pólya class.
- Consequently, a finite-index failure of hyperbolicity for any Jensen polynomial would strictly imply the existence of an off-line zero, thereby disproving the Riemann Hypothesis.
- So far, no such failure has been found; extensive computations have confirmed the hyperbolicity for large ranges of $d$ and $n$.
