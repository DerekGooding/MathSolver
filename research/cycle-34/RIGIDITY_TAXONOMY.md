# RIGIDITY_TAXONOMY.md

## Phase 3: The Rigidity Classes

We classify the endpoints of the known RH architectures.

1. **Class P (Quadratic-Form Positivity):** $W(f, f) \ge 0$. 
   - *Status:* Exactly equivalent to RH (Weil's criterion).
2. **Class S (Self-Adjointness):** Operator $H$ on a Hilbert space has real spectrum.
   - *Status:* Equivalent to Class P if the trace matches the explicit formula.
3. **Class G (Geometric Purity):** $|\alpha| = q^{1/2}$. 
   - *Status:* Translates strictly to $\Re(\rho)=1/2$. Identical to RH.
4. **Class H (Hodge-Index Negativity):** Intersection pairing $\langle D, D \rangle \le 0$.
   - *Status:* On the scaling site, evaluates exactly to $-W(f)$. Equivalent to Class P.
5. **Class T/L (Total Positivity / Laguerre-Pólya):** $\Xi(z)$ is the Fourier transform of a totally positive kernel.
   - *Status:* Equivalent to real roots for $\Xi$, which is exactly RH.
6. **Class Z (Direct Horizontal Localization):** Analytical contour integrals proving roots lie on the line.
   - *Status:* Direct RH.
7. **Class C (Arithmetic Inequalities):** E.g., $\sigma(n) \le H_n + e^{H_n} \log(H_n)$.
   - *Status:* Equivalent to RH via elementary bounding theorems (Robin/Lagarias).
8. **Class A (Algorithmic / Finite-Certificate):** A terminating decision procedure.
   - *Status:* Would imply Class Z if true, but no generic equivalence.

### The Collapse
Classes P, S, G, H, T, and L are functionally identical. They are the same mathematical property expressed in different categorical dialects (Analysis, Operators, Geometry, Intersection Theory, Heat Flow). 
Class C (Arithmetic) stands apart as a strictly different formulation that does not involve spectral traces.
