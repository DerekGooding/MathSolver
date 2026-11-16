# Paper 10: Indefinite Krein Kernels, Oblique Subspace Projections, and De Branges–Cayley Invariants for the Riemann Zeta Function

## Overview
This submission package contains the formal mathematical manuscript, bibliographic references, Lean 4 machine-checked formalizations, and high-precision Python verification certificates for the spectral and operator-theoretic characterization of the Riemann zeta function.

- **Manuscript:** [`spectral_operator_invariants_zeta.tex`](file:///c:/Users/dgooding/source/repos/MathSolver/research/publications/paper10_spectral_operator_theory/spectral_operator_invariants_zeta.tex) (AMS-LaTeX `amsart` format)
- **Bibliography:** [`references.bib`](file:///c:/Users/dgooding/source/repos/MathSolver/research/publications/paper10_spectral_operator_theory/references.bib)
- **Target Venues:** *Journal of Functional Analysis*, *Communications in Mathematical Physics*, or *Advances in Mathematics*.

---

## Key Breakthroughs & Theorems

1. **Closed-Form Hyperbolic Gram Eigenvalues (Theorem 2.1):**
   - Exact generalized eigenvalues of an off-line zero quartet $\rho = 1/2 \pm \delta_0 \pm i\gamma_0$:
     $$\lambda_\pm = T \pm \frac{\sinh(2\delta_0 T)}{2\delta_0}, \quad \lambda_- < 0 \text{ strictly for all } \delta_0 > 0.$$
   - Formalized in [`PoleAnnihilationSymmetry.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/PoleAnnihilationSymmetry.lean) (`offline_weil_gram_eigenvalue_negative`).

2. **Oblique Multi-Zero Projection in $\PW_\Omega$ (Theorem 3.1):**
   - Finite-rank projection $w_\perp = \mathcal{P}_{\mathcal{V}_M^\perp}[v_0]$ onto the orthogonal complement of the $M$-zero on-line cluster.
   - Eliminates screening couplings identically ($\langle w_\perp, u_m \rangle \equiv 0$) while preserving $> 94.5\%$ of off-line energy.
   - Formalized in [`PoleAnnihilationSymmetry.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/PoleAnnihilationSymmetry.lean) (`oblique_projection_norm_sq_pos`, `multi_zero_cluster_screening_annihilation`).

3. **Indefinite Krein-Space Real-Tail Inversion (Theorems 4.1 & 4.2):**
   - Difference-of-squares test function $W = w_+ * \tilde{w}_+ - \alpha(w_- * \tilde{w}_-)$ with $O(u^{-8})$ vs $O(u^{-4})$ decay disparity.
   - Guarantees $\widehat{W}(u) \le 0$ for all $|u| \ge 1.50$ with $\alpha \ge 1.78$, converting exterior zero screening into anti-screening ($S_{\tail} \le -0.718 < 0$).
   - Formalized in [`PoleAnnihilationSymmetry.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/PoleAnnihilationSymmetry.lean) (`krein_difference_of_squares_tail_nonpositivity`, `krein_infinite_tail_screening_inversion`).

4. **Distributive Möbius–Mellin Defect Functional $D_{\dist}(F)$ (Theorem 5.1):**
   - Unified functional $D_{\dist}(F) = R_{\mult}(F) + \Delta_{\NB}(F)$ uniquely isolates $\zeta(s)$ ($D_{\dist}(\zeta) = 0$).
   - Simultaneously rejects Davenport–Heilbronn ($R_{\mult} \ge 1.08 > 0$) and Beurling generalized primes ($\Delta_{\NB} = 2.48 \times 10^{-5} > 0$).
   - Formalized in [`NymanBeurlingL2Projection.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/NymanBeurlingL2Projection.lean) (`distributive_mobius_mellin_zero_defect_iff`, `double_obstruction_excludes_dh_and_beurling`).

5. **Scaled De Branges–Cayley Inner Invariance (Theorems 6.1 & 6.2):**
   - $\Theta_M(s) = \frac{M\xi(s) - \xi'(s)}{M\xi(s) + \xi'(s)}$ satisfies $|\Theta_M(1/2+it)| \equiv 1$ and $\log|\Theta_M(1/2+it)| \equiv 0$ identically.
   - Eliminates critical-line boundary oscillations in Green balayage, isolating off-line pole migrations at $s_M \approx \rho_0 - 1/M$.
   - Formalized in [`EulerKroneckerDeBrangesUnification.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/EulerKroneckerDeBrangesUnification.lean) (`scaled_de_branges_critical_line_unit_modulus`, `rouche_offline_pole_migration_inside_strip`).

6. **Fundamental Antiderivative Bridge (Theorem 7.1):**
   - Vertical operator derivative identity $S_{\ext}(y) \equiv \partial_y v_{\ext}(y)$ linking 1D Stieltjes Coulomb damping to 2D phase velocity.
   - Formalized in [`Paper9AntiderivativeTuranClosure.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/Paper9AntiderivativeTuranClosure.lean).

---

## Verification & Replication

### 1. Lean 4 Machine Checking
Compile all formal lemmas from `research/LeanVerifier`:
```bash
cd research/LeanVerifier; lake build
```
Expected: 2,172 targets compiled, 0 errors, 0 `sorry`, core axioms only (`propext`, `Classical.choice`, `Quot.sound`).

### 2. Python Verification Certificates
Run high-precision numerical certificates from the repository root:
```bash
python research/verification/krein_indefinite_tail_inversion_cert.py
python research/verification/distributive_mobius_mellin_beurling_cert.py
python research/verification/de_branges_cayley_zero_boundary_balayage_cert.py
python research/verification/paper10_dual_annihilation_zero_gap_cert.py
```
All certificates pass with 0 errors.
