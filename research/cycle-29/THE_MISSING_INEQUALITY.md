# THE_MISSING_INEQUALITY.md: What Prevents the Existing Machinery From Reaching t = 0

## The Schematic Form of the Known Method

The existing upper-bound method proves, for t = t_0 > 0:

  A(t_0, x, y, theta_data) > 0  =>  H_{t_0}(x + iy) != 0

where A is an explicitly computable analytic quantity depending on:
- t_0 (the heat-flow parameter).
- x (real part of z = x + iy, the H_t argument).
- y (imaginary part; the "complex zero" test coordinate).
- theta_data: specific bounds on the Phi function and its derivatives (involving the n^2 structure).

---

## The Three A-Quantities (One Per Region)

### Outer y-region: y >= y_0(t_0)

The key inequality:

  Re(H_t(x + iy)) >= C_1(t, y) * e^{-C_2 y^2/t} - C_3(t, y) * e^{-C_4 y^2/t - delta}

where C_1, C_2, C_3, C_4 are explicit constants from the theta expansion, and the leading
term dominates because C_1 * e^{-C_2 y^2/t} >> C_3 * e^{-C_4 y^2/t - delta} for y >= y_0(t).

**Critical parameter:** The gap delta = pi * (2^2 - 1^2) * e^{4u} = pi * 3 * e^{4u} enters
from the gap between n=1 and n=2 in the Phi expansion. (The exact form depends on the
precise theta asymptotics.) This gap DECREASES as u -> 0 (the relevant u-scale is set by y and t).

At t = t_0 > 0: the Gaussian factor e^{t_0 u^2} suppresses high-u contributions, making
the n=1 term dominate even at u = 0 (roughly). This gives effective control of the outer region.

At t = 0: the Gaussian factor is 1, and the n=1 dominance is less assured (it depends on y
being large enough, but y ranges over all positive values in the outer region). For small y,
the n=1 vs. n=2 gap is not large enough to separate the terms.

### Outer x-region: |x| >= X_0(t_0), 0 < y <= y_0(t_0)

The key quantity:

  |H_t(x + iy)| >= C_5(t, y) * |cos(x u_0) e^{-x^2/(4t)} + ...| - error

where u_0 is the relevant saddle point. For large |x|, the Gaussian factor e^{-x^2/(4t)}
from the saddle-point expansion dominates.

At t = 0: the saddle-point Gaussian e^{-x^2/(4t)} diverges as t -> 0. The saddle-point
method breaks down entirely. A different asymptotic is needed, but the behavior of Xi(x + iy)
for large |x| and fixed y > 0 is controlled by the vertical strip estimates, which do not
give nonvanishing.

### Inner region: |x| <= X_0(t_0), 0 < y <= y_0(t_0)

The "inequality" here is:

  |H_{t_0}(x + iy)| > 0   for all (x, y) in the compact inner box.

At t = t_0 > 0: This is verified numerically. The function values are bounded below
by the rigorous computation.

At t = 0: This is H_0(x + iy) = Xi(x + iy) != 0, which is a STATEMENT OF RH in the
compact inner box. It CANNOT be analytically derived without RH; it requires either
numerical verification (= partial RH) or a new theorem.

---

## The Missing Inequality: Exact Statement

The missing ingredient to reach t = 0 can be stated as one of the following equivalent formulations:

**Form 1 (Analytic):**
There exists a function B(x, y) such that:
  B(x, y) > 0  for all x in R, y > 0
  AND
  B(x, y) <= |H_0(x + iy)| = |Xi(x + iy)|  for all x, y.

If such B exists and is constructible from known arithmetic data about zeta, it gives
H_0(x + iy) != 0 for all y != 0, i.e., RH.

**Form 2 (Via inner region):**
An unconditional lower bound:
  |Xi(x + iy)| >= f(x, y) > 0  for 0 < y <= y_0, |x| <= X_0,

where f is computable without assuming RH. This is the inner-region analog.

**Form 3 (Via backward heat flow):**
A theorem of the form:
  H_{t_0} has only real zeros  AND  [some propagation property of Phi]  =>  H_0 has only real zeros.

All three forms are equivalent to RH. The question is whether the exact theta structure
makes one of these forms provable from independent principles.

---

## The Quantity Q

Define Q to be the minimum of |Xi(x + iy)| / f_0(x, y) over the inner region, where
f_0 is a reference function. Then:

  Q > 0  <=>  Xi has no zeros in the inner region
           <=>  RH restricted to the inner region.

The missing theorem is: Q > 0 unconditionally.

**Is Q equivalent to Weil positivity?** For the full region (all x, y): Yes. Q > 0 everywhere
is equivalent to RH, which is equivalent to Weil positivity. For specific bounded inner regions:
Q > 0 is a partial statement (weaker than RH, stronger than what is currently known).

The partial statement IS proved computationally (Platt-Trudgian): Q > 0 for y <= T/2pi * (1/(2pi))
or similar (corresponding to zeros verified up to height T). But no ANALYTIC proof of Q > 0
is known even for any specific bounded inner region.

---

## What Theta Structure Could Provide

If the integer-square structure of Phi provides an independent lower bound on |Xi(x + iy)|
via some positivity property (Hankel-matrix positivity, total positivity, etc.), this could
provide an analytic bound on Q. But:

1. Known lower bounds on |Xi(x + iy)| depend on the zeros of Xi.
2. An arithmetic lower bound independent of the zeros would require a new theorem.
3. Such a theorem would be at least as powerful as RH restricted to the inner region.

**The exact difficulty:** Lower bounds on |Xi(x+iy)| require knowing where Xi DOESN'T
vanish. This is zero-location information, which is what RH is about. Theta structure
provides UPPER bounds on |Xi| (via the decay of Phi) but not LOWER bounds, without knowing
the zeros.
