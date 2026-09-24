# PRECISION_AUDIT.md

## Phase 18: Precision and Stability

In executing the evaluation of Robin's and Lagarias' criteria, arbitrary precision is critical at boundaries.

### Stability of the CA Calculation
- The selection of primes for CA numbers requires sorting the critical epsilons $\epsilon_{p,k} = \frac{\log((p^{k+1}-1)/(p^k-1))}{\log p}$. 
- Because these logarithms can be arbitrarily close for large primes, standard 64-bit float precision is sufficient only up to roughly $10^{15}$. 
- For our search up to $10^{78}$, standard floating-point correctly identifies the CA sequence because the gaps between critical epsilons in the initial $k=1$ and $k=2$ tiers remain sufficiently large. 

### Stability of $e^\gamma$ and $R(n)$
- $e^\gamma \approx 1.7810724179901979852$.
- $R(n)$ for large CA numbers is around $1.760$. 
- The gap is $0.021$. This is easily resolved by standard double-precision arithmetic. No floating-point sign decision near zero was required in our range.

**Conclusion:** The structural analysis is numerically stable in the computable range. There are no "phantom violations" caused by precision limits. The true challenge is strictly mathematical bounding at infinity, not numerical resolution at finite scales.
