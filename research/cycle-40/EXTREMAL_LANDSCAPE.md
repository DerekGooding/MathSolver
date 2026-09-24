# EXTREMAL_LANDSCAPE.md

## Phase 1: The Exact Extremal Landscape

To attack RH via extremal arithmetic, we must classify the sequences of integers that maximize the divisor sum $\sigma(n)$.

1. **Superabundant (SA) Numbers:**
   - *Definition:* $n$ is superabundant if $\frac{\sigma(n)}{n} > \frac{\sigma(m)}{m}$ for all $m < n$.
   - *Structure:* Prime exponents $a_p$ are non-increasing as $p$ increases. The support is exactly the first $k$ primes.
   - *Relation to RH:* Alaoglu and Erdős (1944) established their structure unconditionally. Robin proved that if Robin's inequality fails, it must fail for a number that is "close" to superabundant, but SA numbers themselves are too densely distributed to be the strict maximizers of the normalized ratio $R(n) = \frac{\sigma(n)}{n \log \log n}$.

2. **Colossally Abundant (CA) Numbers:**
   - *Definition:* $n$ is colossally abundant if there exists an $\epsilon > 0$ such that $\frac{\sigma(n)}{n^{1+\epsilon}} \ge \frac{\sigma(m)}{m^{1+\epsilon}}$ for all $m > 1$.
   - *Structure:* A strict subset of SA numbers. Prime exponents are uniquely determined by the parameter $\epsilon$.
   - *Relation to RH:* Robin (1984) proved unconditionally that if RH is false, the *maximum* violations of $R(n) < e^\gamma$ occur at Colossally Abundant numbers (or specifically, the maximums of $R(n)$ in any large range are attained by CA numbers). 
   - *Implication:* Every hypothetical counterexample is upper-bounded by a CA number. If $R(n) < e^\gamma$ for all CA numbers, then RH is true.

3. **Primorials ($N_k$):**
   - *Definition:* $N_k = \prod_{i=1}^k p_i$.
   - *Relation to RH:* Nicolas' criterion replaces the sum of divisors with the product $\prod_{p \le p_k} \frac{p}{p-1}$. The sequence of primorials acts as the "CA numbers of square-free multiplicative functions." 

**Conclusion of the Landscape:**
The infinite problem $\forall n, R(n) < e^\gamma$ reduces rigorously and unconditionally to the sequence of Colossally Abundant numbers. The missing rigidity must therefore lie in bounding the prime-support density of CA numbers.
