# CONTROL_SYSTEMS.md: Phase 8 Control Experiments

## The Role of Control Systems
To determine if a rigidity mechanism is unique to the exact ordinary primes, we must compare it against generalized Euler products (e.g., Beurling prime systems).

### The "Finite Primes" in Generalized Systems
If we construct a Beurling generalized prime system $\mathcal{P} = \{p_1, p_2, p_3, \dots\}$ such that the first $N$ primes exactly match the ordinary primes:
$$ p_k = k\text{-th ordinary prime for } k \le N $$
but the primes for $k > N$ are perturbed.

**Observation:**
1. The finite Euler product $P_N(s) = \prod_{k=1}^N (1 - p_k^{-s})^{-1}$ is **exactly identical** for both the Riemann zeta function and the perturbed Beurling system.
2. The Beurling system can be rigorously constructed to have non-trivial zeros strictly off the critical line (e.g., at $\Re(s) = 0.6$). 
3. Therefore, the exact arithmetic of the first $N$ primes *cannot* forbid off-line zeros, because a system exists with those exact same first $N$ primes that possesses off-line zeros.

### Conclusion
Any rigidity theorem claiming that the finite primes $\{2, 3, 5, 7, \dots, p_N\}$ force horizontal zero localization is mathematically false by counterexample. The finite preamble of primes is completely agnostic to the horizontal location of the zeros; that information is encoded entirely in the infinite asymptotic tail of the prime distribution (or equivalently, the exact functional equation acting on the whole Dirichlet series).
