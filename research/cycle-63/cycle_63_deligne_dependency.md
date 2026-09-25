# CYCLE63_DELIGNE_DEPENDENCY.md

## Deligne's Purity Dependency Graph

### Phase 1 & 2: The Exact Rigidity Theorem
Deligne's *La Conjecture de Weil II* establishes the Riemann Hypothesis for smooth projective varieties over finite fields. The dependency graph to achieve purity ($|\alpha| = q^{i/2}$) is exactly:

1. **Geometric Variety $X$** $\to$
2. **Étale Cohomology $H^i(X, \mathbb{Q}_\ell)$** (Finite-dimensionality) $\to$
3. **Geometric Frobenius Endomorphism $F^*$** $\to$
4. **Lefschetz Trace Formula** (Connects rational points to $\sum (-1)^i \operatorname{Tr}(F^*)$) $\to$
5. **Functional Equation** (Via Poincaré Duality) $\to$
6. **Lefschetz Pencils** (Fibering $X$ into hyperplane sections to use induction on dimension) $\to$
7. **Hard Lefschetz Theorem & Hodge-Riemann Bilinear Relations** $\to$
8. **Positivity of Polarization** (The intersection pairing on primitive cohomology is definite) $\to$
9. **Tensor Amplification Trick** (Evaluating the trace on $(X \times X)^k$ to bound eigenvalues) $\to$
10. **Purity Theorem** ($|\alpha| = q^{i/2}$).

### The Pointwise Rigidity Step
The exact step that turns cohomological symmetry into an absolute-value bound (preventing horizontal eigenvalue drift) is **Step 8: Positivity of Polarization**. 
Cohomology, Frobenius, and Trace Formulas alone only force the symmetry $\alpha \leftrightarrow q/\bar{\alpha}$. It is the strict positivity of the geometric intersection form (Hodge-Index theorem / Castelnuovo-Severi) that enforces the pointwise $L^\infty$ bound on the eigenvalues.
