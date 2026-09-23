# SELF_ADJOINTNESS.md: The Central Obstruction

## Phase 4: Self-Adjointness Audit

For a Hilbert-Pólya proof of RH, an operator $H$ must be proven to be self-adjoint. This means $H = H^*$ (the domains must be exactly equal, not just symmetric on a dense subspace).

### 1. Berry-Keating $H = xp$
- **Domain:** Dense subspace of $L^2$.
- **Symmetry:** Yes, $(xp+px)/2$ is symmetric.
- **Self-Adjointness:** $xp$ has equal deficiency indices on suitable cutoffs and admits self-adjoint extensions.
- **The Catch:** Which extension? The choice of boundary conditions (which fixes the exact extension) dictates the discrete spectrum. Finding the *specific* extension that gives the Riemann zeros requires feeding the explicit formula into the domain boundary. Thus, the specific self-adjoint operator is not independent of the zeros.

### 2. Connes' Cutoff Space
- **Domain:** Functions on the adele class space orthogonal to specific characters.
- **Symmetry:** The scaling generator is symmetric.
- **Self-Adjointness:** Depends strictly on the positivity of the inner product. 
- **The Catch:** If there is an off-line zero, the inner product is indefinite (a Pontryagin space), and the operator is *not* self-adjoint on a Hilbert space.

### Summary
No candidate operator is unconditionally self-adjoint on a Hilbert space while simultaneously possessing a spectrum that matches the exact Riemann zeros. The self-adjointness step always hides an RH-equivalent assumption (either boundary conditions or metric positivity).
