# RH_CRITERIA_MATRIX.md: Classification of Known RH Criteria

## Legend

- EQUIV: Mathematically equivalent to RH (known both directions).
- IMPLIES: Known to imply RH; converse unknown or false.
- PARTIAL: Gives partial horizontal information but insufficient for full RH.
- INDEP: Property is known unconditionally and independently of RH.
- OPEN: Logical relationship with RH is open.
- STRONGER: Implies RH and known/expected to be strictly stronger than RH.

---

## 1. Weil Positivity Criterion

**Statement:** W(f, f) := sum_rho f_hat(rho) + f_hat(1-rho) - f_hat(0) - f_hat(1) >= 0
for all admissible test functions f, where the sum is over nontrivial zeros.

**Status: EQUIV.** Weil (1952). RH <=> W(f,f) >= 0 for all admissible f.

**Independent?** No. Establishing W(f,f) >= 0 for all f requires knowing Re(rho) = 1/2.

**New structure introduced?** No. This is the explicit formula organized as a positivity
condition. It is the most important known criterion.

---

## 2. Li Criterion

**Statement:** lambda_n := sum_rho [1 - (1 - 1/rho)^n] >= 0 for all n >= 1.

**Status: EQUIV.** Li (1997). lambda_n >= 0 for all n iff RH.

**Independent?** No. The lambda_n are defined via the zeros; their positivity encodes Re(rho) = 1/2.

**New structure introduced?** Minimal. The Li coefficients are a Taylor-series encoding of the
Weil criterion. Their positivity is equivalent to the logarithmic derivative of xi being
positive at s = 1.

---

## 3. Nyman-Beurling Criterion

**Statement:** RH iff the span of {rho_r(x) = {r/x} - r*{1/x} : r in Q, 0 < r < 1}
is dense in L^2(0, 1), where {t} denotes the fractional part.

**Status: EQUIV.** Nyman (1950), Beurling (1955), Balazard-Saias (2000).

**Independent?** No. Density of the function system is equivalent to Re(rho) = 1/2.

**New structure introduced?** Yes -- reformulates RH as a functional analysis completeness
problem. But proving completeness is equivalent to proving RH.

---

## 4. Báez-Duarte Formulation

**Statement:** Closely related to Nyman-Beurling, expressed as a best-approximation problem
for the constant function 1 in L^2(0, 1).

**Status: EQUIV.** Báez-Duarte (2003).

**New structure:** Functional analysis, but equivalent to RH.

---

## 5. de Bruijn-Newman Constant

**Statement:** Define Lambda (de Bruijn-Newman constant) as the infimum over t such that
the heat-evolved xi function H_t(x) = integral e^{tu^2} xi(1/2+iu) e^{ixu} du has only
real zeros.

**Known unconditionally (Rodgers-Tao, 2020):** Lambda >= 0.

**RH is equivalent to:** Lambda <= 0, i.e., Lambda = 0.

**Status:** Lambda >= 0 is INDEP (Rodgers-Tao). Lambda <= 0 is EQUIV to RH.

**Critical observation:** This is the only major RH criterion where a genuinely nontrivial
UNCONDITIONAL result has been proved in recent years. Rodgers-Tao (2020) proved Lambda >= 0
unconditionally, pinning Lambda to exactly {0} if RH is true.

**Is Lambda >= 0 useful toward RH?** The bound Lambda >= 0 says: the "forward heat flow"
does not make the zeros MORE real-rooted. RH says Lambda = 0 exactly -- no deformation
is needed. The bound Lambda >= 0 is necessary for Lambda = 0 but does not alone imply it.

**Type of information:** This is PARTIAL horizontal information. Lambda >= 0 says the zeros
are "not too far from the critical line on the imaginary side of the heat flow." It does not
force Re(rho) = 1/2.

---

## 6. Jensen Polynomial Hyperbolicity (GORZ 2019)

**Statement:** Define Jensen polynomials J^{d,n}_xi(x) from Taylor coefficients of xi.
"Hyperbolic" means all real zeros.

**Theorem (Griffiths-Ono-Rolen-Zagier, 2019, Annals of Mathematics):** For each fixed
degree d >= 1, J^{d,n}_xi(x) is hyperbolic for all sufficiently large n (i.e., for all
n >= N(d)).

**Critical caveat:** "All sufficiently large n" for each FIXED d is NOT the same as
"all d and all n simultaneously." Full hyperbolicity for all d and all n would be equivalent
to RH (since the Jensen polynomials approximate the Laguerre-Polya class, which characterizes
real-rooted entire functions). The GORZ result is strictly weaker.

**Status:** INDEP (proved unconditionally) + PARTIAL (does not imply RH).

