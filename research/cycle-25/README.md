# Research Cycle 25: The Von Mangoldt Positivity Rigidity Test

## Overview

Cycle 24 identified von Mangoldt positivity (Lambda(n) >= 0) as the most promising candidate arithmetic property distinguishing zeta(s) from synthetic off-line-zero L-functions. Cycle 25 tests whether this property actually provides horizontal zero rigidity.

## The Mathematical Setup

For Re(s) > 1:

    -zeta'(s)/zeta(s) = sum_{n=1}^{inf} Lambda(n) / n^s

where Lambda(n) = log p if n = p^k, and 0 otherwise. Therefore Lambda(n) >= 0.

The meromorphic continuation has poles at:
- s = 1 (simple, residue -1)
- s = rho for each nontrivial zero rho of zeta (simple, residue +1)
- s = -2, -4, -6, ... (trivial zeros, residue +1)

## The Critical Domain Problem

Coefficient positivity is visible only in Re(s) > 1. The nontrivial zeros lie in 0 < Re(s) < 1.

**Analytic continuation does not preserve positivity** in a manner that directly constrains zero locations. This is the fundamental obstacle.

## Three Positivities That Must Not Be Confused

1. **Arithmetic coefficient positivity:** Lambda(n) >= 0. A purely multiplicative number-theoretic fact.

2. **Prime-kernel positivity:** A positivity property of some kernel constructed from Lambda, e.g., sum Lambda(n) f(n) >= 0 for certain f. A functional-analytic statement.

3. **Weil positivity:** W(f, f) >= 0 for all admissible test functions f. Equivalent to RH.

The cycle investigates whether Arrow 1 => Arrow 2 => Arrow 3 can be established, and finds that currently **none of these implications is known**.

## Research Strategy

- VON_MANGOLDT_AUDIT.md: What does Lambda >= 0 mathematically imply about zeros?
- PRIME_STRUCTURE.md: Does exact prime-power support add rigidity at each level?
- COUNTERMODEL_TEST.md: Construct synthetic systems with Lambda >= 0 and off-line zeros.
- RIGIDITY_CANDIDATES.md: Search for intermediate properties.
- LOGICAL_STATUS.md: Classify all proposed implications precisely.
- LITERATURE_AUDIT.md: Verify against existing results.

## Possible Outcomes

- **A:** Lambda >= 0 is a new rigidity mechanism implying RH.
- **B:** Lambda >= 0 is insufficient; Beurling countermodels exist.
- **C:** A stronger arithmetic property (beyond Lambda >= 0) is identified.
- **D:** Lambda >= 0 reduces to a known RH-equivalent criterion.
- **E:** The boundary remains open and is exactly the RH question.
- **F:** Cycle 24 boundary is falsified by a different mechanism.

## Conclusion Preview

The cycle finds **Outcome B confirmed + Outcome E for ordinary primes**: Beurling prime systems provide explicit countermodels demonstrating that Lambda >= 0 plus generalized Euler products does NOT force RH. For ordinary primes, the question is exactly RH and no independent mechanism is found.
