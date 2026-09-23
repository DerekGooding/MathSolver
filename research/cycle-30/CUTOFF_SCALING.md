# CUTOFF_SCALING.md: Prime-Cutoff Scaling

## Phase 10: Scaling Analysis

**Hypothesis Tested:** How much exact prime information (cutoff $Y$) is required to resolve horizontal information about a zero at height $T$?

### The Relationship Between $Y$ and $T$
From explicit formula estimates (e.g., Guinand-Weil), the resolution of a zero at height $T$ requires a sum over primes up to at least $Y \approx T$.
Specifically, the error in the truncated explicit formula scales roughly as $\mathcal{O}(T \log T / \sqrt{Y})$. 

### The Scaling Law
To isolate a zero at height $T$ with sufficient precision to distinguish its real part $\sigma$ from $1/2$ (say, distinguishing $\sigma = 0.5$ from $\sigma = 0.51$), the truncation error must be smaller than the zero's spacing and offset. 
This requires $Y \gg T^2$ (or higher, depending on the test function used).

### What This Means for Finite-Prime Rigidity
A finite set of exact primes $S \subset [1, Y]$ can only possibly provide meaningful horizontal constraints for zeros up to height $T \ll \sqrt{Y}$. 
As $T \to \infty$, the finite set $S$ becomes completely decoupled from the zeros. 

**Verdict:** 
Finite-prime information is intrinsically **local**. It cannot control arbitrarily high zeros. The scaling relationship $Y \gg T^a$ guarantees that any property determined by finitely many Euler factors vanishes at sufficiently large zero heights. There is no finite certificate that globally bounds all zeros.
