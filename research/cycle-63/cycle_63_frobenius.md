# CYCLE63_FROBENIUS.md

## The Frobenius Audit

### Phase 3 & 5: Finite-Field vs Adelic Frobenius
For a finite field $\mathbb{F}_q$, the geometric Frobenius is the canonical endomorphism $x \mapsto x^q$. It acts on the points of the variety and functorially on cohomology.

Does $\operatorname{Spec}\mathbb{Z}$ possess a global Frobenius?
The 2026 Connes-Consani absolute geometry operates via the adele class space $C_{\mathbb{Q}} = \mathbb{A}_{\mathbb{Q}}^\times / \mathbb{Q}^\times$.
The analogue of the "Frobenius flow" is the scaling group $\mathbb{R}_+^*$ acting on $C_{\mathbb{Q}}$ via the idèle norm. 
The infinitesimal generator of this flow represents the "Global Frobenius".

### The Obstruction
While this global scaling flow perfectly reconstructs the explicit formula as a geometric trace, it fundamentally differs from a finite-field geometric Frobenius:
1. It is a continuous 1-parameter group $\mathbb{R}_+^*$, not a discrete endomorphism.
2. It generates infinite-dimensional cohomology representations (unlike the finite-dimensional étale cohomology over $\mathbb{F}_q$).
3. Most critically, because $\operatorname{Spec}\mathbb{Z}$ is 1-dimensional, this flow cannot be embedded into a higher-dimensional projective ambient space to intersect divisors. Thus, the scaling flow lacks the geometric scaffolding required to construct a positive-definite polarization.
