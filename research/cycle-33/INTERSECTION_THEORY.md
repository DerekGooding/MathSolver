# INTERSECTION_THEORY.md

## Phase 7: Intersection Theory and the Hodge Index

In the finite-field proof, the absolute magnitude of the eigenvalues is forced by a positivity result: the Hodge Index Theorem.
This theorem states that the intersection pairing on the surface $C \times C$ has signature $(1, -1, -1, \ldots)$, meaning orthogonal cycles have negative self-intersection. The Rosati involution built from this pairing is positive-definite, forcing the eigenvalues of Frobenius to have magnitude exactly $q^{1/2}$.

### The Arithmetic Surface Analogues
Arakelov geometry creates intersection theory for arithmetic surfaces (e.g., curves over $\operatorname{Spec}\mathbb{Z}$). Faltings and Hriljac proved an arithmetic Hodge Index Theorem for these surfaces. 
However, to prove RH for $\zeta(s)$, the base space is just $\operatorname{Spec}\mathbb{Z}$ itself (a curve). To get a surface, we must take its product with itself:
$$ S = \operatorname{Spec}\mathbb{Z} \times \operatorname{Spec}\mathbb{Z} $$

### The Fundamental Obstruction
Over a ring, the product is the tensor product. $\mathbb{Z} \otimes_{\mathbb{Z}} \mathbb{Z} \cong \mathbb{Z}$. 
The product of $\operatorname{Spec}\mathbb{Z}$ with itself over $\mathbb{Z}$ collapses back into $\operatorname{Spec}\mathbb{Z}$. It does not create a 2-dimensional surface on which intersection cycles can cross. 

To create the required surface, one must take the product over a deeper base field, symbolically $\mathbb{F}_1$:
$$ \operatorname{Spec}\mathbb{Z} \times_{\mathbb{F}_1} \operatorname{Spec}\mathbb{Z} $$
While formalisms for this exist (Connes-Consani scaling site, Kurokawa zeta derivations), the resulting intersection pairing is explicitly identical to the Weil explicit formula. 
Thus, proving the Hodge Index Theorem (positivity) on $\operatorname{Spec}\mathbb{Z} \times_{\mathbb{F}_1} \operatorname{Spec}\mathbb{Z}$ is mathematically exactly Weil Positivity.

**Conclusion:** A rigorous intersection theory exists. However, its positivity (the Hodge Index Theorem analogue) cannot be proven using standard geometric techniques because the 2-dimensional surface is not a standard scheme, and proving its positivity is circularly equivalent to RH.
