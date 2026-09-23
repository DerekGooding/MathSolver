# LITERATURE_AUDIT.md: Key Literature for the Hamburger-to-RH Boundary

## 1. Hamburger (1921)

**Hamburger, H.** "Uber die Riemannsche Funktionalgleichung der Zeta-Funktion."
Mathematische Zeitschrift 10 (1921), 240-254; 11 (1921), 224-245; 13 (1922), 283-311.

**Exact result:** Any ordinary Dirichlet series satisfying H1-H4 (as documented in
HAMBURGER_SCOPE.md) equals zeta(s). Requires all four hypotheses, not just H3 (functional
equation) alone. Davenport-Heilbronn functions satisfy a functional equation but not H1-H2
(they are linear combinations, not single Dirichlet series with integer denominators and
a single pole). Therefore Hamburger applies strictly only to the class specified.

**Relevance:** Resolves the object-identification question (Boundary A). Does not address RH.

---

## 2. Rodgers-Tao (2020): de Bruijn-Newman Lambda >= 0

**Rodgers, B. and Tao, T.** "The de Bruijn-Newman constant is non-negative."
Forum of Mathematics, Pi 8 (2020), e6. arXiv:1801.05914.

**Exact result:** Lambda >= 0 unconditionally. Combined with numerical computations showing
Lambda > -1.15 * 10^{-11} (Platt-Trudgian 2021) and the upper bound Lambda <= 0.2 (various,
conditional), the best known bound is Lambda in [0, 0.2] approximately (with the upper bound
conditional on RH failing if Lambda < 0).

Actually: Lambda >= 0 is the only unconditional fact. Lambda <= 1/2 is also known
unconditionally (de Bruijn 1950). So the unconditional interval is Lambda in [0, 1/2].
RH says Lambda = 0.

**Relevance:** The strongest recent unconditional result with genuine Type H character.
Does not imply RH. Cited correctly.

---

## 3. Griffiths-Ono-Rolen-Zagier (2019): Jensen Polynomials

**Griffiths, M., Ono, K., Rolen, L., Zagier, D.** "Jensen polynomials for the Riemann
zeta function and other sequences." Proceedings of the National Academy of Sciences USA
116 (2019), 11103-11110.

**Exact result:** For each fixed degree d >= 1, the d-th degree Jensen polynomial of the
Riemann xi function, J^{d,n}_xi, is hyperbolic for all sufficiently large n.

**What this means:** The Taylor coefficients of xi (centered at 1/2) satisfy an asymptotic
form of the Laguerre-Polya inequalities. As n -> infinity for fixed d, the d-th order
truncations of xi become real-rooted.

**What this does NOT prove:** Full Laguerre-Polya class membership (which would imply RH).
The "sufficiently large n" is ineffective (the threshold N(d) is not explicitly computed
in the paper) and depends on d.

**Relevance:** Provides genuine partial horizontal information. Does not imply RH.

---

## 4. Hardy (1914): Infinitely Many Zeros on Re(s) = 1/2

**Hardy, G.H.** "Sur les zeros de la fonction zeta(s) de Riemann."
Comptes Rendus 158 (1914), 1012-1014.

**Exact result:** Unconditional proof that infinitely many nontrivial zeros of zeta satisfy
Re(rho) = 1/2.

**Relevance:** First unconditional Type H result. Foundational.

---

## 5. Selberg (1942): Positive Proportion on Re(s) = 1/2

**Selberg, A.** "On the zeros of Riemann's zeta-function."
Skrifter Norske Vid.-Akad. Oslo I (1942), no. 10.

**Exact result:** A positive proportion of zeros (in the density sense) lie on Re(s) = 1/2.

---

## 6. Levinson (1974): > 1/3 on Critical Line

**Levinson, N.** "More than one third of zeros of Riemann's zeta-function are on sigma = 1/2."
Advances in Mathematics 13 (1974), 383-436.

**Exact result:** N_on(T) / N(T) > 1/3 + delta for some explicit delta > 0.

---

## 7. Conrey (1989): > 2/5 on Critical Line

**Conrey, J.B.** "More than two fifths of the zeros of the Riemann zeta function are on
the critical line." Journal fur die Reine und Angewandte Mathematik 399 (1989), 1-26.

**Exact result:** N_on(T) / N(T) > 2/5 + delta. Current record is approximately 0.41.

---

## 8. de Bruijn (1950): Lambda <= 1/2 and Original Lambda Definition

**de Bruijn, N.G.** "The roots of trigonometric integrals."
Duke Mathematical Journal 17 (1950), 197-226.

**Exact result:** Lambda in (-infinity, 1/2]. If RH is true, Lambda = 0.

---

## 9. Li (1997): Li Criterion

**Li, X.-J.** "The positivity of a sequence of numbers and the Riemann hypothesis."
Journal of Number Theory 65 (1997), 325-333.

**Exact result:** All lambda_n >= 0 iff RH. See RH_CRITERIA_MATRIX.md for details.

---

## 10. Weil (1952): Explicit Formula and Positivity

**Weil, A.** "Sur les 'formules explicites' de la theorie des nombres premiers."
Comm. Sem. Math. Univ. Lund (1952), 252-265.

**Exact result:** The generalized explicit formula, and the RH-equivalent positivity
criterion W(f,f) >= 0.

---

## 11. Connes (1999): Spectral Realization

**Connes, A.** "Trace formula in noncommutative geometry and the zeros of the Riemann
zeta function." Selecta Mathematica 5 (1999), 29-106.

**Exact result:** The zeros of zeta appear as "missing spectrum" of a natural operator on the
adele class space. This is a spectral realization, not a proof of RH. Self-adjointness is
not independently established.

---

## 12. Berry-Keating (1999): xp Hamiltonian

**Berry, M.V. and Keating, J.P.** "The Riemann zeros and eigenvalue asymptotics."
SIAM Review 41 (1999), 236-266.

**Exact result:** Heuristic connection between the xp Hamiltonian and the Riemann zeros.
No rigorous spectral correspondence.

---

## Key Observation from Literature

The most recent major unconditional advances (Rodgers-Tao 2020, GORZ 2019) both provide
partial horizontal information but fall short of RH. The gap between these results and a
full proof of RH has not been reduced to a "finite distance" -- there is no known sequence
of steps that, if completed, would yield RH from these partial results.
