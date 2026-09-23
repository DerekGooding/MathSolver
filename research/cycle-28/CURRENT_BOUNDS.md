# CURRENT_BOUNDS.md: Rigorous Survey of Established Bounds on Lambda

## Unconditional Lower Bounds

### Bound L1: Lambda >= 0 (Rodgers-Tao 2020)

**Authors:** Brad Rodgers and Terence Tao.
**Year:** 2020 (published in Forum of Mathematics, Pi).
**Exact bound:** Lambda >= 0.
**Assumptions:** None. Unconditional.
**Computational component:** None required for the proof.
**Status: PROVEN UNCONDITIONAL THEOREM.**

This is the sharpest known unconditional lower bound. It confirmed Newman's 1976 conjecture.

### Prior Numerical Lower Bounds (Historical, Superseded)

The following lower bounds relied on computational verification of RH up to specified heights,
combined with a quantitative relationship between near-colliding zeros (Lehmer pairs) and Lambda.

- Csordas-Norfolk-Varga (1988): Lambda > -5.895 * 10^{-9}.
  Source: "The Turan inequalities and the zeros of the Riemann zeta function."
  Used specific Lehmer pairs from the zero database.

- te Riele (1991): Lambda > -5.056 * 10^{-9}.

- Norfolk-Ruttan-Varga (1992): Lambda > -3.779 * 10^{-8}.

- Odlyzko (2000, unpublished): Lambda > -2.7 * 10^{-9} (using later zero data).

- Ki-Kim-Lee (2009): Lambda > -1.1 * 10^{-11}.

These numerical lower bounds are now superseded by the Rodgers-Tao result Lambda >= 0.

**Classification:** HISTORICAL / SUPERSEDED. All of these are weaker than Lambda >= 0.

---

## Unconditional Upper Bounds

### Bound U1: Lambda <= 1/2 (de Bruijn 1950)

**Author:** N.G. de Bruijn.
**Year:** 1950.
**Exact bound:** Lambda <= 1/2.
**Assumptions:** None. Unconditional.
**Computational component:** None.
**Proof mechanism:** For t >= 1/2, the product e^{t u^2} Phi(u) is in L^2 and satisfies the
conditions for the Laguerre-Polya class, ensuring H_t has only real zeros.
**Status: PROVEN UNCONDITIONAL THEOREM.**

This is the **SHARPEST KNOWN PURELY ANALYTIC UNCONDITIONAL UPPER BOUND.**

No unconditional purely analytic theorem is currently known that improves this to Lambda < 1/2.

### Conditional or Computationally-Assisted Upper Bounds

Upper bounds better than 1/2 require numerical verification of real-rootedness of H_t for
specific t < 1/2. This is difficult computationally because H_t has infinitely many zeros.

**Critical distinction:** Unlike numerical verification of RH (which checks finitely many
zeros up to height T), bounding Lambda < 1/2 would require verifying that H_t is real-rooted,
which in principle involves checking all of its infinitely many zeros.

In practice, bounds on Lambda from above come from:
(a) Computing H_t for specific t values and verifying no complex zeros appear in a truncated
    range, then using theoretical decay bounds to handle the tail.
(b) These bounds are therefore CONDITIONAL on both the computation and on the validity of
    the theoretical estimates for the uncomputed portion.

Specific computationally-assisted bounds from the literature:
- Csordas-Smith-Varga (1994): Studies of H_t for specific t values.
- Various authors: No published theorem establishes Lambda < 1/2 purely analytically.

**Classification:** No unconditional improvement on Lambda <= 1/2 is currently known from
purely analytic methods.

---

## Summary Table

| Bound | Type | Value | Authors | Year | Unconditional? |
|-------|------|-------|---------|------|----------------|
| Lower | Unconditional | Lambda >= 0 | Rodgers-Tao | 2020 | YES |
| Upper | Unconditional | Lambda <= 1/2 | de Bruijn | 1950 | YES |
| Lower | Numerical (superseded) | Lambda > -10^{-11} | Ki-Kim-Lee | 2009 | Computationally assisted |

**The unconditional interval is Lambda in [0, 1/2].**

RH is equivalent to Lambda = 0.

---

## A Critical Observation

The gap between the lower bound (Lambda >= 0, proved analytically) and the upper bound
(Lambda <= 1/2, proved analytically) has NOT been closed by any purely analytic theorem.
Numerical computations narrow the interval only within the constraints of their computational
range and are not unconditional in the strict sense.

**This is the central quantitative obstruction investigated in Cycle 28.**
