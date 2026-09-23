# LITERATURE_AUDIT.md: Key Literature for Lambda Upper Bounds

## Primary Sources on the de Bruijn-Newman Constant

### de Bruijn (1950): Original definition and Lambda <= 1/2.
Established the framework. Proved H_t is in the LP class for t >= 1/2. No subsequent purely
analytic theorem has improved this upper bound.

### Newman (1976): Conjecture Lambda >= 0.
Conjectured based on the heuristic that "the Riemann hypothesis, if true, is barely true."
Also established a symmetry property of the zero dynamics. Published as:
"Fourier transforms with only real zeros," Proceedings of the AMS 61 (1976), 245-251.

### Csordas-Norfolk-Varga (1988): Numerical lower bounds via Lehmer pairs.
"A low bound for the de Bruijn-Newman constant." Numerische Mathematik 52 (1988), 483-497.
Introduced the Lehmer pair technique. Gave Lambda > -5.895 * 10^{-9}.

### Rodgers-Tao (2020): Lambda >= 0 (proof of Newman's conjecture).
Forum of Mathematics, Pi 8 (2020), e6.
The definitive lower bound theorem. Uses pair correlation and zero spacing.

### Ki-Kim-Lee (2009): Lambda > -1.1 * 10^{-11}.
Improved numerical lower bounds (superseded by Rodgers-Tao).

## Related Literature

### Griffiths-Ono-Rolen-Zagier (2019): Jensen polynomial hyperbolicity.
Partial result toward LP class membership. For each fixed d, J^{d,n} hyperbolic for all
sufficiently large n. Does not give Lambda <= C for C < 1/2.

### Platt-Trudgian (2021): Numerical verification of RH.
RH verified for all zeros with |Im(rho)| <= 3 * 10^{12}. This is consistent with Lambda = 0
but does not unconditionally bound Lambda from above.

### Sarnak-Zaharescu (2002): Notes on the distribution of zeros and the Newman conjecture.
Studied connections between Montgomery pair correlation and Lambda >= 0. Partially preceded Rodgers-Tao.

---

## Critical Assessment

**The strongest unconditional upper bound on Lambda remains Lambda <= 1/2 (de Bruijn 1950).**

Despite 70 years of subsequent work, no purely analytic theorem has improved this bound.

The reason: improving Lambda <= 1/2 to Lambda <= C for C < 1/2 requires either:
(a) showing H_C is real-rooted for some specific C < 1/2 (which is equivalent to Lambda <= C),
(b) or a new structural theorem about Phi that provides sharper LP class membership.

The de Bruijn threshold 1/2 is not arbitrary -- it is the exact threshold at which the
Polya-frequency-class argument works for e^{t u^2} Phi(u). Below this threshold, the product
is NOT in the PF class, and a new analytic argument would be required.

**The gap between Lambda >= 0 (Rodgers-Tao) and Lambda <= 1/2 (de Bruijn) has not been
narrowed by any unconditional purely analytic result in 70 years.**

This is one of the most striking gaps between lower and upper bounds in analytic number theory.

---

## Search for Post-2020 Results

Based on available knowledge through 2025:
- No unconditional upper bound better than Lambda <= 1/2 has been published.
- The Rodgers-Tao result (Lambda >= 0) is the most recent major breakthrough.
- The GORZ (2019) Jensen polynomial result is the closest to relevant but does not
  directly improve the Lambda upper bound.

**If any result has been published between 2020 and 2026 that improves Lambda <= 1/2
unconditionally, it would represent a major breakthrough and should supersede this audit.**

This is flagged for verification.
