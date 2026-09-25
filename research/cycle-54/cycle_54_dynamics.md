# CYCLE54_DYNAMICS.md

## The Sarnak/Möbius Disjointness Barrier

### Phase 0: Logical Implication Audit

The relationship between the Riemann Hypothesis and Ergodic Theory is dominated by the Möbius sequence $\mu(n)$.

**1. Sarnak's Disjointness Conjecture (SDC):**
For any deterministic (zero topological entropy) dynamical system $(X, T)$ and continuous observable $f$,
$$ \sum_{n \le N} \mu(n) f(T^n x) = o(N) $$

**2. The Prime Number Theorem (PNT):**
Using a 1-point trivial dynamical system where $f(x) = 1$, SDC immediately implies $\sum_{n \le N} \mu(n) = o(N)$, which is well known to be equivalent to the Prime Number Theorem (meaning $\zeta(s) \neq 0$ for $\text{Re}(s) = 1$).

**3. The Riemann Hypothesis (RH):**
RH is equivalent to the quantitative bound:
$$ M(N) = \sum_{n \le N} \mu(n) = O_\varepsilon(N^{1/2+\varepsilon}) $$

### The Fundamental Quantitative Gap
The standard Sarnak Conjecture yields $o(N)$, an asymptotic bound. It contains no mechanism to enforce the square-root scale cancellation. 
To prove RH via dynamics, one would need a **Quantitative Sarnak Conjecture**:
$$ \sum_{n \le N} \mu(n) f(T^n x) = O_\varepsilon(N^{1/2+\varepsilon}) $$
However, the literature (e.g., Gomilko et al.) has constructed explicit abstract multiplicative sequences taking values in $\{-1, 1\}$ that satisfy the $o(N)$ Sarnak disjointness but severely violate the $O(N^{1/2+\varepsilon})$ bound (their partial sums grow as $N^c$ for $1/2 < c < 1$). 
**Conclusion:** SDC is strictly weaker than RH. Proving SDC for nilmanifolds, Heisenberg skew products, or generic zero-entropy systems does **not** provide a path to RH.

### Chowla vs. Logarithmic Chowla
The Chowla conjecture concerns the autocorrelation of the Möbius function:
$$ \sum_{n \le N} \mu(n+h_1) \dots \mu(n+h_k) = o(N) $$
Tao (2016) showed that Logarithmic Chowla (using weight $1/n$) implies Logarithmic Sarnak. But once again, these bounds are $o(N)$ or $o(\log N)$. They are PNT-strength bounds. The non-linear shift correlations $\mu(n)\mu(n+1)$ describe the local randomness of the prime factors, but they do *not* magically upgrade global scaling limits to the square root without assuming the very analytical boundaries we seek to prove.
