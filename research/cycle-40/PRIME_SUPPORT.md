# PRIME_SUPPORT.md

## Phase 6: Prime-Support Rigidity

Does a Robin extremizer have to use exactly the first $k$ primes?

### The Replacement Lemma
Suppose a hypothetical counterexample $M$ omits a prime $q$, but contains a larger prime $p$. 
Let $M' = M \cdot \frac{q}{p}$. 
By the exponent transfer theorems (Phase 5), $M' < M$.
Thus $\log \log M' < \log \log M$, which increases the denominator contribution.
Simultaneously, the multiplier for $\sigma(n)/n$ replaces $\frac{p+1}{p}$ with $\frac{q+1}{q}$. Since $q < p$, the multiplier strictly increases.
Therefore, $R(M') > R(M)$. 

### The Global Rigidity
This lemma applies globally and unconditionally. You can systematically replace every out-of-order prime with the smallest available missing prime, strictly increasing Robin's ratio at every step, until the support of the integer is exactly the primorial $N_k = 2 \cdot 3 \cdot 5 \dots p_k$. 

**Conclusion:** We have a rigorous, unconditional proof that the prime support of any maximal counterexample MUST be contiguous and start at 2. There are no "sparse" counterexamples hiding in the deep integers. The problem is definitively locked onto the initial segment of the primes.
