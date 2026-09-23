# LEHMER_PAIRS.md: Lehmer Pairs and the de Bruijn-Newman Constant

## What Is a Lehmer Pair?

A Lehmer pair is a pair of consecutive nontrivial zeros rho_n = 1/2 + i*gamma_n and
rho_{n+1} = 1/2 + i*gamma_{n+1} of zeta where the normalized gap

  Delta_n = (gamma_{n+1} - gamma_n) * log(gamma_n / (2 pi)) / (2 pi)

is much smaller than 1 (the typical normalized gap is approximately 1 by the Riemann-von
Mangoldt formula).

"True" Lehmer pairs: Delta_n << 1 (significantly smaller than average). In practice, the
first few Lehmer pairs have Delta_n of order 10^{-2} or smaller.

---

## Connection to Lambda

**Theorem (Csordas-Norfolk-Varga 1988):** If rho_n and rho_{n+1} are a Lehmer pair
with normalized gap Delta_n, then:

  Lambda > -C * Delta_n^2

for an explicit constant C depending on the heights gamma_n.

This gave lower bounds on Lambda: the more tightly spaced the Lehmer pair, the SMALLER
the allowed negative value of Lambda. Extremely tight Lehmer pairs force Lambda > -epsilon
for small epsilon.

The Rodgers-Tao result (liminf Delta_n = 0, i.e., zero gaps approach zero) extends this
to Lambda >= 0.

---

## Can Lehmer Pairs Give Upper Bounds?

**Question:** Can the EXISTENCE of Lehmer pairs (closely spaced zeros) force Lambda <= C for
some C < 1/2?

**Analysis:**

The Csordas-Norfolk-Varga theorem gives a LOWER BOUND on Lambda from Lehmer pairs. The
mechanism: closely spaced zeros FORCE Lambda to be large (not too negative). This is a
lower bound, not an upper bound.

For an UPPER BOUND, we would need: the spacing of zeros forces Lambda <= C. The relevant
mechanism would be: if zeros are very WIDELY spaced, the heat flow needed to make them
coalesce (if they were complex) would be small. But zeros that are widely spaced are
simply far from each other and do not create complex conjugate pairs under a small heat flow.

**The relevant condition for Lambda <= C:** The EXISTENCE of complex zero pairs of H_0 = Xi
at distance at most sqrt(C) from the real axis (in the z-plane). Zero spacing of REAL zeros
does not directly force the presence of such complex pairs.

**Conclusion:** Lehmer pairs provide LOWER bounds on Lambda. They do not provide UPPER bounds.
The mechanism runs in only one direction.

---

## Widely Spaced Zeros and the Upper Bound

Intuitively, if all zeros of Xi were very widely spaced, the heat flow would not need to
merge any nearby pairs (since they are far apart), and Lambda might be small (close to 0).
But "widely spaced" refers to the normalized gap Delta_n being LARGE (>> 1), which is the
opposite of a Lehmer pair.

**Can widely-spaced zeros force Lambda <= C?**

Not directly. Widely spaced zeros of Xi on the real axis (corresponding to RH zeros) are
consistent with Lambda = 0. But they do not FORCE Lambda to be small -- Lambda = 0 is
already the minimum possible value given Lambda >= 0. And widely spaced zeros could coexist
with off-line zeros at Lambda = 0 (if RH is exactly satisfied).

The zero spacing controls the dynamics AMONG REAL zeros. Lambda is controlled by whether
any COMPLEX zeros of Xi exist. The spacing of real zeros does not determine the existence
of complex zeros.

---

## Specific Numerical Data

The smallest known normalized Lehmer pair (from computational data):

  gamma_n ~ 7005.1, delta_n ~ 0.0019 (extremely small normalized gap)

This is the pair that originally motivated the Lehmer pairs approach. It gives:

  Lambda > -C * (0.0019)^2 ~ -C * 3.6 * 10^{-6}

for some explicit C. The numerical lower bounds from Csordas et al. were of this magnitude.

The Rodgers-Tao theorem supersedes all such numerical lower bounds by proving Lambda >= 0
with no computation.

---

## Conclusion

Lehmer pairs:
- Provide LOWER bounds on Lambda (historical, now superseded by Rodgers-Tao).
- Do NOT provide upper bounds on Lambda.
- The mechanism (closely-spaced zeros -> lower bound on Lambda) does not reverse.

**Classification:** No useful route to Lambda <= C for C < 1/2 from Lehmer pairs.
