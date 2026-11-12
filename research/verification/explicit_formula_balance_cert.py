#!/usr/bin/env python3
r"""
================================================================================
ROUND 9 / ATTACK XXXVII (REVISED): WEIL EXPLICIT-FORMULA BALANCE CERTIFICATE
================================================================================

The original Round 9 plan proposed an "Adelic Defect"
    D = || SpectralSide - ArithmeticSide ||
for the SL_2(Z) Selberg trace formula and claimed "D = 0  <=>  RH".
That plan conflated two different formulas:
  * Selberg trace formula for SL_2(Z): spectral side = Maass cusp form
    eigenvalues t_j, geometric side = lengths of closed geodesics.
  * Weil explicit formula for zeta: spectral side = zeta zeros,
    arithmetic side = prime powers (Lambda(n)/sqrt(n)).
The formula written in the plan is the Weil explicit formula, so that is what
this script tests.

The Weil explicit formula is a THEOREM proved without RH (Hadamard product +
Euler product). Therefore D = 0 holds unconditionally, and
"D = 0  <=>  RH" would imply RH is proved. It is not: the identity balances for
whatever the true zero multiset is, on or off the line. This script

  1. verifies the balance numerically with explicit, rigorous-style truncation
     bounds (the check this certificate actually gates on);
  2. shows the balance is SENSITIVE to the zero multiset (moving one ordinate
     by 1e-6 breaks it), i.e. the formula encodes the zeros exactly;
  3. shows that a hypothetical off-line quartet enters the zero side through
     the finite, analytic value h(gamma +/- i*delta) -- nothing in the formula
     forbids it. Positivity (Weil's criterion), not balance, is what RH needs.

Verdict for the RH program: Attack XXXVII is REDUCED/CIRCULAR (fails T4).
The identity is a correct, useful numerical sanity check, not an RH detector.

Explicit formula used (h even, entire, rapidly decaying;
g(u) = (1/2pi) int h(r) e^{-iru} dr):

  sum_rho h(gamma_rho) = h(i/2) + h(-i/2) - g(0) log(pi)
                         + (1/2pi) int_R h(r) Re psi(1/4 + i r/2) dr
                         - 2 sum_{n>=2} Lambda(n)/sqrt(n) g(log n)

Test functions: h(r) = exp(-((r-c)/T)^2) + exp(-((r+c)/T)^2),
                g(u) = (T/sqrt(pi)) exp(-T^2 u^2 / 4) cos(c u).

Exit code 0 iff every balance check is within its stated error budget.
================================================================================
"""

import sys
import mpmath as mp

mp.mp.dps = 30

T_WIDTH = mp.mpf(3)
CENTRES = [mp.mpf(0), mp.mpf(30), mp.mpf(60), mp.mpf(120)]
GAMMA_MAX = mp.mpf(200)        # use every zero with 0 < gamma <= GAMMA_MAX
PRIME_CUTOFF = 10_000          # truncate the prime-power sum at n <= PRIME_CUTOFF


def h(r, c):
    return mp.exp(-((r - c) / T_WIDTH) ** 2) + mp.exp(-((r + c) / T_WIDTH) ** 2)


def g(u, c):
    return T_WIDTH / mp.sqrt(mp.pi) * mp.exp(-(T_WIDTH * u) ** 2 / 4) * mp.cos(c * u)


def von_mangoldt_table(n_max):
    lam = [mp.mpf(0)] * (n_max + 1)
    sieve = bytearray([1]) * (n_max + 1)
    for p in range(2, n_max + 1):
        if sieve[p]:
            for m in range(p * p, n_max + 1, p):
                sieve[m] = 0
            logp = mp.log(p)
            pk = p
            while pk <= n_max:
                lam[pk] = logp
                pk *= p
    return lam


def zeros_up_to(gmax):
    zs, k = [], 1
    while True:
        z = mp.zetazero(k).imag
        if z > gmax:
            return zs
        zs.append(z)
        k += 1


def zero_count_error(t):
    """Platt-Trudgian (2015): |N(t) - N0(t)| <= 0.112 log t + 0.278 log log t + 2.510 + 0.2/t, t >= e."""
    return 0.112 * mp.log(t) + 0.278 * mp.log(mp.log(t)) + 2.510 + 0.2 / t


def N0(t):
    return t / (2 * mp.pi) * mp.log(t / (2 * mp.pi * mp.e)) + mp.mpf(7) / 8


def zero_tail_bound(c, t0):
    """Bound sum over |gamma| > t0 of |h(gamma)| using unit-interval zero counts."""
    total, t = mp.mpf(0), t0
    while True:
        count = N0(t + 1) - N0(t) + 2 * zero_count_error(t + 1)
        hmax = h(t, c) if t >= c else mp.mpf(2)   # h decreasing for t > c
        term = 2 * count * hmax                   # factor 2: +gamma and -gamma
        total += term
        if t > c and term < mp.mpf(10) ** (-mp.mp.dps):
            return total
        t += 1


