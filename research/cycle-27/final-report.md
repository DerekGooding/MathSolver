# Final Report: Research Cycle 27

## Classification: OBSTRUCTION SHARPENED AGAIN (Outcome E + Correction H)

### Outcome E: Boundary Remains Unresolved
No independently provable intermediate property was found that bridges Hamburger uniqueness
to RH without being a known RH-equivalent reformulation.

### Outcome H: Literature Correction
Cycle 26's shorthand "exact functional equation implies F = zeta" is materially incorrect.
Corrected: the FULL HAMBURGER PACKAGE (H1-H4, all four conditions) implies F = zeta.
The functional equation H3 alone is far from sufficient.

---

## Answers to Mandatory Final Questions

**1. What does Hamburger actually prove?**

Hamburger (1921) proves: IF F(s) is an ordinary Dirichlet series (sum a_n/n^s converging in
some half-plane), analytic on C with exactly one simple pole at s=1 with residue 1, satisfying
the functional equation xi_F(s) = xi_F(1-s) with the exact zeta gamma factor, and of finite
order in every vertical strip, THEN F(s) = zeta(s).

All four conditions are essential. Weakening any one of them allows additional solutions.

**2. What mathematical information remains after zeta has been uniquely identified?**

After establishing F = zeta, all that is available is the full analytic and arithmetic
information about zeta(s) itself. This includes:
- The Euler product and its consequences (Lambda(n) >= 0, PNT, zero-free regions).
- The explicit formula (relating primes to zeros, but not determining zero locations).
- Partial Type H information: Hardy's theorem, Selberg's theorem, Conrey's proportion,
  Rodgers-Tao (Lambda >= 0), GORZ Jensen hyperbolicity.

What remains NOT available: any independent theorem forcing ALL zeros to satisfy Re(rho) = 1/2.

**3. Which known unconditional theorems contain genuine horizontal zero information?**

In order of strength:
1. Hardy (1914): infinitely many zeros on Re(s) = 1/2. UNCONDITIONAL.
2. Selberg (1942): positive proportion. UNCONDITIONAL.
3. Conrey (1989): > 40%. UNCONDITIONAL.
4. Rodgers-Tao (2020): Lambda >= 0. UNCONDITIONAL. Strongest partial Type H result.
5. GORZ (2019): Jensen hyperbolicity for fixed d, large n. UNCONDITIONAL. Partial.

All are partial. None implies RH.

**4. Does any independently provable property currently imply RH without being merely an RH-equivalent criterion?**

NO. The three strongest unconditional independent results (Lambda >= 0, GORZ, Conrey > 40%)
all pass the circularity audit but fall short of implying RH. All criteria equivalent to RH
are circular as independent proof routes.

**5. What is the strongest candidate mechanism?**

The de Bruijn-Newman constant route. Lambda is pinned to [0, 1/2] unconditionally, and RH
is equivalent to Lambda = 0. Proving Lambda <= 0 (from the upper bound side) would complete
RH. The Rodgers-Tao theorem provides a matching lower bound. The gap is Lambda = 0 exactly.

**6. Exactly where does that mechanism currently fail?**

Lambda <= 0 is equivalent to RH. No independent theorem establishes it. The proof of Lambda >= 0
(Rodgers-Tao) uses a monotonicity argument for the heat flow that does not reverse direction.
The reverse direction requires showing the heat flow cannot reduce the imaginary parts of zeros
below zero -- but this is precisely the content of RH.

**7. Did this cycle discover a new theorem, a known theorem, a circular reformulation, or a sharper obstruction?**

A sharper obstruction (plus a material correction):
- CORRECTION: Cycle 26's shorthand for Hamburger was materially incomplete. The full four-
  condition package is required, not the functional equation alone.
- SHARPENED OBSTRUCTION: The two boundaries (object identification and zero localization)
  are now precisely separated. The Hamburger boundary has been crossed; the RH boundary has not.
- The Rodgers-Tao and GORZ results are identified as the strongest recent unconditional
  partial-Type-H results, and their limitations are precisely characterized.

**8. What single mathematical question should Cycle 28 attack?**

The de Bruijn-Newman constant Lambda is unconditionally in [0, 1/2]. RH is equivalent to
Lambda = 0.

The Rodgers-Tao lower bound (Lambda >= 0) was proved by showing the heat flow is monotone
in a specific sense. The upper bound (Lambda <= 0) requires the REVERSE monotonicity direction.

**Cycle 28 should investigate:**

> Is there an unconditional mathematical argument -- not equivalent to RH -- that constrains
> Lambda from above? Specifically, can any known arithmetic information about zeta force
> Lambda <= C for some C < 1/2, where C is obtained unconditionally rather than numerically?

If Lambda can be unconditionally bounded above by C < 1/2, the interval [0, C] narrows.
If this narrowing process can continue, the question of whether it can reach C = 0
(i.e., RH) becomes the central question.

This is the most precisely-defined open mathematical question arising from the 27-cycle
research program.
