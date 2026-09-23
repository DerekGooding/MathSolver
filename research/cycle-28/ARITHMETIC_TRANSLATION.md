# ARITHMETIC_TRANSLATION.md: Can Arithmetic Data Bound Lambda?

## The Core Translation Problem

Can we express the condition Lambda <= C as a statement about arithmetic quantities
(Lambda(n), psi(x), pi(x), etc.) that are controlled by known unconditional estimates?

---

## Step 1: Lambda <= C in Analytic Terms

Lambda <= C means: H_C has only real zeros.

H_C(z) = integral_{-inf}^{inf} e^{C u^2} Phi(u) e^{izu} du.

This is the Fourier transform of G_C(u) = e^{C u^2} Phi(u).

For H_C to have only real zeros, G_C must be in the "correct" function class. By the
Paley-Wiener theorem and LP class theory, this is equivalent to G_C satisfying:

  G_C is in the Polya class: positive, logarithmically concave on (0,inf), etc.

The condition is complex and not easily reducible to pointwise arithmetic bounds.

---

## Step 2: Connection to the Explicit Formula

The explicit formula connects sum Lambda(n)/n^s to sum_rho 1/(s-rho). Under the heat
flow, the zero set {z_k} deforms. The function H_t is related to the Hadamard product:

  H_t(z) = e^{A_t + B_t z^2} * prod_k (1 - z/z_k(t)) e^{z/z_k(t)}

where the product is over the real zeros z_k(t) (when they are real).

The logarithmic derivative of H_t at a point z encodes the sum of reciprocals of zeros,
which connects back to the explicit formula. However, extracting an arithmetic bound on
Lambda from this connection requires knowing the explicit behavior of the zeros under the
heat flow -- which brings us back to the zero locations.

---

## Step 3: Prime Sums and H_t

Define the prime sum:

  psi(x) = sum_{n <= x} Lambda(n) = x - sum_rho x^rho/rho - log(2pi) - (1/2) log(1 - x^{-2})

The error term psi(x) - x = -sum_rho x^rho/rho encodes the zero contributions.

**Question:** Does knowledge of |psi(x) - x| <= f(x) for some unconditional f imply Lambda <= C?

**Analysis:** The error term |psi(x) - x| is controlled by the real parts of the zeros.
Specifically, the dominant contribution comes from zeros with Re(rho) as large as possible.
If all zeros satisfy Re(rho) <= 1/2 + delta, then:

  |psi(x) - x| << x^{1/2 + delta} (sum of 1/|rho|)

Conversely, an unconditional bound |psi(x) - x| << x^{1/2 + delta} would NOT immediately
give Re(rho) <= 1/2 + delta for all zeros. The explicit formula runs both ways only under
strong analytic hypotheses.

**Current unconditional bound on psi(x) - x:** The best known unconditional bound is:

  psi(x) - x = O(x exp(-c (log x)^{3/5} (log log x)^{-1/5}))

(Vinogradov-Korobov type). This is FAR from x^{1/2} (which would be RH).

**What this translates to for Lambda:**

  psi(x) - x = O(x exp(-c (log x)^{3/5}...))

implies that zeros satisfy Re(rho) < 1 - c / (log T)^{2/3} (the zero-free region).
The heat-flow threshold corresponding to a zero-free region is NOT a direct translation.
There is no known formula Lambda <= C given only a zero-free region of this type.

**Conclusion:** The arithmetic prime-sum estimates do not directly translate into a bound on Lambda.

---

## Step 4: The Fundamental Obstruction

The de Bruijn-Newman constant Lambda is determined by the FARTHEST off-line zero from the
critical line (loosely speaking -- Lambda is determined by the "worst" zero configuration).
Specifically:

  Lambda ~ max_rho {(Re(rho) - 1/2)^2 / C_rho}

where C_rho is some normalization depending on the height of rho. (This is heuristic, not
an exact formula.)

Existing arithmetic estimates give:
- Zero-free regions: no zeros with Re(rho) > 1 - c/log|t|.
- Zero density: N(sigma, T) << T^{A(1-sigma)}, i.e., FEW zeros far from the critical line.

**What arithmetic estimates CANNOT give:**
- An unconditional bound Re(rho) <= 1/2 + delta for any delta < 1/2.
- Equivalently, they cannot force Lambda < C for any C < 1/2, because they allow zeros
  at Re(rho) up to 1 - c/log|t|, which is much further from 1/2 than any fixed C.

**Quantitative gap:**

Zero-free region: Re(rho) < 1 - c/log|t|.
Required for Lambda <= C: Re(rho) <= 1/2 + f(C) (some function of C, roughly sqrt(C)).
Current gap: (1 - c/log|t|) >> (1/2 + f(C)) for any C < 1/2.

The zero-free region only guarantees no zeros within c/log|t| of Re(s) = 1.
For Lambda <= C with C < 1/2, we would need zeros to be within roughly sqrt(C) of Re(s) = 1/2.
This is a fundamentally stronger constraint.

---

## Step 5: Can Density Estimates Help?

Zero-density: N(sigma, T) << T^{A(1-sigma)} (log T)^B.

**Why this is insufficient for Lambda <= C:**

Lambda is determined by whether ANY zeros exist off the critical line. A density estimate
allows for N(sigma, T) zeros off the critical line -- possibly many. Even if N(sigma, T) -> 0
as sigma -> 1, this does not force N(sigma, T) = 0 for any sigma > 1/2.

More precisely: N(sigma, T) << T^{A(1-sigma)} allows N(1/2 + delta, T) up to T^{A delta},
which grows to infinity. So density estimates allow infinitely many off-line zeros, which is
incompatible with Lambda = 0 (RH) but compatible with Lambda in (0, 1/2).

**Density alone cannot bound Lambda from above below 1/2.**

---

## Conclusion: The Arithmetic Translation Fails

**Theorem (informal):** Currently known unconditional arithmetic estimates on psi(x),
pi(x), N(sigma, T) cannot produce a bound Lambda <= C for any explicit C < 1/2.

**The exact obstruction:**

The translation from arithmetic prime estimates to a bound on Lambda requires controlling
the MAXIMUM real part of off-line zeros. Current arithmetic estimates do not force any
unconditional zero-free region of the form Re(rho) <= 1/2 + delta for fixed delta < 1/2.
The gap between the best zero-free region (Re(rho) < 1 - c/log|t|, which allows Re(rho)
very close to 1) and RH (Re(rho) = 1/2) cannot be bridged by known arithmetic methods.

This constitutes a precise quantitative version of the Riemann Rigidity Obstruction
specialized to the de Bruijn-Newman framework.
