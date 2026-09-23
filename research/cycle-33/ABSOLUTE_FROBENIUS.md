# ABSOLUTE_FROBENIUS.md

## Phase 4: The Absolute Frobenius Problem

Over $\mathbb{F}_q$, the Frobenius endomorphism $\operatorname{Fr}_q: x \mapsto x^q$ is a global, algebraically rigorous endomorphism of the scheme. 
To construct a global cohomological trace formula for $\operatorname{Spec}\mathbb{Z}$, one requires an "Absolute Frobenius" operator $\Phi$ acting on a global cohomology space such that the local prime contributions fall out of its trace.

### Proposed Candidates
1. **Deninger's Flow:** Deninger posited a hypothetical infinite-dimensional foliated dynamical system where the flow $\phi^t$ acts as the global Frobenius. The primes are the lengths of closed orbits. 
   - *Status:* Missing Object. The space and the flow are conjectural templates.
2. **Connes' Scaling Action:** On the adele class space, the idele class group acts by scaling. This scaling action mathematically generates the explicit formula.
   - *Status:* Rigorous operator. But it yields an absorption spectrum, not a pure Frobenius emission spectrum, unless Weil Positivity (RH) is assumed.
3. **$\mathbb{F}_1$ Frobenius:** In $\mathbb{F}_1$ geometry, Frobenius is expected to be an operation that raises elements to powers.
   - *Status:* No construction has produced a global Frobenius operator on an $\mathbb{F}_1$ cohomology whose pure characteristic determinant yields exactly the Riemann zeta function without already assuming its positivity.

### The Local vs Global Distinction
We possess local Frobenius operators at every prime $p$ (e.g., in Galois representations or local étale cohomology). However, assembling these into a single *global* operator $\Phi$ that controls the infinite sum in the explicit formula requires a global geometric setting (a product over a base field) that does not rigorously exist. 

**Conclusion:** There is no single global operator playing the role of Frobenius for $\operatorname{Spec}\mathbb{Z}$ whose spectrum unconditionally encodes the nontrivial zeros as eigenvalues of a positive-definite metric space.
