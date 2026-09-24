# WEIGHT_HALF_AUDIT.md

## Phase 5 & 25: Weight 1/2 Rigidity Test

Mochizuki’s published discussion connects IUT, Gaussian integration, Hodge-Arakelov theory, and the Riemann Hypothesis through a common "weight 1/2" theme. We must determine if this is a forcing theorem or a rhetorical analogy.

### What is Weight 1/2?
In the context of theta functions and Hodge-Arakelov theory, the "weight 1/2" refers to the scaling behavior of the classical Jacobi theta function under inversion:
$$ \theta(1/x) = x^{1/2} \theta(x) $$
This square-root scaling (the Tate semi-twist) dictates the fundamental symmetry of the explicit formula.

### Does Weight 1/2 Force Zeros to the Critical Line?
When we take the Mellin transform of a function obeying $F(1/x) = x^{1/2} F(x)$, we obtain an analytic function $\Xi(s)$ that perfectly satisfies the symmetric functional equation:
$$ \Xi(s) = \Xi(1-s) $$
The weight 1/2 of the theta function is absolutely mathematically synonymous with the $s \leftrightarrow 1-s$ symmetry of the zeta function.

However, as rigorously established in `iut_countermodel.py`, a function can possess the *exact* weight 1/2 scaling law (perfect $s \leftrightarrow 1-s$ symmetry) while possessing off-line zeros! The Davenport-Heilbronn counterexamples and our synthetic models demonstrate that the functional equation is structurally blind to horizontal zero displacement.

**Verdict:** The "weight 1/2" phenomenon in IUT is a profound geometric observation about the functional equation. But it is not a new theorem. Asserting that "IUT's weight 1/2 proves RH" is mathematically identical to asserting that "the functional equation proves RH"—a statement known to be categorically false.
