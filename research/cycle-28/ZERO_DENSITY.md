# ZERO_DENSITY.md: Can Zero-Density Estimates Constrain Lambda?

## The Central Question

Can the estimate N(sigma, T) << T^{A(1-sigma)} (log T)^B for sigma > 1/2 be used
to bound Lambda from above below 1/2?

---

## 1. What Zero-Density Estimates Say

The zero-density estimate:
  N(sigma, T) := #{rho : zeta(rho) = 0, Re(rho) >= sigma, 0 < Im(rho) <= T}

The strongest unconditional estimates:
- Ingham (1940): N(sigma, T) << T^{3(1-sigma)/2} log^5 T.
- Huxley (1972): N(sigma, T) << T^{(3/2)(1-sigma) + eps}.
- Jutila (1977): improvements for specific ranges.

All of these are POLYNOMIAL in T with an exponent that goes to 0 as sigma -> 1.

**What density estimates DO establish:**
- For sigma close to 1, N(sigma, T) is very small (polynomially small in T).
- In the limit sigma -> 1, N(sigma, T) -> 0 faster than any power of T.

**What density estimates do NOT establish:**
- N(sigma, T) = 0 for any sigma > 1/2.
- In other words, density estimates allow for zeros at any Re(rho) > 1/2.

---

## 2. The Lambda-vs-Density Translation

Lambda is determined by whether any zeros exist off the critical line. Even a single zero at
Re(rho) = 1/2 + delta would force Lambda > 0 (if the zero is complex in the Ξ sense). The
heat-flow time needed to merge a complex zero back to the real axis is approximately:

  t_merge ~ (Im of zero of H_t) ^ 2 / (normalization factor)

More precisely: if a zero of zeta is at rho = 1/2 + alpha + i*gamma (with alpha > 0, gamma real),
the corresponding zero of Ξ is at z = gamma + i*alpha (in the z-plane of H_0). For H_t to have
this zero be real, the heat flow must have time at least of order alpha^2 to merge it.

Therefore: Lambda >= C * alpha^2 where alpha = Re(rho) - 1/2 for any off-line zero rho.

**Translating density to Lambda:** If N(sigma, T) = k zeros satisfy Re(rho) = sigma = 1/2 + alpha,
then Lambda >= C * alpha^2. But we WANT an upper bound Lambda <= C_0. Density estimates give:

  "There exist at most T^{A(1-sigma)} zeros with Re(rho) >= sigma."

This does NOT give "Lambda <= C_0" because:
(a) Lambda is bounded from below by any single off-line zero, and zero-density allows many.
(b) Lambda is bounded from above (Lambda <= 1/2) unconditionally.
(c) Knowing N(sigma, T) << T^{A(1-sigma)} does not tell us the maximum alpha among all zeros.

**The key distinction:**
- Density estimates bound the COUNT of off-line zeros (and say it's small).
- Lambda is controlled by the WORST (farthest) off-line zero.
- "Few far-from-line zeros" (density) does not force "all zeros close to the line" (small Lambda).

---

## 3. Quantitative Illustration of the Obstruction

Suppose (hypothetically) that N(sigma, T) = 1 for all T and sigma near 1/2. (This is a very
crude model.) Then there would be one off-line zero at Re(rho) = sigma. This forces Lambda >= C*(sigma - 1/2)^2.

The zero-density bound N(1/2 + 0.4, T) << T^{0.6 * 3/2} = T^{0.9} allows up to T^{0.9} zeros
with Re(rho) >= 0.9. Even with "only" T^{0.9} zeros that far off the line, Lambda would be forced
to be very close to 1/2 (since those zeros have Re(rho) near 1, giving alpha near 1/2 in the
Lambda bound above).

**Moral:** The density estimates are consistent with Lambda being anywhere in [0, 1/2]. They do not
constrain Lambda to a subinterval of [0, 1/2].

---

## 4. Log-Free Density Estimates

The log-free zero-density estimate of Jutila and others:
  N(sigma, T) << T^{c(1-sigma)}

for some specific constant c. These are slight improvements over Huxley but the same qualitative
situation holds: they bound the count, not the location, of off-line zeros.

**Zero repulsion:** Zeros cannot be too close to each other. The repulsion theorem says:
  If rho_1, rho_2 are distinct zeros with |rho_1 - rho_2| <= delta, then
  |rho_1 - rho_2| >= C / log|Im(rho_1)|.

This gives spacing constraints (Type V) but not horizontal constraints (Type H).

---

## 5. The Density Hypothesis and Lambda

The Density Hypothesis (conjectural) states: N(sigma, T) << T^{2(1-sigma)+eps}.

Even if this conjecture were proved:
- It would give a better density estimate.
- It would NOT force N(sigma, T) = 0 for sigma > 1/2.
- It would NOT give Lambda < 1/2 unconditionally.

The Density Hypothesis is weaker than RH and does not force Lambda = 0.

---

## Conclusion

**Zero-density estimates cannot produce an unconditional upper bound Lambda < 1/2.**

The fundamental reason: density bounds the count of off-line zeros but not their existence.
Lambda is determined by the farthest-off-line zero (informally), not by the count.
A single off-line zero at Re(rho) = 1/2 + alpha forces Lambda >= C * alpha^2 > 0.
Density estimates allow for such zeros to exist at all sigma > 1/2.

**Classification:** Outcome E (Quantitative Barrier Identified).

The exact missing quantity: an unconditional zero-FREE-REGION of the form
  Re(rho) < 1/2 + delta   for some fixed delta < 1/2.

No such region is currently known unconditionally. The zero-density estimates control the
NUMBER of far-off-line zeros but cannot establish that the zero-free region extends
from Re(s) = 1 all the way to Re(s) = 1/2 + delta.
