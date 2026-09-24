# FRACTIONAL_PART_BOUND.md

## Phase 21: Rigorous Bounds on $F(\epsilon)$

We track the staircase of bounds on $F(\epsilon) = \sum_{q \le P} \{x_q(\epsilon)\} \log q$.

1. **Trivial Bound:** $0 \le F(\epsilon) \le \theta(P)$. (Follows from $0 \le \{x\} < 1$).
2. **Mean-Value Bound (Equidistribution):** $F(\epsilon) \approx \frac{1}{2} \theta(P)$. (Follows from the Diophantine linear independence of prime logarithms, causing the phases $T/\log q$ to wrap around $[0, 1]$ smoothly).
3. **Discrepancy Error Bound:** $|F(\epsilon) - \frac{1}{2}\theta(P)| \le O(P \exp(-c (\log P)^{3/5}))$. (Follows from Weyl's criterion and standard Vinogradov exponential sum bounds over primes).

### The Missing Step
To prove RH using $F(\epsilon)$, one would need the variation of $F(\epsilon)$ to actively cancel the Mertens oscillation $E(P)$.
But $F(\epsilon)$ contributes to the logarithmic drift via $\Delta R \approx \frac{F(\epsilon) - \frac{1}{2}\theta(P)}{\dots}$.
Since $F(\epsilon)$ is bounded by an error term of the *exact same size* as the unconditional PNT error term, the structural rigidity of the fractional parts cannot be stronger than the known zero-free regions.

**Conclusion:** The exact quantitative obstruction is that the Diophantine discrepancy of prime logarithms is unconditionally controlled precisely up to the PNT limit. To get an RH-sufficient bound on $F(\epsilon)$, one must assume RH to bound the exponential sum. The arithmetic structure of $F(\epsilon)$ contains no independent information stronger than the explicit formula.
