# WEIGHTED_DISCREPANCY.md

## Phase 7: Weighted Equidistribution

The target object is not an unweighted sum of fractional parts, but rather $F_k = \sum_{q \le P_k} \{x_q\} \log q$.

### Unweighted vs Weighted Limits
An unweighted discrepancy bound $| \frac{1}{r} \sum \{x_q\} - \frac{1}{2} | < \delta$ implies a weighted bound via Abel summation, but only if the weights are well-behaved and independent of the phases.
Here, the weights are precisely $\log q$, which means they assign the most mass to the highest frequencies. The primes near $P_k$ carry the most weight.

### Correlation with Weights
Because $x_q(\epsilon) \approx \frac{\log(1/\epsilon)}{\log q}$, the rate at which the phase sweeps through $[0,1]$ is inversely proportional to $\log q$. The heavily weighted terms are exactly the slowest-moving phases!
This directly violates any naive application of unweighted equidistribution. The phases that dominate the sum (primes near $P_k$) have hardly moved from their initial conditions (where $\{x_{P_k}\} = 0$) by the time the CA transition sequence crosses them.

**Conclusion:** The presence of the weight $\log q$ systematically breaks uniform discrepancy bounds because the weight is perfectly anti-correlated with the phase velocity. The terms that matter most are exactly the ones that have not had time to equidistribute.
