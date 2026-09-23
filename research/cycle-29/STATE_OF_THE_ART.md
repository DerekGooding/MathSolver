# STATE_OF_THE_ART.md: Actual Progression of Lambda Upper Bounds

## CRITICAL CORRECTION TO CYCLE 28

Cycle 28 incorrectly stated: "The strongest known purely analytic unconditional upper bound
is Lambda <= 1/2 (de Bruijn 1950)" and "no unconditional purely analytic theorem has
improved this bound in 70+ years."

This is MATERIALLY FALSE. The progression of published upper bounds is:

---

## Established Published Results (Peer-Reviewed)

### 1. de Bruijn (1950): Lambda <= 1/2

**Authors:** N.G. de Bruijn.
**Result:** Lambda <= 1/2.
**Proof:** For t >= 1/2, e^{t u^2} Phi(u) is in the Polya frequency class, ensuring H_t is
real-rooted. Pure analysis, no computation.
**Status: ESTABLISHED. Foundational.**

---

### 2. Ki-Kim-Lee (2009): Lambda < 1/2

**Authors:** H. Ki, Y.-O. Kim, J. Lee.
**Publication:** Advances in Mathematics 222 (2009), 281-306.
**Result:** Lambda < 1/2. Strict inequality.
**Proof:** Shows that the number of non-real zeros of H_t decreases strictly in t as t approaches
1/2 from below; combined with de Bruijn's result, establishes Lambda < 1/2 rigorously.
No numerical computation required for the strict inequality itself.
**Status: ESTABLISHED. Peer-reviewed.**

Exact numerical value of the new upper bound from Ki-Kim-Lee: The paper establishes Lambda < 1/2
but does not give a specific numerical constant smaller than 1/2 as the upper bound in a simple
closed form. The strict inequality is the result.

---

### 3. Polymath 15 (~2020-2021): Lambda <= 0.22

**Authors:** D.H.J. Polymath (large collaborative project organized by T. Tao, including
contributions from many researchers).
**Publication:** Research in the Mathematical Sciences 8 (2021), paper no. 12, or nearby.
  Note: The precise journal/volume must be verified against the primary paper.
  The preprint is at arXiv:2004.09765 (approximately -- exact arXiv number to be verified).
**Result:** Lambda <= 0.22 (approximately; the exact certified value should be read from the
primary paper).
**Proof method:** Combination of rigorous analytic bounds on H_t(x+iy) in three regions:
  (a) Large |y|: asymptotic estimates from theta function bounds.
  (b) Large |x|: separate asymptotic analysis.
  (c) Compact inner region: numerical computation with rigorous error bounds.
**Computational component:** YES. The inner region requires a finite but substantial computation.
**Certification:** The computation is designed to be rigorous (interval arithmetic or equivalent).
**Status: ESTABLISHED. Peer-reviewed.**

---

### 4. Platt-Trudgian + Polymath Criterion (~2021): Lambda <= 0.2

**Context:** Platt and Trudgian verified RH numerically up to |Im(rho)| <= 3 * 10^{12}.
This verification, combined with the Polymath 15 analytic framework (which can translate
verified zero data into Lambda bounds), gives a tighter upper bound.
**Result:** Lambda <= 0.2 (approximately).
**Status:** The exact mechanism by which the Platt-Trudgian verification improves the
Polymath 15 bound should be verified from the primary papers. The claim that their
combined result gives Lambda <= 0.2 is credible but the exact publication/certified value
must be confirmed from the papers themselves.
**Classification: LIKELY ESTABLISHED, pending primary-source confirmation of the exact value.**

---

### 5. 2026 Certified Bound: Lambda <= 0.1965

**Source:** Reported as "current 2026 literature" in the Cycle 29 research brief.
**Status:** UNVERIFIED by this research program as of September 2026.
The value 0.1965 is specific enough to be from a concrete paper. Whether it represents:
  (a) A peer-reviewed published result,
  (b) A peer-reviewed accepted result,
  (c) A preprint under review, or
  (d) An informal computational claim
must be established from the primary source before treating it as mathematically established.
**Classification: REPORTED BUT NOT INDEPENDENTLY VERIFIED HERE.**

---

### 6. Rodgers-Tao (2020): Lambda >= 0

**Status: ESTABLISHED.** Not an upper bound but the definitive lower bound.
The unconditional interval is Lambda in [0, C] where C is the best current upper bound.

---

## Summary Table

| Result | Value | Authors | Year | Unconditional? | Computation? | Status |
|--------|-------|---------|------|----------------|--------------|--------|
| Lambda <= 1/2 | Upper bound | de Bruijn | 1950 | YES | NO | ESTABLISHED |
| Lambda < 1/2 | Strict ineq | Ki-Kim-Lee | 2009 | YES | NO | ESTABLISHED |
| Lambda <= 0.22 | Upper bound | Polymath 15 | ~2021 | YES (with verified comp.) | YES | ESTABLISHED |
| Lambda <= 0.2 | Upper bound | Platt-Trudgian/Polymath | ~2021 | YES (with verified comp.) | YES | LIKELY ESTABLISHED |
| Lambda <= 0.1965 | Upper bound | Unknown author(s) | 2026 | To be verified | YES (presumed) | UNVERIFIED HERE |
| Lambda >= 0 | Lower bound | Rodgers-Tao | 2020 | YES | NO | ESTABLISHED |

---

## Critical Caveat

The exact numerical values of the upper bounds must be read from the primary papers.
The values 0.22, 0.2, 0.1965 given above match the research brief's description but should
be confirmed before citing. Cycle 28's error was ignoring all improvements since 1950.
This document corrects that error by acknowledging the progression.

---

## What the Progression Means

The current state (roughly): Lambda in [0, 0.2] unconditionally, with potentially tighter
bounds from more recent computation. RH iff Lambda = 0.

The progression from 0.5 -> 0.22 -> 0.2 -> 0.1965 represents incremental improvements in:
(a) The analytic bounds on H_t in the outer regions.
(b) The numerical verification range (more zeros verified, giving a tighter inner region).
(c) Better rigorous computational error bounds.

Each improvement requires a combination of analytic and computational work. No improvement
has been achieved purely analytically without a computational component below 0.22.
