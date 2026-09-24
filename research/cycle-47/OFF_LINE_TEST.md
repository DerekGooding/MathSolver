# OFF_LINE_TEST.md

## Phase 20 & 32: Off-Line Zero Injection Test against IUT

To test the resilience of IUT's proposed rigidities, we assume the existence of an IUT invariant $P$ and inject a synthetic off-line zero into the arithmetic structure.

### The Davenport-Heilbronn / Fake-Theta Construction
We constructed a synthetic completed L-function:
$$ \Xi_{fake}(z) = \Xi(z) \left(1 - \frac{z^2}{A^2}\right) $$
where $z = s - 1/2$. By choosing $A = 0.25$, we injected an exact off-line zero at $s = 0.75$ and $s = 0.25$.

### Testing the Invariants
1. **Does it violate the IUT Weight 1/2?**
   No. $\Xi_{fake}(z)$ is perfectly even in $z$, meaning $\Xi_{fake}(s) = \Xi_{fake}(1-s)$. Its inverse Mellin transform $\theta_{fake}(x)$ perfectly satisfies the weight 1/2 scaling $\theta_{fake}(1/x) = \sqrt{x}\theta_{fake}(x)$. The IUT weight 1/2 invariant survives unchanged.
2. **Does it violate Frobenioid Multiplicativity?**
   No. The local Euler factors (which determine the multiplicative arithmetic) were not modified locally; only the global superposition was altered.
3. **Does it violate Log-Volume bounds (ABC)?**
   No. A finite modification of the global function does not violate the asymptotic log-volume bounds derived from the log-theta lattice.

**Verdict:** The IUT framework, including its fundamental "weight 1/2" observation, is completely insensitive to the horizontal displacement of global zeros. It cannot detect an off-line zero, and therefore cannot be used to prove that one does not exist.
