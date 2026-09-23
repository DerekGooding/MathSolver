# Research Cycle 28: Arithmetic Bounds on the de Bruijn-Newman Constant

## Overview

Cycle 28 investigates whether any currently known unconditional arithmetic information about
zeta(s) can improve the upper bound Lambda <= 1/2 (de Bruijn 1950) to Lambda <= C for some
explicit C < 1/2.

## Result

**Classification: QUANTITATIVE BARRIER IDENTIFIED (Outcome E).**

The upper bound Lambda <= 1/2 cannot be improved to Lambda <= C for any C < 1/2 by any of
the following currently known unconditional methods:
- Zero-density estimates N(sigma, T) << T^{A(1-sigma)}.
- Prime correlation inequalities.
- The Weil/Selberg explicit formula.
- The Rodgers-Tao mechanism (reversed).
- Lehmer pair analysis.

## The Exact Quantitative Obstruction

The precise barrier can be stated as follows:

  Lambda <= C requires: all zeros of zeta satisfy Re(rho) <= 1/2 + f(C)
  for some function f (roughly f(C) ~ sqrt(C)).

  Current zero-free regions: Re(rho) < 1 - c/log|t| (far from 1/2 + f(C)).
  Current zero-density: N(sigma, T) << T^{A(1-sigma)} (bounds count, not maximum Re(rho)).

  The gap between the zero-free region (which allows Re(rho) close to 1) and the required
  condition (Re(rho) <= 1/2 + f(C)) cannot be bridged by known arithmetic methods.

## A New Observation: The Phi-Structure Route

The circularity audit identified one NON-CIRCULAR potential route:

  A new analytic theorem about the specific function Phi might show that e^{C u^2} Phi(u)
  is in the LP class for some C < 1/2, improving de Bruijn's threshold.

This route is:
- NOT circular (it does not use RH or Weil positivity).
- UNPROVED (no such theorem currently exists).
- SPECIFIC to Phi (exploiting the structure of the Jacobi theta function).

**This is the most promising non-circular direction for improving the Lambda upper bound
without first solving RH.**

## The Lower Bound Situation

Lambda >= 0 (Rodgers-Tao 2020) is the strongest unconditional lower bound.
Lambda >= -1.1 * 10^{-11} (Ki-Kim-Lee 2009) is the best historical numerical lower bound,
now superseded.

Combined: Lambda in [0, 1/2] unconditionally. RH iff Lambda = 0.