**What it gives:** For each fixed polynomial degree d, the Taylor coefficients of xi
eventually satisfy the hyperbolicity conditions. This is quantitative information about
the coefficient structure of xi but does not force all zeros to be real.

**Key question:** Does the GORZ result provide genuine horizontal information? Partially --
it shows that the "local polynomial approximations" to xi become real-rooted at large shifts,
consistent with RH but insufficient to prove it.

---

## 7. Hilbert-Polya Conjecture

**Statement:** There exists a self-adjoint operator H on a Hilbert space such that
Spec(H) = {Im(rho) : zeta(rho) = 0, Re(rho) = 1/2}.

**Status: OPEN.** No rigorous construction of such an operator has been achieved.

**Independence:** If such an operator were constructed WITHOUT encoding RH in its definition,
its self-adjointness would force eigenvalues to be real, hence Im(rho) real and Re(rho) = 1/2.
This would prove RH.

**Current state:** Various candidates (Connes arithmetic site, Berry-Keating, etc.) are
proposed but none achieves rigorous self-adjointness without circular assumptions.

---

## 8. Berry-Keating / GUE

**Statement:** The spacing statistics of nontrivial zeros of zeta match those of eigenvalues
of random Hermitian matrices (Gaussian Unitary Ensemble).

**Status:** Numerically overwhelming evidence; not proved. CONJECTURE.

**Implication for RH:** GUE statistics are consistent with RH but do not imply it. This is
Type V (vertical spacing) information, not Type H (horizontal location) information.

---

## 9. Zero-Free Region (Vinogradov-Korobov)

**Statement:** zeta(s) != 0 for Re(s) > 1 - c / (log|t|)^{2/3} (log log|t|)^{1/3}.

**Status: INDEP** (unconditional theorem). PARTIAL.

**Implication for RH:** None directly. This is Type B information (boundary near Re(s) = 1).

---

## 10. Conrey (1989): > 2/5 of Zeros on Critical Line

**Statement:** At least 2/5 of nontrivial zeros of zeta (counted with multiplicity) satisfy
Re(rho) = 1/2.

**Status: INDEP** (unconditional). PARTIAL.

**Type:** PARTIAL horizontal information. "Most" zeros are on the line, but "all" remains open.

---

## 11. Mertens/Mobius Formulation

**Statement:** M(x) = sum_{n<=x} mu(n) = O(x^{1/2 + eps}) for all eps > 0 iff RH.

**Status: EQUIV.** Classic equivalence.

---

## 12. Prime-Counting Error Term

**Statement:** psi(x) = x + O(x^{1/2+eps}) for all eps > 0 iff RH (one direction).
More precisely: RH => psi(x) = x + O(sqrt(x) log^2 x). And: the bound psi(x) - x = O(x^{1/2+eps})
implies Re(rho) <= 1/2 + eps for all zeros, so "O(x^{1/2})" would imply Re(rho) <= 1/2 = RH.

**Status: EQUIV** (in the sharp form). Known.

---

## 13. Density Hypothesis

**Statement:** N(sigma, T) << T^{2(1-sigma)+eps} for all sigma > 1/2.

**Status: OPEN** (stronger than known unconditional bounds but weaker than RH).

**Implication for RH:** Density hypothesis does not imply RH -- it allows zero density
approaching zero as sigma -> 1, but does not force it to be identically zero.

---

## 14. de Branges Positivity

**Statement:** L. de Branges proposed an approach using Hilbert spaces of entire functions
(de Branges spaces) where positivity of a functional would force RH.

**Status:** De Branges' claims of a proof have not been accepted by the mathematical community.
The framework is interesting but the purported proof contains gaps.

**Classification:** PROPOSED (not verified). Circularity suspected in key step.

---

## Synthesis: What the Matrix Shows

**Genuinely unconditional results with partial horizontal information:**
- de Bruijn-Newman Lambda >= 0 (Rodgers-Tao 2020)
- GORZ Jensen polynomial hyperbolicity for fixed degree d (2019)
- Conrey's > 2/5 of zeros on the line (1989)
- Classical zero-free regions

**Equivalent to RH (not independent proofs):**
- Weil, Li, Nyman-Beurling, Báez-Duarte, Mertens formulation, error-term equivalences

**Open (not known to imply or be implied by RH):**
- Density Hypothesis, Hilbert-Polya, full GUE statistics

**Critical finding:** The Rodgers-Tao result (Lambda >= 0) and the GORZ result are the
strongest recent unconditional advances. Neither implies RH. The gap between these results
and a proof of RH has not been closed. They represent Type B and partial Type H information,
not full Type H.
