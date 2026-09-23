# Research Cycle 27: The Hamburger-to-RH Boundary

## Overview

Cycle 27 investigates the second mathematical boundary: given that zeta(s) has been uniquely
identified (by the Hamburger package), what additional mathematical mechanism forces its
nontrivial zeros to satisfy Re(rho) = 1/2?

## Key Correction to Cycle 26

Cycle 26 overstated: "The exact functional equation forces F = zeta."
Cycle 27 corrects: The full Hamburger package (H1-H4) is required. The functional equation
H3 alone is insufficient. Davenport-Heilbronn functions satisfy a functional equation but NOT
Hamburger's full package, because they are linear combinations, not single ordinary Dirichlet
series. The correct statement is:

  "Ordinary Dirichlet series + functional equation + single pole + finite order => F = zeta."

## The Two Boundaries Separated

Boundary A (object identification): Resolved by the Hamburger package.
Boundary B (zero localization = RH): Unresolved. This is the Riemann Hypothesis.

These are fundamentally different mathematical problems requiring different machinery.

## The Three Information Types

- Type V (vertical): Zero spacing, GUE statistics. Unconditional results exist. Do not imply RH.
- Type B (boundary): PNT, zero-free regions, density estimates. Unconditional. Do not imply RH.
- Type H (horizontal): Direct constraints on Re(rho). Three major unconditional partial results:
  (1) Hardy 1914: infinitely many zeros on Re(s) = 1/2.
  (2) Conrey 1989: > 40% of zeros on Re(s) = 1/2.
  (3) Rodgers-Tao 2020: de Bruijn-Newman Lambda >= 0.

The strongest recent unconditional Type H advance is Rodgers-Tao (Lambda >= 0), which pins
Lambda to exactly [0, 1/2] unconditionally, with RH equivalent to Lambda = 0.

## The Core Gap

Between "40% of zeros on the line" (Conrey) and "all zeros on the line" (RH), there is a
qualitative mathematical barrier. The methods for proving "positive proportion" use lower bounds
on on-line zero counts. The methods needed for "all zeros" require upper bounds on off-line
zero counts. These are fundamentally different arguments.

No currently known independent mathematical property implies the transition from partial to full
horizontal localization.

## Summary of Cycle 27 Findings

- No new bridge from Hamburger uniqueness to RH was discovered.
- The three strongest unconditional independent results (Lambda >= 0, GORZ Jensen hyperbolicity,
  Conrey proportion) all pass the circularity audit but provide only partial Type H information.
- All RH-equivalent criteria are circular as independent proof routes.
- The Hilbert-Polya spectral construction remains the most promising framework conceptually,
  but rigorous self-adjointness has not been established.
- The de Bruijn-Newman constant Lambda is pinned to [0, 1/2] unconditionally; proving Lambda = 0
  is equivalent to RH and remains open.
