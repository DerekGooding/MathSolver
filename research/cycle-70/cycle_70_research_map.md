# CYCLE 70 RESEARCH MAP

## A. Exhausted Approaches

| Approach | What was attempted | Strongest Result | Precise Obstruction | Status |
|----------|--------------------|------------------|---------------------|--------|
| **Operator Bounding ($L^2$)** | Bound $A_L - P_L$ norms | $2e^L/L \le \sup(P_L) \le Ce^L$ | Prime side grows exponentially; archimedean decays polynomially | Proved / Dead End |
| **GUE/Statistical Physics** | Bulk zero spacing | Local density equivalence | Density-zero escape hatch | Proved / Dead End |
| **Condensed Math / Liquid spaces**| Morphisms on Spec Z | Topological completeness | Admits Davenport-Heilbronn countermodels | Proved / Dead End |
| **Additive Combinatorics** | Prime configurations | $L^p$ bounds | Blind to logarithmic phase shifts | Proved / Dead End |
| **O-minimality** | Tame complexity bounds | Gamma factor winding | Invariant to $\sigma \ne 1/2$ horizontal shifts | Proved / Dead End |
| **Finite Fourier/CRT Towers**| Cyclic arithmetic | Finite trace identities | Exact multiplicativity lost upon truncation | Proved / Dead End |
| **Absolute Geometry ($F_1$)**| Arithmetic Lefschetz | Hodge Index reduction | Dimension 1 lacks ambient space for polarization | Proved / Dead End |
| **CCM Spectral Triples** | Noncommutative geometry | Numerical low zero match | Prime tail $L^\infty$ convergence is RH-equivalent | Proved / Dead End |

## B. Partially Explored Approaches

* **Weil Positivity Structure:** We know RH $\iff W(\phi) \ge 0$. We know $W(\phi) = \text{Archimedean} - \text{Prime} + \text{Spectral}$. We know that $L^2$ bounding of the pieces fails. But the structural *factorization* of the complete $W(\phi) = \langle T\phi, T\phi \rangle$ has not been constructed.
* **Reproducing Kernel Hilbert Spaces (de Branges):** The theory of entire functions of the Hermite-Biehler class constructs Hilbert spaces where orthogonal expansions correspond to zeros. This directly embeds the $\sum \hat{\phi}(\rho)$ structure, but the exact Riemann space construction is incomplete.
* **Hilbert-Pólya / Self-Adjoint Trace:** A direct continuous operator $H$ such that $\operatorname{Tr}(F(H)) = W(F)$. We know generic $T_L = A_L - P_L$ fails, but an exact scattering or transfer operator on a suitable quotient space might exist.

## C. Genuine Gaps (The Focus for Cycle 70)

1. **The Exact Factorization:** Does there exist an operator $T$ such that $W(\phi) = \| T \phi \|^2$ unconditionally? Or does an off-line zero algebraically obstruct this factorization?
2. **Phase Mismatch Structure:** We have computationally shown that off-line zeros cause $\hat{h}(\gamma)\overline{\hat{h}(\bar{\gamma})}$ to have negative real part. Can we build a canonical inner product space where this phase mismatch explicitly breaks positive-definiteness?
3. **Trace Formula Inversion:** What is the minimal geometric or dynamical object whose exact Selberg/Guinand trace formula is the Weil explicit formula? 

## Action Plan
1. Avoid generic bounds on the prime-sum.
2. Investigate the phase-mismatch mechanism algebraically.
3. Search for a factorization $W(h*h^*) = \| \mathcal{T} h \|^2$.
