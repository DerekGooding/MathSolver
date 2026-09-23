# CANDIDATE_RIGIDITY.md: Candidate Mechanisms for Horizontal Zero Localization

## Candidate 1: de Bruijn-Newman Lambda = 0

**Mechanism:** The de Bruijn-Newman constant Lambda is exactly 0 iff RH. Rodgers-Tao (2020)
proved Lambda >= 0 unconditionally. If Lambda could be bounded from above (Lambda <= 0),
RH would follow.

**Current state of Lambda <= 0:**

Lambda <= 0 was previously believed on heuristic grounds (originally de Bruijn, 1950) but is
mathematically equivalent to RH. Any proof of Lambda <= 0 IS a proof of RH.

**Path toward Lambda <= 0:** None currently known. The question reduces to:

  Can the heat-flow deformation of xi eventually be shown to preserve or reduce the imaginary
  parts of zeros (forcing them to remain real)?

This would require a new monotonicity theorem for the heat flow of xi that goes in the direction
opposite to Rodgers-Tao.

**Classification:** EQUIV. Lambda = 0 is RH. Lambda >= 0 is INDEP (proved). Lambda <= 0 is
the open direction.

---

## Candidate 2: Jensen Polynomial Full Hyperbolicity (Extension of GORZ 2019)

**Mechanism:** GORZ (2019) proved that for each fixed d, J^{d,n}_xi is hyperbolic for all
sufficiently large n. If hyperbolicity held for all d and all n simultaneously (not just
all sufficiently large n for each fixed d), this would imply RH.

**Current gap:** The GORZ result is asymptotic in n for each fixed d. The "all n" statement
for fixed d would require: no finite exceptional n for any d. This stronger statement is open.

**Type of argument:** The GORZ proof uses the normal distribution limit theorem -- for large n,
the Taylor coefficients of xi at the n-th derivative level approximate a Gaussian, and Gaussians
have hyperbolic Jensen polynomials. This asymptotic argument cannot by itself handle all n
simultaneously.

**Could this be extended?** Potentially, if a uniform bound on the exceptional n's as a
function of d could be established. But such a bound is currently unknown.

**Classification:** PARTIAL HORIZONTAL (GORZ result is INDEP but does not imply RH).

---

## Candidate 3: Proportion of Zeros Above 1/2

**Mechanism:** If proportion p of zeros are on Re(s) = 1/2, and p could be pushed to 1,
that would imply RH. Current best: p > 0.41.

**Obstacle:** All proportion arguments use mollification and lower bounds for on-line density.
They produce p > 1 - eps for any specific eps > 0 (not yet achieved), not p = 1. The gap
between "proportion 1" and "all zeros" is not merely quantitative -- it requires a qualitatively
different upper-bound argument for off-line zeros.

**Is proportion 1 achievable by current methods?** Unknown. The proportion is bounded above
by the quality of mollifiers; improvements are incremental, not exponential.

**Classification:** PARTIAL. Cannot be extended to full RH by current methods without a new idea.

---

## Candidate 4: Arithmetic Correlation Inequalities

**Mechanism:** An inequality of the form sum_{n <= X} Lambda(n) Lambda(n+h) >= f(h, X)
for some specific f, where f encodes enough horizontal information.

**Current state:** All unconditional results on prime correlations (GPY, Maynard, etc.) concern
the spacing of primes (Type V information) or the existence of prime gaps (not horizontal
zero information). None of the unconditional prime correlation results imply Type H information.

**Hardy-Littlewood conjecture (k-tuples):** Would give precise correlation formulas but is
unproved. Even if true, the correlation predictions are about prime spacings (Type V).

**Classification:** No known correlation inequality provides Type H information. INSUFFICIENT.

---

## Candidate 5: Operator with Independently Provable Self-Adjointness

**Mechanism:** Construct a Hilbert space operator H such that:
(a) Spec(H) = {Im(rho) : zeta(rho) = 0};
(b) H is self-adjoint by an independent theorem.

**Critical distinction:** (a) and (b) are separate requirements. Many proposed operators
satisfy (a) by construction (Berry-Keating, Connes) but have no independent proof of (b).

**Berry-Keating (1999):** Proposed H = xp - p x (the xp Hamiltonian) with symmetry-breaking.
The spectrum is heuristically the primes/zeros. No rigorous spectral correspondence.

**Connes (1999):** Proposed the adele class space L^2(A/Q^*). Zeros appear as "missing
spectrum." The trace formula is heuristic. Self-adjointness is not independently established.

**Can an operator be constructed without circular assumptions?**

For a truly independent spectral proof, the self-adjointness of H must follow from properties
of H that do not encode the zero locations. Currently no such construction exists.

**Classification:** OPEN. No independent self-adjointness theorem exists.

---

## Candidate 6: Strengthened Zero-Repulsion

**Mechanism:** Zero repulsion (zeros cannot cluster near each other) could, if strengthened
sufficiently, force zeros to lie on a specific line.

**Current repulsion theorems:** The classical Deuring-Heilbronn phenomenon (for Dirichlet
L-functions, not zeta) says that a real zero near s=1 "repels" other zeros. For zeta(s)
itself, Littlewood's theorem (1924) gives zero repulsion in the critical strip.

**Obstacle:** Known repulsion results control the DENSITY of zeros in small regions but
cannot force all zeros onto Re(s) = 1/2. They can prevent zeros from clustering in the
wrong location, but a single isolated zero at Re(rho) = 3/4 (for example) would not
violate any known repulsion theorem.

**Classification:** PARTIAL (Type B and partial Type H information). Cannot force full RH.

---

## Summary: Where Every Candidate Fails

| Candidate | Type | Status | Failure Point |
|-----------|------|--------|---------------|
| de Bruijn-Newman Lambda <= 0 | Full H | EQUIV to RH | Lambda <= 0 IS RH |
| GORZ Jensen polynomials | Partial H | INDEP | Asymptotic in n, not all n |
| Proportion p -> 1 | Partial H | PARTIAL | Gap from "proportion 1" to "all" requires qualitatively new bound |
| Correlation inequalities | V | INSUFFICIENT | Encode prime spacings, not horizontal location |
| Independent self-adjoint operator | Full H | OPEN | Self-adjointness not proved independently |
| Strengthened zero-repulsion | B + partial H | PARTIAL | Repulsion prevents clustering but not isolation |

**The pattern:** Every candidate either reduces to RH (circularity) or provides partial
information that falls short of forcing all zeros onto the critical line. The transition
from partial to full horizontal information remains the unresolved mathematical gap.
