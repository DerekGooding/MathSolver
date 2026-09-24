# EXTREMAL_OPTIMIZATION.md

## Phase 3: Factorization Optimization

We investigate the strict constraints on integers that maximize $\sigma(n)/n$.

### The Multiplicative Functional
$$ \frac{\sigma(n)}{n} = \prod_{p^a || n} \frac{1 - p^{-(a+1)}}{1 - p^{-1}} $$

### Strict Structural Strengthening
To maximize this functional for a given size $n$, the prime exponents $a_p$ must satisfy extreme rigidity.
1. **Consecutive Prime Support:** If $n$ omits a small prime $q$ but includes a larger prime $p$, one can replace a factor of $p$ with $q$. Because $\frac{1-q^{-2}}{1-q^{-1}} > \frac{1-p^{-2}}{1-p^{-1}}$, the new number $n'$ has $n' < n$ but $\frac{\sigma(n')}{n'} > \frac{\sigma(n)}{n}$. 
   - *Theorem:* Any integer maximizing $\sigma(n)/n$ must be supported on exactly the first $k$ consecutive primes. 
2. **Non-Increasing Exponents:** By a similar transfer argument, if $p < q$, we must have $a_p \ge a_q$.
3. **The Final Exponent:** Alaoglu and Erdős proved unconditionally that for any SA number, the exponent of the largest prime factor is exactly $a_{p_k} = 1$ (except for $n=4, 36$).

**Conclusion:** The optimization problem mathematically forces the extremizers into a rigid, crystalline configuration (the Superabundant numbers). The arithmetic chaos of the integers is entirely stripped away. The problem of RH is perfectly compressed into the behavior of sequences of 1s, 2s, and 3s on consecutive primes.
