# CYCLE63_WEIGHTS_PURITY.md

## Weights, Purity, and the Polarization Bottleneck

### Phase 8 & 9: Purity vs Functional Equation
We must separate Functional Equation Symmetry from Purity.
- **Symmetry (Duality):** If $\alpha$ is an eigenvalue of Frobenius, Poincaré duality ensures $q/\alpha$ is also an eigenvalue. This is satisfied by eigenvalues *off* the critical line (e.g., $q^{0.2}$ and $q^{0.8}$).
- **Purity (RH):** The condition that exactly $|\alpha| = q^{1/2}$.

### Phase 10: The Hodge-Riemann Positivity Requirement
How does one restrict the symmetric pair to exactly the critical line?
In Deligne's proof, one constructs a bilinear pairing $Q(x, y)$ (the polarization) that is invariant under Frobenius: $Q(F x, F y) = q Q(x, y)$. 
If (and ONLY if) this pairing is **Positive Definite** ($Q(x, x) > 0$), then the eigenvalues of $F$ are rigidly forced to have magnitude exactly $q^{1/2}$.

If a candidate geometry (like the absolute $F_1$ geometry of $\operatorname{Spec}\mathbb{Z}$) fails to independently construct a strictly positive-definite polarization from projective intersection theory, it mathematically permits impure eigenvalues while perfectly satisfying all trace formulas and functional equations. Purity is 100% dependent on Positivity.
