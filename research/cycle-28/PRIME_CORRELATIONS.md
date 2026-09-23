# PRIME_CORRELATIONS.md: Can Prime Correlations Constrain Lambda?

## Setup

Candidate quantities:
- A(h, X) = sum_{n <= X} Lambda(n) Lambda(n+h)
- B(X) = sum_{n <= X} Lambda(n)^2
- Selberg integral: integral_1^X (psi(x) - x)^2 dx / x^2

---

## Quantity A: Binary Correlations sum Lambda(n) Lambda(n+h)

**Strongest unconditional theorem:** The Goldston-Pintz-Yildirim (GPY, 2005) result and
subsequent work show that

  liminf_{n -> inf} (p_{n+1} - p_n) / log(p_n) = 0

and Maynard (2013) / Polymath 8b (2014) show gaps satisfying p_{n+1} - p_n <= 246 infinitely often.

**These are statements about PRIME GAPS, not about Lambda correlations directly.**

The correlation sum A(h, X) is related to prime gaps, but the exact relationship is:

  sum_{n <= X} Lambda(n) Lambda(n+h) ~ C(h) * X

(conjecturally, by Hardy-Littlewood), where C(h) > 0 for even h. UNCONDITIONALLY:

  sum_{n <= X} Lambda(n) Lambda(n+h) >= (1 + o(1)) * X   for even h (Maynard/GPY)

This is a qualitative lower bound (existence of prime pairs), not a quantitative bound
useful for Lambda (the de Bruijn-Newman constant).

**Connection to de Bruijn-Newman Lambda:** There is no known formula relating A(h, X) to
the de Bruijn-Newman constant Lambda. The heat-flow parameter Lambda is determined by the
global zero structure of zeta, not by finite prime pair counts. A qualitative lower bound
on A(h, X) does not control the imaginary parts of potential complex zeros of H_t.

**Verdict:** Binary prime correlations cannot directly bound Lambda. No known inequality of
the form A(h, X) <= B => Lambda <= C exists.

---

## Quantity B: Selberg's Integral

**The integral:**

  integral_1^X (psi(x) - x)^2 dx / x^2

is computable unconditionally via the explicit formula:

  integral_1^X (psi(x) - x)^2 / x^2 dx = sum_{rho, rho'} X^{rho + rho' - 2} / ((rho-1)(rho'-1)(rho+rho'-2)) + ...

This integral encodes the SECOND MOMENT of the prime error term. Selberg (1946) showed:

  integral_1^X (psi(x) - x)^2 / x^2 dx ~ (1/2) log X   (unconditional)

**Connection to Lambda:** This integral is controlled by the zeros of zeta via the explicit
formula. The main contribution is from pairs (rho, rho') with rho + rho' near 2. If all
zeros satisfy Re(rho) = 1/2, the dominant contribution is from pairs with
Re(rho) + Re(rho') = 1, giving X^{1-2} = X^{-1} type contributions. But since the integral
grows like log X, there must be contributions from many zeros.

The Selberg integral DOES encode information about all zeros. But extracting from it a bound
on Lambda requires knowing that the integral cannot be made as large as it is unless zeros
are close to the critical line. This is circular: the integral is consistent with zeros at
Re(rho) = 1/2 (giving the correct log X behavior) but the exact value of Lambda is not
controlled by the integral alone.

**Verdict:** The Selberg integral gives a second-moment control on the prime error, consistent
with RH but not forcing it. No known implication Selberg integral => Lambda <= C for C < 1/2.

---

## Quantity C: Quadratic Forms from the Explicit Formula

The Weil explicit formula writes:

  sum_n Lambda(n) f(n) = -f_hat(1) - sum_rho f_hat(rho) + archimedean terms

where f_hat is a suitable transform of f. This is the source of the Weil positivity criterion
W(f,f) >= 0 (equivalent to RH). Reformulating W(f,f) in terms of prime sums:

  W(f,f) = -sum_n Lambda(n) |f_hat(n)|^2 + ... >= 0

This is a quadratic form in the primes that, if positive, implies RH.

**Connection to Lambda:** W(f,f) >= 0 for all f is equivalent to RH, hence to Lambda = 0.
A bound W(f,f) >= -C for a specific f might translate to a specific partial constraint,
but:
(a) Such a bound depends on the test function f.
(b) The best achievable bound from prime estimates would still be circular.

**Verdict:** The Weil quadratic form does not provide a non-circular route to bounding Lambda.

---

## Conclusion: Prime Correlations Cannot Constrain Lambda

The mathematical picture is:
- Prime correlations encode Type V information (zero spacings) and Type B information
  (behavior near Re(s) = 1).
- The de Bruijn-Newman constant Lambda encodes the maximum "imaginary distance" of any
  complex zero of H_0 from the real axis.
- Type V and Type B information do not constrain "imaginary distance of complex zeros"
  in the heat-flow sense without additional geometric input.
- The only arithmetic quantities that directly control Lambda are the zero locations
  themselves -- which is RH.

**No prime correlation inequality is known that independently implies Lambda <= C for C < 1/2.**
