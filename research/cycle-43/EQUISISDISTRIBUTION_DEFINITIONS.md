# EQUISISDISTRIBUTION_DEFINITIONS.md

## Phase 2: Audit the Meaning of "Equidistribution"

Cycle 42 claimed equidistribution. We must disentangle four completely distinct mathematical concepts.

**Claim A: Individual phase equidistribution**
For a fixed prime $q$, as $T = \log(1/\epsilon) \to \infty$, the fractional part $\{ T/\log q \}$ sweeps uniformly through $[0,1]$. 
*Status:* TRIVIALLY TRUE. It is a single linear phase.

**Claim B: Fixed finite-dimensional joint equidistribution**
For a *fixed* finite set of primes $\{q_1, \dots, q_r\}$, the vector of fractional parts $\{ T/\log q_i \}$ is equidistributed in the unit hypercube $[0,1]^r$ as $T \to \infty$. 
*Status:* UNKNOWN. It requires the numbers $1/\log q_i$ to be linearly independent over $\mathbb{Q}$, which is an unproven consequence of Schanuel's Conjecture.

**Claim C: Growing-dimensional equidistribution**
The dimension is not fixed; it is $r = \pi(P)$. The set of active frequencies grows as the parameter $T \to \infty$. 
*Status:* FALSE IN APPLICATION. The standard Weyl criterion is helpless here because the discrepancy bounds decay exponentially in dimension. The required time $T$ to achieve uniformity in dimension $\pi(P)$ is astronomically larger than the actual threshold parameter $T \approx \log(P \log P)$ available at the CA boundary.

**Claim D: Weighted fractional-sum asymptotic**
The weighted sum $F_k = \sum_{q \le p_k} \{x_q(\epsilon_k)\} \log q$ satisfies $F_k \approx \frac{1}{2}\theta(p_k)$ on the discrete CA parameter sequence.
*Status:* FALSE. The discrete sampling creates a massive structural bias, dragging the mean far away from $1/2$. 

**Conclusion:** Cycle 42 conflated Claim A (trivial continuous flow) with Claim D (growing-dimension weighted discrete sampling). This is a fatal category error.
