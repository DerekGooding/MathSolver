# CONTRAPOSITIVE_SEARCH.md

## Phase 10: Contrapositive Search Strategy

The strategy: Find $Q$ such that $\neg RH \implies Q > Q_{\text{critical}}$, and independently prove $Q \le Q_{\text{critical}}$.

### Candidate 1: Chebyshev Oscillation
- **Consequence of $\neg RH$:** $\limsup_{x \to \infty} |\psi(x) - x| / x^{1/2+\delta} > 0$.
- **Independent Theorem needed:** $\psi(x) - x \le O(x^{1/2+\epsilon})$.
- **Status:** The independent theorem required is exactly the Prime Number Theorem with optimal error term, which is mathematically identical to RH. (Fails).

### Candidate 2: Turán Power Sums
- **Consequence of $\neg RH$:** Let $s = \sum_{\gamma > 0} \rho^{-k}$. If $\rho = 1/2+\delta+i\gamma$, the real part of the power sums must exhibit specific exponential divergence. 
- **Independent Theorem needed:** Unconditional bounds on the power sums of zeros.
- **Status:** Unconditional bounds on zero power sums rely on the zero-free region. They cannot restrict the sums tightly enough to contradict $\delta=10^{-1000}$ without assuming RH. (Fails).

### Candidate 3: Arithmetic Correlations
- **Consequence of $\neg RH$:** No known consequence for short-range arithmetic correlations (e.g., Chowla, twin primes).
- **Status:** Local arithmetic decoupling means off-line zeros don't predictably alter local integer spacing. (Fails).

**Conclusion:** The explicit formula establishes a rigid algebraic dictionary. Every continuous metric consequence $Q$ forced by $\neg RH$ has an independent threshold that requires *exactly* RH to cross. The contrapositive search reveals no "leaks" in the explicit formula framework where a weaker unconditional theorem can provide the contradiction.
