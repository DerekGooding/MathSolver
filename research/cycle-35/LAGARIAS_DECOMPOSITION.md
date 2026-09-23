# LAGARIAS_DECOMPOSITION.md

## Phase 3: Attacking Lagarias Directly

The Lagarias criterion states that RH is equivalent to:
$$ \sigma(n) \le H_n + e^{H_n} \log H_n $$

### Why does this encode horizontal zero localization?

1. **The Translation to Chebyshev:**
   If RH is false, there exists a zero $\rho = \beta + i\gamma$ with $\beta > 1/2$. 
   The explicit formula for the Chebyshev sum $\psi(x) = \sum_{p^m \le x} \log p$ is:
   $$ \psi(x) = x - \sum_{\rho} \frac{x^\rho}{\rho} - \log(2\pi) - \frac{1}{2}\log(1-x^{-2}) $$

2. **The Off-Line Amplification:**
   If $\beta > 1/2$, the term $\frac{x^{\beta + i\gamma}}{\beta + i\gamma}$ introduces an oscillation of magnitude $x^\beta$. This oscillation grows strictly faster than $x^{1/2}$. By Dirichlet's theorem on Diophantine approximation, these oscillations will periodically align constructively, causing $\psi(x)$ to deviate significantly from $x$.

3. **The Extremal Evaluation (Colossally Abundant Numbers):**
   To test the maximum possible value of $\sigma(n)/n$, one evaluates the function at Colossally Abundant (CA) numbers, which are parameterized by a real $x > 0$. The prime factorization of a CA number is completely determined by $x$. 
   The value of $\sigma(N_{CA})$ is dominated by the sum over primes up to $x$. 
   
4. **The Contradiction Mechanism:**
   Robin proved that if $\psi(x)$ deviates from $x$ by the amplitude $x^\beta$ (due to the off-line zero), that exact deviation propagates through the prime product defining $\sigma(N_{CA})$, causing $\sigma(N_{CA})$ to *exceed* the boundary $e^\gamma N_{CA} \log \log N_{CA}$ for an infinite sequence of specific $x$ values. 

### Conclusion
The Lagarias/Robin criteria are not mathematically separate from the explicit formula. They are literally the explicit formula evaluated at its extremal maxima via Colossally Abundant numbers. The inequality secretly encodes horizontal zero localization because an off-line zero algebraically breaks the tight bound required to keep the sum of divisors below the $e^\gamma \log \log n$ limit.