def prime_tail_bound(c, n_cut):
    """2 * sum_{n > n_cut} Lambda(n)/sqrt(n) |g(log n)| <= 2*(f(n_cut) + int_{n_cut}^inf f), Lambda(n) <= log n."""
    f = lambda x: mp.log(x) / mp.sqrt(x) * T_WIDTH / mp.sqrt(mp.pi) * mp.exp(-(T_WIDTH * mp.log(x)) ** 2 / 4)
    integral = mp.quad(lambda u: u * mp.exp(u / 2) * T_WIDTH / mp.sqrt(mp.pi) * mp.exp(-(T_WIDTH * u) ** 2 / 4),
                       [mp.log(n_cut), mp.inf])
    return 2 * (f(mp.mpf(n_cut)) + integral)


def sides(c, zeros, lam):
    zero_side = sum(2 * h(gm, c) for gm in zeros)
    pole = h(mp.mpc(0, 0.5), c) + h(mp.mpc(0, -0.5), c)
    arch_int, arch_err = mp.quad(lambda r: h(r, c) * mp.re(mp.digamma(mp.mpf(1) / 4 + 1j * r / 2)),
                                 [-mp.inf, -c - 10 * T_WIDTH, -c, 0, c, c + 10 * T_WIDTH, mp.inf], error=True)
    prime_sum = sum(lam[n] / mp.sqrt(n) * g(mp.log(n), c) for n in range(2, len(lam)) if lam[n] != 0)
    rhs = mp.re(pole) - g(0, c) * mp.log(mp.pi) + arch_int / (2 * mp.pi) - 2 * prime_sum
    return zero_side, rhs, arch_err / (2 * mp.pi)


def main():
    print("=" * 80)
    print(" ROUND 9 / ATTACK XXXVII (REVISED): WEIL EXPLICIT-FORMULA BALANCE")
    print("=" * 80)
    zeros = zeros_up_to(GAMMA_MAX)
    lam = von_mangoldt_table(PRIME_CUTOFF)
    print(f"Zeros used: {len(zeros)} (0 < gamma <= {GAMMA_MAX}); prime powers n <= {PRIME_CUTOFF}; "
          f"T = {T_WIDTH}; working precision {mp.mp.dps} digits")

    failures = 0
    print("\n[1] Balance check (gates exit code)")
    print(f"{'c':>6} {'zero side':>24} {'|LHS - RHS|':>12} {'error budget':>12}  result")
    for c in CENTRES:
        lhs, rhs, quad_err = sides(c, zeros, lam)
        budget = zero_tail_bound(c, GAMMA_MAX) + prime_tail_bound(c, PRIME_CUTOFF) \
            + quad_err + mp.mpf(10) ** (-(mp.mp.dps - 5))
        resid = abs(lhs - rhs)
        ok = resid <= budget
        failures += 0 if ok else 1
        print(f"{mp.nstr(c, 4):>6} {mp.nstr(lhs, 20):>24} {mp.nstr(resid, 3):>12} {mp.nstr(budget, 3):>12}  "
              f"{'PASS' if ok else 'FAIL'}")

    print("\n[2] Sensitivity: shift the first zero ordinate by 1e-6 (diagnostic, c = 0)")
    shifted = [zeros[0] + mp.mpf('1e-6')] + zeros[1:]
    lhs_s, rhs_s, _ = sides(mp.mpf(0), shifted, lam)
    print(f"    |LHS - RHS| with shifted zero = {mp.nstr(abs(lhs_s - rhs_s), 4)}  "
          f"(expected ~ |2 h'(gamma_1)| * 1e-6)")

    print("\n[3] Hypothetical off-line quartet 1/2 +/- 0.1 + i*gamma_1 (diagnostic, c = 0)")
    g1, delta = zeros[0], mp.mpf('0.1')
    quartet = mp.re(2 * (h(mp.mpc(g1, delta), 0) + h(mp.mpc(g1, -delta), 0)))
    print(f"    zero-side contribution of the quartet = {mp.nstr(quartet, 12)} (finite; real part used)")
    print(f"    contribution of the on-line pair      = {mp.nstr(2 * h(g1, 0), 12)}")
    print("    The formula assigns a finite value to off-line zeros; it cannot exclude them.")
    print("    Balance holds for the TRUE zero multiset whatever it is -> not an RH criterion (T4).")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} balance check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: explicit formula balances within error budget for all test functions.")
    print(" RH VERDICT FOR ATTACK XXXVII: REDUCED / CIRCULAR (identity holds unconditionally).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
