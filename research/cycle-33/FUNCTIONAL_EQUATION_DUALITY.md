# FUNCTIONAL_EQUATION_DUALITY.md

## Phase 12: Duality vs Positivity

In the Grothendieck-Deligne mechanism, Poincaré Duality for étale cohomology establishes that $H^i$ is dual to $H^{2d-i}$. For a curve ($d=1$), $H^1$ is self-dual. 
This duality forces the eigenvalues of Frobenius to be symmetric: if $\alpha$ is an eigenvalue, so is $q/\alpha$.

### The Arithmetic Translation
For $\zeta(s)$, this duality manifests as the functional equation: $\zeta(s) \leftrightarrow \zeta(1-s)$. 
If $\rho$ is a zero, $1-\rho$ is a zero. 

### Symmetry does not force Purity
Duality ensures the zeros are symmetric around the critical line $\Re(s) = 1/2$. 
**It does not force them onto the line.**
An off-line pair $\rho = 0.8 + 14i$ and $1-\rho = 0.2 - 14i$ perfectly satisfies the duality symmetry. 

To force the zeros *onto* the line requires forcing the absolute magnitude of the eigenvalues to be exactly $\sqrt{q}$. That requires the Hodge Index Theorem / Positivity. 

**Conclusion:** Duality (the functional equation) is fully established for $\operatorname{Spec}\mathbb{Z}$ (e.g., via Tate's thesis). But duality is insufficient to prove Purity (RH). The geometric frameworks that beautifully explain the functional equation via arithmetic Poincaré duality do not automatically yield RH.
