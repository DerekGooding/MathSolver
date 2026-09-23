# ARITHMETIC_COHOMOLOGY.md

## Phase 5: The Cohomology of $\operatorname{Spec}\mathbb{Z}$

For the Grothendieck-Deligne machinery to run, one needs a Weil Cohomology theory $H^i(X)$ for arithmetic schemes. 
For $X = \overline{\operatorname{Spec}\mathbb{Z}}$, the expected Betti numbers (dimensions) are:
- $h^0 = 1$ (the pole at $s=1$)
- $h^1 = \infty$ (the non-trivial zeros)
- $h^2 = 1$ (the trivial zero at $s=0$ due to compactification)

### Candidates
1. **Weil-étale Cohomology (Lichtenbaum, Flach):** Constructs a modified étale cohomology for arithmetic schemes. 
   - *Status:* It successfully describes the special values of zeta functions at integers. However, it does not provide the infinite-dimensional $H^1$ required to host the continuous spectrum of all non-trivial zeros.
2. **Arakelov Chow Groups:** Provides a rigorous arithmetic geometry framework.
   - *Status:* Gives intersection pairings, but no cohomological trace formula that operates independently of the analytic explicit formula.
3. **Connes-Consani Cohomology ($\mathbb{F}_1$):** Constructs a cohomology on the scaling topos.
   - *Status:* Generates the explicit formula geometrically. However, the space is only a Hilbert space if the metric is positive, which is RH.

### The True Obstruction
A rigorous cohomology theory *does* exist (the Connes-Consani scaling site cohomology). The obstruction is not the existence of the space, but the *positivity* of the space. In standard algebraic geometry, cohomology spaces are automatically vector spaces over a field. In the arithmetic constructions required to host infinite zeros, the spaces require a metric (inner product), and the positive-definiteness of that metric is exactly equivalent to RH. 

**Conclusion:** The geometric object $H^1$ can be formally constructed, but proving it is a genuine, non-degenerate Hilbert space is circularly identical to Weil Positivity.
