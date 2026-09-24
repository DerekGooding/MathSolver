# PRIME_PRODUCTS.md

## Phase 2: Separate Three Different Prime Products

To understand where the CA structural rigidity breaks down, we strictly separate three mathematical quantities:

### Product A: Full Divisor Ratio (Exact)
$$ I(n) = \frac{\sigma(n)}{n} = \prod_{p^a || n} \frac{1 - p^{-(a+1)}}{1 - p^{-1}} $$
This is the true, exact target numerator for Robin's inequality. It retains perfect memory of the CA exponents $a_p$.

### Product B: Support-Only Mertens Product
$$ M(n) = \prod_{p|n} \frac{p}{p-1} = \prod_{p|n} \frac{1}{1 - p^{-1}} $$
This bound treats every prime as if its exponent were $a_p = \infty$. It remembers *which* primes divide $n$, but throws away the finite exponent truncation.

### Product C: Infinite Mertens Product
$$ M(x) = \prod_{p \le x} \frac{p}{p-1} $$
This throws away the specific integer entirely and relies purely on analytic prime distribution up to a generic threshold $x$.

### The Loss of Information
When evaluating RH, bounding $A$ via $C$ uses the chain:
$$ I(n) \le M(n) \le M(p_k) $$
The first inequality throws away the finite CA exponent structure. The second inequality throws away the possibility of sparse gaps. Cycle 41 investigates whether either of these "thrown away" pieces of information are large enough to save RH from an analytic zero-oscillation.
