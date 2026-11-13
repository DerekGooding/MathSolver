#!/usr/bin/env python3
r"""
================================================================================
B2: NICOLAS' PRIMORIAL INEQUALITY FROM PARTIAL RH, TO AN EXPLICIT HEIGHT
================================================================================

Nicolas (1983): RH holds iff N_k/phi(N_k) > e^gamma log log N_k for every primorial
N_k = p_k#. With x = p_k, log N_k = theta(x), so the inequality is
    P(x) := sum_{p<=x} -log(1-1/p) - gamma - log log theta(x) > 0,
the same primorial bracket bounded ABOVE in robin_tfree_independent_audit.py; here it is
bounded BELOW. From the exact identity (Mertens (4.20) + gamma = B_1 + sum_p h(p)):
    P(x) = f(Delta, L) + K(x) - J(x) - sum_{p>x} h(p),
with f >= 0 (minimum 0 at Delta = 0), K = int_x^oo (psi - theta) w >= int_x^oo theta(sqrt t) w,
h(p) = -log(1-1/p) - 1/p <= 1/p^2, so sum_{p>x} h(p) <= 1/(x-1). Lower bound:
    P(x) >= (1 - eps0(x)) [E1_lo(L/2)/2 + x^{-1/2}/L] - |J|_ub(x) - 1/(x-1),
    theta(sqrt t) >= (1 - eps0(x)) sqrt t for t >= x  (Buthe Thm 2 / M-P Lemma 6),
|J|_ub as in the t-free audit (RH to 3e12 for low zeros; zero-free region for high zeros).

CERTIFICATE.
  [N1] exact: P(p) > 0 for EVERY prime p <= 1e8 (sieve, cumulative sums);
  [N2] analytic: boxes [a, 1.01a] from 4e5: P(x) >= K_lo(b) - |J|_ub(a) - 1/(a-1) > 0 (K_lo and
       |J|_ub non-increasing), up to the wall where the high-zero tail wins;
  [N3] controls: the analytic lower bound is <= the exact P at sample primes <= 1e8 and within
       a factor 2 (not vacuous); the overlap [4e5, 1e8] is covered by both.
p = 2 (k = 1) holds trivially: log log 2 < 0. STATUS: PROVED-INFORMAL candidate. A published verification range for Nicolas' inequality was
NOT identified (search 2026-11-13), so no record is claimed.
================================================================================
"""

import math
import os
import sys

import numpy as np
import mpmath
from mpmath import iv, mp

sys.path.insert(0, os.path.dirname(__file__))
import robin_tfree_independent_audit as A  # noqa: E402

iv.dps = 50
EXACT_MAX = 10**8
START = mpmath.mpf(400000)
T0 = 3 * 10**12

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


I, up, lo = A.I, A.up, A.lo


def K_lower(xv):
    x = I(xv)
    L = iv.log(x)
    eps0 = A.ivmax(iv.log(iv.sqrt(x)) ** 2 / (8 * iv.pi * x ** I(0.25)), A.DUSART)
    return (1 - eps0) * (A.e1_lower(L / 2) / 2 + x ** I(-0.5) / L)


def J_upper(xv):
    p = A.pieces(xv)
    return p["osc low zeros (beta=1/2)"] + p["osc high zeros (|gamma|>T0)"] + p["explicit-formula constants"]


def P_lower_box(a, b):
    return lo(K_lower(b)) - up(J_upper(a)) - 1 / (a - 1)


def exact_all_primes():
    """Return (min over primes p <= EXACT_MAX of P(p) * sqrt(p) log p, dict of sample P values)."""
    base = A.small_primes(math.isqrt(EXACT_MAX) + 1)
    carry_m, carry_t = 0.0, 0.0
    worst = float("inf")
    samples = {}
    marks = [10**6, 10**7, 9 * 10**7]
    eg = float(mp.euler)
    lo_, SEG = 2, 10**7
    while lo_ < EXACT_MAX:
        hi_ = min(lo_ + SEG, EXACT_MAX + 1)
        seg = np.ones(hi_ - lo_, dtype=bool)
        for p in base:
            if p * p >= hi_:
                break
            start = max(p * p, ((lo_ + p - 1) // p) * p)
            seg[start - lo_::p] = False
        if lo_ == 2:
            seg[:0] = False
        ps = (np.nonzero(seg)[0] + lo_).astype(np.float64)
        M = carry_m + np.cumsum(-np.log1p(-1.0 / ps))
        th = carry_t + np.cumsum(np.log(ps))
        ok = th > 1.0  # log log theta defined from p = 3 on (theta(2) < 1; k = 1 holds trivially)
        P = M - eg - np.log(np.log(np.where(ok, th, np.e)))
        norm = P[ok] * np.sqrt(ps[ok]) * np.log(ps[ok])
        worst = min(worst, float(norm.min()))
        for mk in list(marks):
            if mk <= ps[-1]:
                k = int(np.searchsorted(ps, mk))
                samples[int(ps[k])] = float(P[k])
                marks.remove(mk)
        carry_m, carry_t = float(M[-1]), float(th[-1])
        lo_ = hi_
    return worst, samples


def main():
    print("=" * 80)
    print(" B2: Nicolas' inequality N_k/phi(N_k) > e^gamma log log N_k")
    print("=" * 80)

    print(f"\n[N1] exact check at every prime 3 <= p <= {EXACT_MAX:.0e}")
    worst, samples = exact_all_primes()
    print(f"    min over primes of P(p) * sqrt(p) log p = {worst:.4f}")
    check(worst > 0.1, "P(p) > 0 at every prime (normalised minimum well above float error)")

    print("\n[N3] analytic lower bound vs exact (pointwise, same x)")
    for p, Pex in sorted(samples.items()):
        lb = float(P_lower_box(mpmath.mpf(p), mpmath.mpf(p)))
        check(0 < lb <= Pex, f"p = {p}: lower bound {lb:.4e} <= exact {Pex:.4e} (ratio {lb / Pex:.3f})")
        check(lb / Pex > 0.5, f"p = {p}: bound not vacuous")

    for label, tail in (("beta < 1 only", None), ("MTY zero-free region", A.zfr_high_tail(T0))):
        A.HIGH_TAIL = tail
        print(f"\n[N2] analytic box cover from 4e5 ({label})")
        a = START
        n = 0
        while True:
            b = a * mpmath.mpf("1.01")
            if P_lower_box(a, b) <= 0:
                break
            n += 1
            a = b
        print(f"    certified {n} boxes; wall at p_k ~ {mpmath.nstr(a, 6)}")
        check(a > 10**20, "analytic range reaches beyond 1e20")
        check(a < A.B, "wall inside Buthe range")
        if tail is not None:
            wall = a
    A.HIGH_TAIL = None

    print("\n[Consequence]")
    print(f"    Nicolas' inequality holds for every primorial N_k with p_k <= {mpmath.nstr(wall, 5)},")
    print(f"    i.e. for all N_k <= exp(theta({mpmath.nstr(wall, 4)})) ~ 10^({mpmath.nstr(wall / mpmath.log(10), 4)}).")
    print("    Published verification range: not identified; no record claimed.")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: Nicolas' inequality certified to the stated height (PROVED-INFORMAL candidate).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
