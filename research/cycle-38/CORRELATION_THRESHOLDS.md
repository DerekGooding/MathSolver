# CORRELATION_THRESHOLDS.md

## Phase 6: Correlation Thresholds

Could the autocorrelation of $\mu(n)$ or $\Lambda(n)$ force RH?

### Chowla's Conjecture
Chowla's conjecture states that $\sum_{n \le x} \mu(n)\mu(n+h) = o(x)$.
- Does Chowla $\implies$ RH? No. Chowla is about local pseudorandomness. 
- Does RH $\implies$ Chowla? Also No. RH bounds the global sum of $\mu$, but tells us very little about the high-frequency local correlations.

### The Decoupling of Global and Local
This reveals a massive structural problem for correlation attacks. 
- The Riemann Hypothesis is a statement about the **global analytic continuation** and the resulting global integration contours.
- Correlation thresholds (like Hardy-Littlewood prime tuples, Chowla) are about **local algebraic interactions** between integers.
- Generalized Beurling systems demonstrate that you can have perfectly well-behaved local correlations (or terrible ones) entirely independently of whether the global zeta function has off-line zeros.

**Conclusion:** Local correlation thresholds cannot force RH. Even if we had a perfectly proved, unconditionally strong correlation bound for $\mu(n) \mu(n+h)$, it would not analytically map back to the location of the zeros without a global integration identity, which would just be the explicit formula again.
