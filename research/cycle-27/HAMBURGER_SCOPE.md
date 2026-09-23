# HAMBURGER_SCOPE.md: The Exact Scope of Hamburger's Theorem

## The Precise Theorem

Hamburger (1921) proved the following:

**Theorem (Hamburger 1921):** Let F(s) = sum_{n=1}^{inf} a_n / n^s be a Dirichlet series
satisfying:

  (H1) The series converges in some half-plane Re(s) > sigma_0.
  (H2) F(s) extends to a meromorphic function on C with a SINGLE simple pole, at s = 1,
       with residue 1.
  (H3) F(s) satisfies the functional equation:
       xi_F(s) := pi^{-s/2} Gamma(s/2) F(s) = pi^{-(1-s)/2} Gamma((1-s)/2) F(1-s) = xi_F(1-s).
  (H4) F(s) is of finite order in every vertical strip sigma_1 <= Re(s) <= sigma_2.

Then F(s) = zeta(s).

---

## Separation of Components

### The Theorem

Under hypotheses H1-H4, the conclusion is F = zeta exactly (not F = c * zeta for some
constant c, because the residue normalization in H2 fixes the constant c = 1).

If H2 is weakened to "residue r at s = 1," the conclusion becomes F = r * zeta(s).

### What H1 Provides

The Dirichlet series representation with integer denominators n^s is essential. A function
satisfying H2-H4 but admitting only a general Mellin-type representation (not necessarily
with a Dirichlet series with INTEGER n) would not be forced to equal zeta. The integrality
of the indexing (n = 1, 2, 3, ...) is the arithmetic input that pins down the object.

### What H2 Provides

The single pole at s = 1 eliminates L-functions with other poles (e.g., L-functions of
algebraic tori with multiple poles). Removing H2 or placing poles elsewhere yields objects
other than zeta.

### What H3 Provides

The EXACT zeta functional equation, with the exact gamma factor pi^{-s/2} Gamma(s/2).
This is the key rigidity. Functions with different gamma factors satisfy different functional
equations and are (potentially) different L-functions. For example, L(s, chi) for a Dirichlet
character chi satisfies a different functional equation (with conductor q and different gamma
factors). Hamburger does NOT apply to those.

### What H4 Provides

The finite-order condition prevents pathological behavior (e.g., essential singularities in
vertical strips). This is a mild growth condition satisfied by all standard L-functions and
by zeta in particular.

---

## What Hamburger Does NOT Prove

**Does NOT prove:** That the Dirichlet series coefficients a_n must be exactly 1.
The PROOF works by showing F = zeta via uniqueness of analytic continuation, not by
proving the coefficient sequence is {1, 1, 1, ...} first.

**Does NOT prove:** RH for zeta(s). The theorem says F = zeta. It says nothing about
where the zeros of zeta are.

**Does NOT prove:** That no function with a different normalization can satisfy a similar
functional equation. Functions with conductors q > 1 (like Dirichlet L-functions) satisfy
different functional equations and are not covered.

**Does NOT prove:** That the conclusion holds with weaker convergence or growth hypotheses.
Various authors (Knopp, Chandrasekharan-Narasimhan) have studied what happens when H1
or H4 are weakened; the conclusion can fail.

---

## Key Subtlety: The Role of Integer Indexing

The hypothesis H1 is NOT merely "F has a Dirichlet-like representation." It requires:

  sum_{n=1}^{inf} a_n / n^s   with n ranging over POSITIVE INTEGERS.

This is the arithmetic heart of the theorem. A Beurling zeta function sum_{n in Beurling integers} / n^s
indexed over non-integer Beurling generalized integers does NOT satisfy H1 (unless the
Beurling integers happen to be exactly the ordinary integers). Therefore:

**Hamburger's theorem does NOT apply to Beurling zeta functions.**

The theorem rules out ordinary Dirichlet series countermodels; it does not rule out all
synthetic constructions with similar analytic properties.

---

## Weaker Versions That Fail

**Attempt:** Suppose we drop H1 entirely and only require H2-H4. Then functions satisfying
the Riemann functional equation but not having an ordinary Dirichlet series representation
can exist -- for example, certain Mellin transforms of measures.

**Attempt:** Suppose we replace H4 with a weaker condition (e.g., subexponential order).
This may allow additional solutions.

**Attempt:** Suppose we allow a_n to be complex (not just real or nonnegative). Hamburger's
original proof works for complex coefficients, so this does not weaken the theorem.

---

## Implications for the Research Program

Hamburger's theorem establishes:

  "The only ordinary Dirichlet series satisfying the exact Riemann functional equation with
  a single pole at s=1 with residue 1 and finite order is zeta(s)."

This eliminates the need to search for "other functions satisfying the same functional equation."
There are none in the ordinary Dirichlet series class.

The mathematical problem therefore restricts entirely to understanding the zeros of zeta(s)
itself. This is the second boundary investigated in Cycle 27.

---

## A Critical Caveat for Prior Cycles

Cycle 26 stated: "The exact functional equation forces F = zeta." This is approximately
correct but incomplete. The functional equation alone does NOT force F = zeta. The combination:

  Exact functional equation (H3) + Ordinary Dirichlet series (H1) + Single pole (H2) + Finite order (H4)

is required. H3 alone is far from sufficient. A Davenport-Heilbronn function satisfies a
functional equation but is not zeta. Therefore the Cycle 26 shorthand "exact functional
equation implies F = zeta" is an overstatement and must be corrected.

**Correction to Cycle 26:** The boundary is not "exact functional equation" but rather
"exact functional equation + ordinary Dirichlet series + single pole + finite order."
The full Hamburger package, not the functional equation alone, forces F = zeta.
