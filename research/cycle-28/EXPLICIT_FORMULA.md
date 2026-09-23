# EXPLICIT_FORMULA.md: Can the Explicit Formula Bound Lambda?

## The Explicit Formula as a Source of Inequalities

The prime-sum explicit formula:
  psi(x) = x - sum_rho x^rho/rho - log(2pi) - (1/2)log(1 - x^{-2})

And the dual form:
  -zeta'/zeta(s) = sum Lambda(n)/n^s = 1/(s-1) - sum_rho 1/(s-rho) + holomorphic

These connect prime distribution to zero locations.

---

## Can the Explicit Formula Produce an Arithmetic Bound on Lambda?

**Attempted translation:**

Suppose we have an arithmetic inequality of the form:
  |sum_{n <= X} Lambda(n) F(n)| <= B(X)   for some function F and bound B.

Via the explicit formula, this translates to:
  |sum_rho F_hat(rho) - archimedean_terms| <= B(X)

where F_hat is a suitable transform. If F_hat(rho) is dominated by the real zeros of H_t
(i.e., if the transform is sensitive to zero locations), then this might constrain where
the zeros can be.

**The Weil criterion as explicit formula:** The Weil positivity criterion IS this:
  W(f) = -f_hat(0) - f_hat(1) + sum_rho f_hat(rho) >= 0

(with appropriate normalization). The explicit formula expresses W(f) in terms of prime sums.
So the explicit formula CAN produce inequalities about sum_rho f_hat(rho) -- but only
constrained by what the prime sums can deliver.

**Key question:** Can the prime-sum bound on |sum_rho f_hat(rho)| force Re(rho) = 1/2
(or Lambda = 0)?

**The answer is NO without RH-level information:** The explicit formula expresses an
EXACT EQUALITY between prime sums and zero sums. It does not provide an inequality
that bounds Re(rho) away from 1/2 + delta without already knowing the zero locations.

---

## The Weil/Explicit Formula Route Is Circular

The explicit formula says:
  prime arithmetic data = (sum over zeros) + (archimedean terms)

Rearranging:
  sum over zeros = prime arithmetic data - archimedean terms

This allows us to compute the sum over zeros from the prime data. But to force
Re(rho) = 1/2 from this, we would need the prime arithmetic data to be POSITIVE
in a specific sense -- which is the Weil criterion, equivalent to RH.

**Conclusion:** The explicit formula, used as a source of inequalities constraining Lambda,
leads directly to the Weil positivity condition W(f) >= 0, which is RH-equivalent.
This is circular as an independent route to Lambda <= C for C < 1/2.

---

## Heat-Flow Translation of the Explicit Formula

H_t(z) is related to zeta via:
  log H_t(z) = sum_k log(1 - z/z_k(t))   (formally)

where z_k(t) are the (real or complex) zeros of H_t.

The explicit formula for H_t would involve prime sums modified by the heat kernel:
  sum_n Lambda(n) e^{-t(log n)^2/4} n^{-iz/2} ~ sum_{z_k(t)} explicit_function

The heat kernel weight e^{-t(log n)^2/4} suppresses large n exponentially for t > 0.
This makes the sum over primes rapidly convergent.

**For t = 0:** H_0 = Xi, and the explicit formula reduces to the standard one.

**For t > 0:** The suppressed prime sum encodes only short-range prime behavior. As t increases,
longer and longer primes are suppressed. At t = 1/2 (de Bruijn's threshold), only the very first
few primes contribute significantly.

**Observation:** For LARGE t (near 1/2), the heat-modified prime sum is effectively controlled
by only the smallest primes (2, 3, 5, ...). The real-rootedness of H_{1/2} is guaranteed by
de Bruijn's theorem, which uses only the structure of Phi (not specific prime values).

**For t slightly above 0:** All primes contribute significantly. The connection between the
prime sum and real-rootedness of H_t is not known to be unconditionally controllable.

---

## Schur-Positivity and Heat Flow

A potential avenue: Schur-convexity or log-convexity arguments for the heat-flow family.

**Observation:** H_t(iz) is an even function of z, and for real z, H_t(iz) is a Stieltjes-type
transform. The log-convexity of certain transforms has been used in LP class theory.

**Specific candidate:** Jensen inequalities for H_t evaluated at specific points. If H_t(0) > 0
and H_t grows in a log-convex manner, this might constrain zero locations.

**Current status:** No known theorem connects Jensen-type inequalities for H_t to a bound
Lambda <= C for C < 1/2 without using RH-level information.

---

## Conclusion: The Explicit Formula Cannot Improve the Bound

The explicit formula connects prime arithmetic to zero locations via an exact identity. Using it
as a source of INEQUALITIES requires additional positivity input (the Weil criterion), which is
RH-equivalent. 

**The heat-flow version of the explicit formula (at t > 0) suppresses long-range prime information,
making it easier to handle analytically, but the resulting bounds are not unconditionally stronger
than Lambda <= 1/2.**

No arithmetic inequality derivable from the explicit formula via currently known methods produces
Lambda <= C for any unconditional C < 1/2.
