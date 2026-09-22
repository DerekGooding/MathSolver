# Literature Audit: Von Mangoldt Positivity and Zero Location

## 1. Beurling Generalized Primes and RH Failures

**Authors:** Beurling (1937), Lagarias (various), Diamond-Montgomery-Vorhauer (2006), Zhang (various).

**Key result:** Beurling (1937) showed that if N_P(x) = x + O(x / log^gamma(x)) with gamma > 3/2, then PNT holds for the Beurling system. This does NOT imply RH.

**Relevance:** Beurling prime systems with Lambda_P >= 0 can have zeros off Re(s) = 1/2. This shows Lambda positivity is insufficient in the Beurling setting. **Unconditional.**

## 2. Davenport-Heilbronn and Functional Equation Without Euler Product

**Authors:** Davenport-Heilbronn (1936), later Voronin (universality context).

**Key result:** Linear combinations of Dirichlet L-functions can satisfy a functional equation and have zeros with Re(rho) > 1/2. These constructions lack a standard Euler product.

**Relevance:** Shows functional equation alone is insufficient. The absence of a single Euler product is the distinguishing feature from ordinary L-functions. **Unconditional.**

## 3. Li's Criterion

**Author:** Li (1997), Keiper (1992 prior observations).

**Key result:** All Li coefficients lambda_n = sum_rho [1 - (1 - 1/rho)^n] are non-negative if and only if all nontrivial zeros of zeta satisfy Re(rho) = 1/2.

**Relevance:** This is an RH-equivalent criterion expressed in terms of summed zero data. It is not an independent arithmetic criterion.

**Classification: KNOWN EQUIVALENCE.** Not an independent route.

## 4. Weil's Explicit Formula and Positivity Criterion (1952)

**Author:** Weil (1952).

**Key result:** The distribution of zeros of L-functions is equivalent via the explicit formula to positivity of a quadratic functional W(f,f) >= 0.

**Relevance:** This is the central positivity criterion. All Cycles 1-25 repeatedly encounter this as the boundary. **Established theorem.**

## 5. Selberg Class Conjectures

**Author:** Selberg (1992), Kaczorowski-Perelli (various).

**Key results:** The Selberg class is defined by analytic continuation, functional equation, Euler product, Ramanujan hypothesis, and Ramanujan conjecture. The Generalized Riemann Hypothesis for all Selberg class elements is open. Degree-1 elements are conjectured to be Dirichlet L-functions.

**Relevance:** No theorem derives RH from Selberg axioms alone. **The implication is OPEN.**

## 6. Nyman-Beurling Criterion

**Authors:** Nyman (1950), Beurling (1955), later Burnol, Balazard-Saias.

**Key result:** RH is equivalent to the completeness of {f_theta(x) = {theta/x} - theta * {1/x} : theta in (0,1]} in L^2(0,1).

**Relevance:** An RH-equivalent formulation using the fractional-part functions of 1/x. Not an independent proof mechanism. **EQUIVALENT.**

## 7. Hardy's Theorem and the Distribution of Zeros (1914)

**Author:** Hardy (1914), Hardy-Littlewood, Selberg, Levinson, Conrey.

**Key result:** Infinitely many zeros of zeta lie on Re(s) = 1/2. More than 40% of zeros lie on Re(s) = 1/2 (Conrey).

**Relevance:** Shows substantial zeros are on the critical line but does not force ALL zeros there. **Unconditional partial result.**

## 8. Zero-Density Estimates

**Authors:** Ingham (1940), Huxley (1972), Jutila, numerous others.

**Key result:** N(sigma, T) << T^{A(1-sigma)} (log T)^B for sigma > 1/2. This bounds zeros off the critical line but does not eliminate them.

**Relevance:** Powerful but insufficient. Zero density does not imply RH. **Unconditional but insufficient.**

## 9. Completely Monotone Dirichlet Series

**Authors:** Widder (Laplace Transform, 1946), Bernstein theorem.

**Key result:** A function F is the Laplace transform of a non-negative measure iff F is completely monotone on (0,inf). The function -zeta'(sigma)/zeta(sigma) is completely monotone on sigma > 1.

**Relevance:** As shown in VON_MANGOLDT_AUDIT.md, complete monotonicity of -zeta'/zeta on the real axis does not constrain zeros in the critical strip. **No implication toward RH.**

## 10. Turán's Power Sum Method

**Author:** Turán (1948, 1961 book).

**Key result:** Conditional results showing that if partial sums sum_{n<=N} n^{-s} are non-zero in regions, then zeros are constrained. But the unconditional results are weak.

**Relevance:** Insufficient for RH. **Conditional results only.**

## Summary

The literature confirms that no arithmetic property between "Lambda >= 0" and "Weil positivity" is currently known to independently imply RH. The boundary identified in Cycles 17-25 is confirmed to be the genuine mathematical boundary.
