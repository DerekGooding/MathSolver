# SPARSE_PRIME_INDICES.md

## Phase 16: Sparse Prime-Index Arithmetic

Does the CA sequence sample a sufficiently sparse set of prime cutoffs to improve known estimates?

### The CA Cutoff Density
A CA number $N_\epsilon$ includes all primes up to $p_k$. 
The transitions occur at critical epsilons $\epsilon = \frac{\ln(1+1/p_k)}{\ln p_k}$.
Since these critical epsilons exist for *every single prime number*, the sequence of Colossally Abundant numbers includes a transition for every single $p_k$. 
Therefore, as $\epsilon$ sweeps down to 0, the CA sequence generates integers that are supported on the first 1 prime, the first 2 primes, the first 3 primes, ..., the first $k$ primes. 
**No prime is skipped.**

### The Implication
Because the support cutoff $p_k$ hits every single prime sequentially, the evaluation of the Mertens product on the CA sequence is identical to the evaluation of the Mertens product on *all* continuous bounds. There is no sparse sampling of the $x$-axis. We must bound the Mertens product for *all* $x$. 

**Conclusion:** The CA structure provides no sparse-sampling advantage. The evaluation forces us to confront the PNT error term at every single prime cutoff $p_k$, giving the analytic zero-oscillations maximum opportunity to violate the bound.
