# CYCLE61_MONTGOMERY.md

## Montgomery's Pair Correlation and the Density-One Boundary

### The PCC Limit
Montgomery's Pair Correlation Conjecture (PCC) predicts the bulk distribution of distances between ordinates of the zeta zeros:
$$ F(\alpha, T) = \frac{1}{N(T)} \sum_{\gamma, \gamma' \le T} T^{i\alpha(\gamma - \gamma')} w(\gamma, \gamma') \sim |\alpha| $$
for $0 \le |\alpha| \le 1$.

Recent advances (e.g., Goldston, Lee, Schettler, Suriajaya) have established that conditional on PCC, asymptotically 100% of the zeros are simple and lie exactly on the critical line. 
$$ \lim_{T \to \infty} \frac{N_0(T)}{N(T)} = 1 $$

### The Arithmetic Engine
How does PCC force 100% criticality? The proof relies on analyzing Dirichlet polynomials of the form $\sum_{p \le X} \frac{\log p}{p^{1/2 + i\gamma}}$. By correlating the prime sums against the zeros, one evaluates the variance of the prime distribution. If a substantial fraction of zeros were off the line, the variance of the Dirichlet polynomials would mathematically blow up, violating the bounds dictated by the PCC form factor.

### The Missing Pointwise Bound
The critical limitation is the normalization factor $1/N(T)$ in the definition of the form factor. The variance constraint strictly operates in the $L^2$ sense (mean-square). It proves that the *average* zero must be on the line. It does not—and mathematically cannot—restrict the *supremum* distance of an individual outlier. PCC stops at Density-One.
