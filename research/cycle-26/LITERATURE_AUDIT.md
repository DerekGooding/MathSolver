# LITERATURE_AUDIT.md: Existing Results on Arithmetic Method Limitations

## 1. Hamburger's Converse Theorem (1921)

**Result:** If F(s) satisfies the functional equation of zeta(s) (same gamma factor, same pole,
same residue) and has a Dirichlet series with appropriate convergence, then F(s) = zeta(s).

**Relevance:** THIS IS THE KEY THEOREM for the Level 4 countermodel question. Hamburger's theorem
states that the functional equation of zeta ALONE (with a Dirichlet series representation and
appropriate growth) forces F = zeta. If correct, there is no Level 4 countermodel -- any
function satisfying the exact zeta functional equation and having an ordinary Dirichlet series
is zeta itself.

**Precise statement (Hamburger 1921):** If F(s) = sum_{n=1}^{inf} a_n / n^s has abscissa of
convergence < infinity, satisfies (2pi)^{-s} Gamma(s) F(s) = (2pi)^{-(1-s)} Gamma(1-s) F(1-s)
[i.e., the standard Riemann xi functional equation], and has at most a simple pole at s=1, then
F(s) = c * zeta(s) for some constant c.

**Implication:** If Hamburger's theorem applies, then ANY function satisfying the exact zeta
functional equation IS (a multiple of) zeta(s). Therefore a "Level 4 countermodel" -- a function
with the exact zeta gamma factor and an off-line zero -- CANNOT EXIST. The only function at
Level 4 is zeta itself, and asking whether it has an off-line zero is exactly RH.

**Status:** ESTABLISHED THEOREM. This substantially sharpens the boundary.

**Consequence for Cycle 26:**
The Riemann Rigidity Obstruction, as formalized, has the following clean structure:

    Level 3 (Beurling + PNT): INSUFFICIENT (countermodels exist in principle)
    Level 4 (exact zeta functional equation): COLLAPSES TO ZETA BY HAMBURGER
    Level 5 (ordinary primes): IS ZETA. Question = RH.

The boundary is therefore between Level 3 and Level 4/5 -- not between Level 5 and Level 6
as previously described. The EXACT ZETA FUNCTIONAL EQUATION is the rigidity mechanism
separating Beurling systems from the ordinary zeta function.

---

## 2. Beurling-Nyman Criterion

**Result:** RH is equivalent to the density in L^2(0,1) of the span of {rho_theta : theta in (0,1)}.
**Relevance:** RH-equivalent criterion. Not an independent proof route. CLASSIFICATION: EQUIVALENT.

---

## 3. Voronin Universality Theorem (1975)

**Result:** zeta(s) approximates any non-vanishing analytic function uniformly on compact
subsets of {1/2 < Re(s) < 1}.
**Relevance:** Shows the critical strip is "dense" in a function-space sense. Does not force
zeros onto the critical line. CLASSIFICATION: UNRELATED TO HORIZONTAL RIGIDITY.

---

## 4. Converse Theorems for Automorphic Forms (Weil 1967, Hecke)

**Result:** An L-function satisfying a functional equation and having suitable Euler product
structure is automorphic (i.e., corresponds to a modular form).
**Relevance:** Converse theorems in the GL(1) case are closely related to Hamburger's theorem.
For GL(n), converse theorems (Cogdell-Piatetski-Shapiro) force automorphicity from functional
equations. Automorphic L-functions are expected to satisfy GRH.
**Status of "automorphic implies GRH":** OPEN. Automorphicity is expected to imply GRH
but this implication is not proved. CLASSIFICATION: OPEN.

---

## 5. The Selberg Orthogonality Conjecture

**Result:** Conjectural identity for Selberg class L-functions that would imply multiplicative
independence of prime distributions.
**Status:** CONJECTURAL. Not proved. CLASSIFICATION: HEURISTIC.

---

## 6. Diamond-Montgomery-Vorhauer (2006) on Beurling Primes

**Result:** Constructs Beurling prime systems with large oscillations in the prime counting
function, including systems where the analog of PNT fails or holds with pathological error terms.
**Relevance:** Confirms that Beurling systems with PNT can have different analytic properties
from ordinary primes. CLASSIFICATION: ESTABLISHED. Relevant for Level 3 countermodels.

---

## Synthesis: The Critical New Finding

**Hamburger's Theorem (1921) resolves the Level 4 question:**

There is NO Beurling system with the exact zeta functional equation other than zeta itself
(up to a constant). Therefore:
- The boundary is between Level 3 (Beurling with PNT) and Level 4 (exact zeta functional equation).
- Level 4 IS zeta(s) (by Hamburger).
- The exact zeta functional equation IS the arithmetic rigidity mechanism -- it forces the
  Beurling system to BE the ordinary primes.

**This is the genuine arithmetic information distinguishing zeta from synthetic countermodels.**

The Riemann Rigidity Obstruction can now be restated with precision:

> The exact zeta functional equation (Hamburger's theorem) forces F = c * zeta.
> The question of whether zeta satisfies RH is then the Riemann Hypothesis itself.
> No additional rigidity mechanism between "exact functional equation" and "RH" is known.
> The final missing theorem is: zeta(s) satisfies RH -- i.e., the Riemann Hypothesis itself.

**The obstruction is not a gap in our proof methods. The obstruction IS RH.**

This is the sharpest possible formulation after 26 cycles.
