# Rigidity Candidates Beyond Von Mangoldt Positivity

## Preamble

Von Mangoldt positivity (Lambda(n) >= 0) has been shown to be insufficient: Beurling prime systems provide countermodels at this axiom level. We now search for stronger arithmetic properties that might independently cross the rigidity boundary.

For each candidate R, we determine:
- Is R known for zeta(s)?
- Is R known to imply RH?
- Is R known to be RH-equivalent?
- Circularity audit.

## Candidate R1: Autocorrelation Positivity

**Statement:** For all h >= 0, sum_{n <= X} Lambda(n) Lambda(n+h) >= 0.

**Known for zeta?** The Hardy-Littlewood prime k-tuples conjecture (unproved) predicts the leading order of these sums. Unconditionally, these sums are controlled by Goldston-Pintz-Yildirim (GPY) and subsequent results, but the exact positivity for all h and X is not established unconditionally.

**Known to imply RH?** No known theorem connects autocorrelation positivity of Lambda to horizontal zero localization.

**Circularity:** The autocorrelation sums are related via the explicit formula to sums over pairs of zeros, but controlling those sums requires information about zero locations -- circular.

**Verdict:** Interesting property, but no known implication toward RH. Insufficient as a rigidity candidate without a new theorem.

## Candidate R2: Selberg Majorant Positivity

**Statement:** For every admissible set of linear forms, the Selberg sieve majorant is non-negative.

**Known for zeta?** Yes -- this is a core result of sieve theory, unconditional.

**Known to imply RH?** No. Selberg sieve bounds are used to control prime distribution but yield results substantially weaker than RH. The fundamental lemma of sieve theory gives error terms far from the sqrt(x) precision required for RH.

**Verdict:** Known independently, but not known to imply RH.

## Candidate R3: Hankel Matrix Positivity of Lambda

**Statement:** For every N, the N x N Hankel matrix H with H_{i,j} = Lambda(i+j) is positive semidefinite.

**Known for zeta?** Unknown. Hankel matrix positivity for Lambda is not an established result.

**Implications:** If true, this would express Lambda as a positive-definite kernel, which connects to moment problems and potential spectral interpretations. However, no theorem connects Hankel positivity of Lambda to zero location.

**Circularity risk:** Hankel positivity of Lambda would encode information about all correlations of Lambda, and via the explicit formula would encode information about the zero distribution. It may be RH-equivalent.

**Verdict:** Speculative and potentially RH-equivalent. Requires investigation.

## Candidate R4: Restricted Weil Positivity

**Statement:** W(f, f) >= 0 for all f in a special restricted class (e.g., compactly supported, or a finite-dimensional subspace).

**Known for zeta?** If RH is true, yes. The full Weil criterion is equivalent to RH. A restricted version might be weaker.

**Known to imply RH?** Depends on how restricted the class is. For a sufficiently rich class, yes. The question is whether a naturally defined smaller class is already sufficient.

**Circularity:** Any class rich enough to imply RH will be equivalent to proving the full Weil criterion in disguise.

**Verdict:** A genuinely weaker class of test functions could be meaningful, but identifying a natural "smaller" class that still suffices is an open problem.

## Candidate R5: Li Coefficient Positivity

**Statement:** The Li coefficients lambda_n = sum_rho [1 - (1 - 1/rho)^n] are all non-negative.

**Known for zeta?** Equivalent to RH (Li's criterion, 1997). All lambda_n >= 0 if and only if RH.

**Circularity:** Directly equivalent to RH. Not an independent criterion.

**Verdict:** RH-EQUIVALENT. Not a new rigidity candidate.

## Candidate R6: Turán Inequalities for Zeta

**Statement:** The function zeta(s) satisfies appropriate Turán-type inequalities in the critical strip.

**Known for zeta?** Turán proved that if sum_{n<=N} n^{-s} != 0 for Re(s) > 1 + delta, and this region is zero-free, it would constrain zeros. These results are conditional.

**Known to imply RH?** No currently known Turán inequality independent of RH is strong enough to force Re(rho) = 1/2.

**Verdict:** Insufficient without additional input.

## Candidate R7: Large Sieve Inequality and Zero Density

**Statement:** The large sieve inequality implies zero-density estimates N(sigma, T) << T^{A(1-sigma)} (sigma-epsilon). For sigma > 1/2, this bounds the number of zeros with large real part.

**Known for zeta?** Yes -- zero density estimates are unconditional.

**Known to imply RH?** No. Current unconditional density estimates allow finitely many (or even many) zeros with Re(rho) > 1/2 + epsilon for any fixed epsilon > 0.

**Verdict:** Provides partial horizontal control but does not cross the rigidity boundary.

## Candidate R8: Goldbach/Prime Correlations Positivity

**Statement:** The binary Goldbach conjecture sum_{n <= x} Lambda(n) Lambda(x-n) > 0 for all x.

**Known for zeta?** Not fully proved (Goldbach remains open, though Vinogradov proved it for odd numbers >= C).

**Known to imply RH?** No. Goldbach is believed to be logically independent of RH in some informal sense.

**Verdict:** Not known for zeta unconditionally, and no implication toward RH.

## Summary

No currently known arithmetic property between "Lambda >= 0" and "Weil positivity W(f,f) >= 0" is known to both:
(a) hold unconditionally for zeta(s), AND
(b) imply RH.

The gap between these two levels remains the exact mathematical unknown identified as the Riemann Rigidity Obstruction.

**The most promising unexplored territory:** Hankel matrix positivity (R3) is speculative but not known to be RH-equivalent, and warrants further investigation. It encodes all correlation structure of Lambda.
