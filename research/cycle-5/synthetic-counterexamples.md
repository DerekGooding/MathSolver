# Synthetic Counterexamples and Structural Preservation

This document explores artificial entire functions that preserve various subsets of the Riemann zeta function's structural properties, with the goal of isolating which specific ingredients are necessary to prevent off-line zeros.

## Model A: Functional Equation + Symmetry
- **Properties:** Satisfies a functional equation $\xi_A(s) = \xi_A(1-s)$ and $\overline{\xi_A(s)} = \xi_A(\bar{s})$.
- **Construction:** $L$-functions of Maass forms or simple linear combinations of zeta functions, e.g., $F(s) = c_1 \zeta(s) + c_2 \zeta(s)$.
- **Zero Distribution (Off-line Zeros):** Davenport-Heilbronn functions are classic examples. By taking a linear combination of $L$-functions with functional equations but no Euler product, one easily generates infinitely many off-line zeros.
- **Conclusion:** Functional equation and symmetry are completely insufficient to prevent off-line zeros.

## Model B: Functional Equation + Euler-like Series
- **Properties:** Has a Dirichlet series expansion $F(s) = \sum_{n=1}^\infty a_n n^{-s}$ and a functional equation.
- **Construction:** Using modular forms of higher level where the coefficients $a_n$ are multiplicative but do not arise from an exact Euler product of degree 1 or 2 (or combinations that break the full Euler product).
- **Zero Distribution (Off-line Zeros):** The Epstein zeta function $\zeta_Q(s)$ for certain quadratic forms $Q$. It has a Dirichlet series and a functional equation, but lacks an Euler product. It is known to have zeros off the critical line (e.g., for $Q(x,y) = 5x^2 + 4xy + 5y^2$).
- **Conclusion:** A Dirichlet series and functional equation alone cannot confine zeros to the critical line. The lack of an Euler product is fatal.

## Model C: Functional Equation + Positive Coefficients
- **Properties:** Functional equation plus Dirichlet coefficients $a_n \ge 0$.
- **Construction:** Linear combinations of Dedekind zeta functions of fields with the same discriminant, or specifically crafted Dirichlet series.
- **Zero Distribution (Off-line Zeros):** Certain linear combinations $c_1 \zeta_{K_1}(s) + c_2 \zeta_{K_2}(s)$ with positive coefficients can still produce off-line zeros if the Euler product is lost.
- **Conclusion:** Positivity of coefficients does not enforce the critical line. It influences the behavior of the real axis and right half-plane, but not the critical strip's interior dynamics.

## Model D: Functional Equation + Zero Density Bounds
- **Properties:** Satisfies a functional equation and strong zero-density estimates $N(\sigma, T) \ll T^{c(1-\sigma)}$.
- **Construction:** Functions in the Selberg class of higher degree where the Euler product is artificially perturbed at a sparse set of primes.
- **Zero Distribution (Off-line Zeros):** While the vast majority of zeros might cluster near the critical line (or on it, in a statistical sense), isolated pairs of zeros can be placed arbitrarily off the line by modifying the local factors of a true $L$-function without destroying the global density bounds.
- **Conclusion:** Zero density bounds restrict the *number* of off-line zeros but cannot strictly prevent their existence. They provide statistical confinement, not absolute confinement.

## Model E: All Known Structural Properties EXCEPT Prime Coefficients
- **Properties:** Euler product, functional equation, Ramanujan bounds on coefficients, analytic continuation.
- **Construction:** Functions in the Selberg class where the coefficients $a_p$ are chosen arbitrarily (but satisfying Ramanujan bounds) rather than arising from a specific arithmetic geometry or representation theory source.
- **Zero Distribution (Off-line Zeros):** This is the grand open question of the Selberg class. If one uses a "fake" Euler product where the coefficients do not correspond to an actual arithmetic object, it's highly suspected that the analytic continuation might have natural boundaries or fail to have the exact functional equation required.
- **Conclusion:** The Euler product over primes is the critical ingredient. The structural interplay between the primes (Euler product) and the gamma factors (Functional equation) is likely what rigidly forces all zeros onto the critical line. The mechanism is a deep, unyielding resonance between additive and multiplicative structures.
