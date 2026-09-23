# CIRCULARITY_AUDIT.md: Adversarial Circularity Tests for Lambda Upper Bound Proposals

## Audit Protocol (repeated from Cycle 27 framework, applied to Lambda)

For each proposed bound Lambda <= C, apply tests A-H. Failure at any test requires
documenting the exact failure mode.

---

## Proposal 1: Zero-Density Estimate => Lambda <= C

**Claim:** N(sigma, T) << T^{A(1-sigma)} implies Lambda <= f(A, sigma) for some C < 1/2.

### Test A: Does the proof assume RH?
No -- density estimates are unconditional.

### Test B: Does it assume Lambda <= 0 directly or indirectly?
Not directly.

### Test C: Assume Weil positivity?
No.

### Test E: Use a zero-location statement stronger than the conclusion?
YES. Deriving "Lambda <= C" from density requires knowing the MAXIMUM Re(rho) across all
zeros, not just their count. Density bounds the count; Lambda is determined by the location
of the worst zero. This is a logical gap, not circularity per se.

### Test F: Finite numerical verification promoted to infinite theorem?
No.

### Test G: Error term hiding RH?
Not applicable.

**Verdict: DOES NOT FAIL circularity tests per se, but FAILS the logical gap test.
Zero-density => Lambda <= C requires an additional step (bounding max Re(rho)) that
is not provided by density alone. The argument is not circular; it is INCOMPLETE.**

---

## Proposal 2: Explicit Formula Inequality => Lambda <= C

**Claim:** An inequality derivable from the explicit formula implies Lambda <= C.

### Test A: Assume RH?
The explicit formula is unconditional as an EQUALITY. Using it as an INEQUALITY to force
positivity requires additional positivity input.

### Test C: Assume Weil positivity?
The inequality |prime_sum| <= B leads via the explicit formula to |sum_rho f_hat(rho)| <= B.
Forcing this to imply Re(rho) = 1/2 requires the prime sum to be POSITIVE in the Weil sense,
which IS Weil positivity (RH-equivalent).

**Test C FAILS: The argument reduces to Weil positivity.**

**Verdict: CIRCULAR. The explicit formula route reduces to the Weil criterion.**

---

## Proposal 3: de Bruijn Threshold Can Be Lowered Below 1/2

**Claim:** The de Bruijn argument showing H_{1/2} is real-rooted can be improved to show
H_{t_0} is real-rooted for some t_0 < 1/2, unconditionally.

**Analysis:** De Bruijn's proof for t >= 1/2 relies on the fact that e^{(1/2)u^2} Phi(u)
is in the Polya frequency class (PF), which ensures the convolution preserves real-rootedness.
For t < 1/2, the function e^{t u^2} Phi(u) is NOT in PF (this is why 1/2 is sharp in de Bruijn's
argument). Lowering the threshold would require a new theorem about Phi specifically -- not about
general functions in the Polya class.

### Test A: Assume RH?
No -- but proving H_{t_0} is real-rooted for t_0 < 1/2 IS equivalent to Lambda <= t_0, which
is STRICTLY STRONGER THAN Lambda <= 1/2. It is not equivalent to RH unless t_0 = 0.

### Test G: Asymptotic hiding RH-level error?
The error comes from the specific structure of Phi, not from RH. Whether Phi has special
positivity properties below t = 1/2 is a question about the Jacobi theta function, not directly
about primes.

**Verdict: NOT CIRCULAR but the specific claim (H_{t_0} real-rooted for t_0 < 1/2) is UNPROVED.
It is not equivalent to RH for t_0 in (0, 1/2). It would require a new analytic theorem
about the specific function Phi. This is the most promising NON-CIRCULAR avenue identified
in this audit.**

---

## Proposal 4: Laguerre Inequalities for Phi

**Claim:** Checking specific Laguerre-Polya inequalities for Phi at t < 1/2 could show H_t
is real-rooted.

The Laguerre-Polya class inequalities require: the sequence of Taylor coefficients a_n of
H_t satisfies a_n^2 >= a_{n-1} * a_{n+1} (log-concavity), and more refined conditions.

**Checking log-concavity:**
This is a FINITE computation (for any specific t) that could in principle be verified.
If log-concavity and all higher Laguerre conditions are verified for t = t_0 < 1/2, this
gives Lambda <= t_0.

**Caveats:**
- The Taylor coefficients of H_t must be computed, which requires summing over the zeros of Xi
  (or equivalently over primes via the explicit formula). This is NOT a simple finite computation.
- The Laguerre conditions involve infinitely many inequalities. Verifying all of them for
  specific t_0 < 1/2 is equivalent to checking that H_{t_0} is in the LP class, which is
  equivalent to Lambda <= t_0.

**Test H: Merely transforms Lambda = 0 into different notation?**
For t_0 = 0: YES, this is equivalent to RH. For t_0 in (0, 1/2): NO, this would be a
strictly weaker statement that Lambda <= t_0 (not RH). NOT circular for t_0 > 0.

**Verdict: NOT CIRCULAR for t_0 in (0, 1/2). But verification of LP conditions for H_{t_0}
is computationally intractable as a purely theoretical exercise, and amounts to the same
difficulty as directly showing H_{t_0} is real-rooted.**

---

## Overall Circularity Assessment

| Proposal | Circular? | Why? |
|----------|-----------|------|
| Zero-density => Lambda | NOT circular; logically incomplete | Density ≠ maximum Re(rho) |
| Explicit formula inequality | CIRCULAR | Reduces to Weil positivity |
| Rodgers-Tao mechanism reversed | NOT circular; mechanism unavailable | Upper bound uses off-line zero control |
| de Bruijn threshold lowered | NOT circular; UNPROVED | Would require new theorem about Phi |
| Laguerre inequalities verified | NOT circular; computationally intractable | Equivalent to Lambda <= t_0 directly |

**Key finding:** The non-circular proposals all face a common obstruction: proving H_t is
real-rooted for t < 1/2 requires either (a) a new analytic theorem about the specific function Phi,
or (b) direct information about the zero locations -- which is RH information.

The arithmetic data cannot substitute for this structural information without new ideas.
