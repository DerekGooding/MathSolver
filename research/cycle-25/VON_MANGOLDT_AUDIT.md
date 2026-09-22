# Von Mangoldt Positivity Audit

## 1. The Exact Setup

For Re(s) > 1, the logarithmic derivative of the Riemann zeta function satisfies:

    -zeta'(s)/zeta(s) = sum_{n=1}^{inf} Lambda(n) / n^s

where Lambda(n) = log p if n = p^k for some prime p and integer k >= 1, and Lambda(n) = 0 otherwise.

**Established facts (unconditional):**
- Lambda(n) >= 0 for all n. This is a purely multiplicative-arithmetic fact.
- The Dirichlet series converges absolutely for Re(s) > 1.
- The function -zeta'/zeta extends meromorphically to C with:
  - A simple pole at s = 1 with residue -1.
  - Simple poles at every nontrivial zero rho of zeta, each with residue +1.
  - Simple poles at the trivial zeros s = -2, -4, -6, ..., each with residue +1.

## 2. The Fundamental Domain Problem

**The core obstruction:** The Dirichlet series representation Lambda(n)/n^s is valid and exhibits non-negativity only in Re(s) > 1. The nontrivial zeros of zeta lie in the open strip 0 < Re(s) < 1.

Analytic continuation does NOT preserve coefficient positivity in any sense that straightforwardly implies zero location.

**Explicit counterexample to "positive coefficients imply half-plane zero location":**

Consider any Dirichlet series F(s) = sum a_n / n^s with a_n >= 0 that extends analytically beyond Re(s) = 1. The function F can have zeros anywhere in the complex plane. For instance, the partial zeta functions associated to non-trivial Dirichlet characters (appropriately modified) have non-negative coefficients in suitable senses yet possess zeros off the critical line (in the Davenport-Heilbronn sense when linearly combined).

More concretely: take F(s) = zeta(s) * G(s) where G has positive Dirichlet coefficients. The product has non-negative coefficients but zeros wherever G = 0, which can be placed off the critical line.

**Conclusion:** Lambda(n) >= 0 does NOT directly constrain zero locations via positivity of the Dirichlet series alone. The argument "positive coefficients implies special zero location" fails.

## 3. The Herglotz/Stieltjes/Pick Function Question

A Herglotz function (or Pick function) is a holomorphic function mapping the upper half-plane into itself. A Stieltjes function is of the form integral_0^inf d_mu(t)/(s+t) with a positive measure mu. These functions have constrained zero locations (poles on the negative real axis for Stieltjes).

**Question:** Is -zeta'/zeta a Herglotz or Stieltjes function restricted to some half-plane?

**Answer:** No. The function -zeta'/zeta has poles at the nontrivial zeros rho, which lie in the critical strip with Im(rho) != 0. A Herglotz function cannot have non-real poles in the upper half-plane. Therefore -zeta'/zeta restricted to any standard half-plane does not have the Herglotz or Stieltjes property.

The positive Dirichlet series for Re(s) > 1 gives a Laplace-type representation (via the Perron-Stieltjes integral), but this representation does not extend to a full Herglotz function because the measure is supported on [1, inf) in a way that does not prevent non-real poles upon continuation.

**Conclusion:** The Herglotz/Stieltjes route does not apply to -zeta'/zeta without additional hypotheses that are themselves equivalent to RH.

## 4. The Completely Monotone Function Test

A function f: (0,inf) -> R is completely monotone if (-1)^n f^(n)(x) >= 0 for all n >= 0 and x > 0. By Bernstein's theorem, f is completely monotone if and only if it is the Laplace transform of a non-negative measure.

**Question:** Is -zeta'/zeta (restricted to the positive real axis) completely monotone?

**Answer:** On the positive real axis s = sigma > 1, the function -zeta'(sigma)/zeta(sigma) is positive and decreasing. But complete monotonicity is a much stronger condition. The derivatives alternate in sign for Laplace transforms of positive measures. This requires the spectral measure to be positive, which for -zeta'/zeta is the measure supported on {Lambda(n) log n} weighted terms -- this is a positive measure! So -zeta'/zeta IS completely monotone on (1, inf).

**However:** Complete monotonicity on (1, inf) tells us nothing directly about zeros in 0 < Re(s) < 1. The Bernstein-Widder theorem guarantees that a completely monotone function on (0, inf) extends analytically to C \ (-inf, 0], but it does NOT constrain zeros of the analytic continuation. The logarithm of a completely monotone function is convex but can have complex zeros anywhere.

**Conclusion:** Complete monotonicity of -zeta'/zeta on the real axis does not imply RH.

## 5. The Pole Representation and Sign Constraints

The explicit formula for -zeta'/zeta is:

    -zeta'/zeta(s) = -1/(s-1) + sum_rho 1/(s - rho) + B + sum_n 1/(s + 2n)

where B is a constant, rho ranges over nontrivial zeros, and the sum over trivial zeros is included.

**Can positivity of the Dirichlet series impose sign constraints on the pole locations?**

For Re(s) > 1, the Dirichlet series is positive. The pole expansion is also convergent there. Writing:

    Re(-zeta'/zeta(sigma)) = -1/(sigma-1) + sum_rho Re(1/(sigma - rho)) + B + sum_n 1/(sigma + 2n) >= 0

This gives:

    sum_rho Re(1/(sigma - rho)) >= 1/(sigma-1) - B - sum_n 1/(sigma + 2n)

For rho = beta + i*gamma, Re(1/(sigma - rho)) = (sigma - beta)/((sigma-beta)^2 + gamma^2).

**Key observation:** If beta > 1/2, then for sigma slightly above 1, the term (sigma - beta)/((sigma-beta)^2 + gamma^2) can still be positive (since sigma > 1 > beta is not guaranteed -- we need sigma > beta). This means the constraint from positivity of the sum does NOT immediately force beta <= 1/2. The positivity constraint is satisfied regardless of whether beta is 1/2 or not, as long as the zeros come in conjugate pairs and functional equation pairs.

**Conclusion:** The positivity constraint from the Dirichlet series in Re(s) > 1 does not force Re(rho) = 1/2. It is consistent with the functional equation placing zeros in symmetric pairs (rho, 1-rho) which could both have Re not equal to 1/2.

## 6. Overall Verdict

**Von Mangoldt positivity (Lambda(n) >= 0) does NOT provide a known mechanism for forcing Re(rho) = 1/2.**

Classification: INSUFFICIENT AS CURRENTLY UNDERSTOOD.

The exact failure is: coefficient positivity in Re(s) > 1 does not propagate into geometric constraints on poles of the meromorphic continuation in 0 < Re(s) < 1. The functional equation symmetry already accounts for the pairing structure; it does not force the critical line.

This is NOT a proof that Lambda(n) >= 0 is irrelevant. It is a statement that the obvious route (positivity of Dirichlet series implies constrained zero location) fails, and no alternative route is currently known.
