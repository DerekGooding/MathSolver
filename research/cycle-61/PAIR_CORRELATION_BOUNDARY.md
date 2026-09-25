# PAIR_CORRELATION_BOUNDARY.md

## The PCC Boundary: What PCC Proves vs What It Cannot Prove

### What PCC Proves (Without RH)
Based on the unconditional methodologies of modern Pair Correlation studies (Baluyot, Goldston, Suriajaya, Turnage-Butterbaugh, Lee, Schettler):
If Montgomery's Pair Correlation Conjecture holds for the Riemann Zeta Function, then **asymptotically 100% of the zeros are simple and lie exactly on the critical line.**
$$ \lim_{T \to \infty} \frac{\#\{\rho = 1/2 + i\gamma : 0 < \gamma \le T\}}{N(T)} = 1 $$

### The Exact Obstruction to RH
The exact mathematical obstruction preventing this from implying the Riemann Hypothesis is the **Density-Zero Escape Hatch**. 
RH requires a supremum bound: $\beta = 1/2$ for *all* $\rho$. 
PCC is an $L^2$ variance bound normalized by $1/N(T)$. 
If there exists a population of off-line zeros $E(T)$ such that $E(T) \to \infty$ but $E(T) = o(T \log T)$, this population contributes $0$ to the asymptotic Pair Correlation function. 

**The Boundary:** PCC (and all generalized statistical physics frameworks) inherently operates in measure spaces where sets of measure zero are invisible. RH is a claim about the pointwise supremum. The translation from measure-theory to supremum-bounds strictly requires a new arithmetic primitive that isolating test functions fail to provide without circular logic.
