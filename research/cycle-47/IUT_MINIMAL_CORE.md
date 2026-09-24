# IUT_MINIMAL_CORE.md

## Phase 1: IUT Core Reconstruction

To audit Inter-Universal Teichmüller Theory (IUT) for Riemann Hypothesis mechanisms, we isolate the minimum required mathematical structures. We bypass the heavy terminology (e.g., "alien arithmetic", "Hodge theaters") to expose the rigorous algebraic geometry.

### The Reduced Model
1. **Initial $\Theta$-Data:** A choice of an elliptic curve $E$ over a number field $F$, alongside prime fixing.
2. **Frobenioids:** Category-theoretic objects that abstract the notion of a line bundle, its global sections, and divisors (valuations). They serve to separate the multiplicative monoid of arithmetic from its additive structure.
3. **Log-Theta Lattice:** A bi-infinite grid. Vertical arrows apply the $p$-adic logarithm (converting multiplication to addition). Horizontal arrows apply theta-link scaling (relating ordinary arithmetic to the arithmetic of theta values).
4. **Indeterminacy (Distortion):** Because logarithms and theta-links do not commute with ordinary ring addition, moving data around the lattice produces "indeterminacies". IUT computes upper bounds on this volume of indeterminacy using mono-anabelian reconstruction (recovering the base field from its absolute Galois group).

### Output and Relevance to RH
The primary output of IUT is an inequality bounding the degree (log-volume) of an arithmetic line bundle (the arithmetic height). This yields the abc conjecture.
**Relevance to RH:** The IUT papers (specifically paper IV) suggest that RH belongs to a family of "weight 1/2" phenomena alongside Gaussian integrals and Hodge-Arakelov evaluation. Our task is to determine whether this "weight 1/2" analogy is merely representational or if it constitutes a rigorous deformation invariant forcing $\text{Re}(\rho) = 1/2$.
