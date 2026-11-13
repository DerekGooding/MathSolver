#!/usr/bin/env python3
r"""
================================================================================
R1 CONTROL IN THE WORKING REGIME: exact CA numbers at x1 ~ 1e9 and 1e10
================================================================================

robin_ca_height_cert.py certifies log G(N_eps) <= U < 0 for x1(eps) in [1e13, 1.435e22].
Its own exact-value controls stop at x1 ~ 1e7, where U is still positive, so the full
inequality "exact <= U < 0" was never tested where it is used. This script tests it at
x1 ~ 1e9 and 1e10 (U < 0 there), using a segmented sieve, and checks every piece:

    exact (P) <= P-bound,  exact -(S) >= S2_lb,  exact (D) >= D_lb,
    exact log G <= U < 0.

Exact values are computed in float64 with pairwise/fsum summation; the absolute summation
error (~1e-13) is far below the gaps tested (~1e-7), and the script checks that.

Exit status 1 if any check fails. Set ROBIN_CONTROL_MAX=1e11 to extend (slow).
================================================================================
"""

import math
import os
import sys
import time

import numpy as np
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import robin_ca_height_cert as R  # noqa: E402
import robin_tfree_independent_audit as A  # noqa: E402

TARGETS = [10**8, 10**9, 10**10]
extra = os.environ.get("ROBIN_CONTROL_MAX")
if extra:
    TARGETS.append(int(float(extra)))
NMAX = max(TARGETS) + 10**6
Q0 = 300000                       # every prime with exponent >= 2 lies below sqrt(2 * NMAX) < Q0
SEG = 10**7

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def sieve_sums():
    """For each target t: (p, M(p), theta(p), S2all(p)) at the first prime p >= t, where
    M = sum -log(1-1/q), theta = sum log q, S2all = sum log(1-q^-2) over primes q <= p."""
    base = [int(p) for p in A.small_primes(math.isqrt(NMAX) + 1)]
    acc = {"M": [], "th": [], "s2": []}
    out = {}
    pending = sorted(TARGETS)
    lo = 2
    while pending and lo < NMAX:
        hi = min(lo + SEG, NMAX)
        seg = np.ones(hi - lo, dtype=bool)
        for p in base:
            pp = p * p
            if pp >= hi:
                break
            start = max(pp, ((lo + p - 1) // p) * p)
            seg[start - lo::p] = False
        ps = (np.nonzero(seg)[0] + lo).astype(np.float64)
        while pending and len(ps) and ps[-1] >= pending[0]:
            t = pending.pop(0)
            k = int(np.searchsorted(ps, t))
            head = ps[: k + 1]
            M = math.fsum(acc["M"] + [float(np.sum(-np.log1p(-1.0 / head)))])
            th = math.fsum(acc["th"] + [float(np.sum(np.log(head)))])
            s2 = math.fsum(acc["s2"] + [float(np.sum(np.log1p(-(head ** -2))))])
            out[t] = (int(head[-1]), M, th, s2)
        acc["M"].append(float(np.sum(-np.log1p(-1.0 / ps))))
        acc["th"].append(float(np.sum(np.log(ps))))
        acc["s2"].append(float(np.sum(np.log1p(-(ps ** -2)))))
        lo = hi
    return out


def layer_correction(p):
    """For the CA number with eps = F(p,1): sum over primes q with a_q >= 2 of
    [log(1-q^{-a-1}) - log(1-q^{-2})] and of (a_q - 1) log q."""
    eps = math.log1p(1.0 / p) / math.log(p)
    corr_s, corr_n = [], []
    for q in A.small_primes(Q0):
        lq = math.log(q)
        k = 1
        while math.log1p(1.0 / sum(q ** j for j in range(1, k + 2))) / lq >= eps:
            k += 1
        if k >= 2:
            corr_s.append(math.log1p(-(q ** -(k + 1.0))) - math.log1p(-(q ** -2.0)))
            corr_n.append((k - 1) * lq)
    return math.fsum(corr_s), math.fsum(corr_n)


def main():
    print("=" * 80)
    print(" R1 control: exact CA numbers vs the certified bound, where U < 0")
    print("=" * 80)
    t0 = time.time()
    data = sieve_sums()
    print(f"  sieve to {NMAX:.2e} done in {time.time() - t0:.1f} s")
    eg = float(mp.euler)
    for t in sorted(data):
        p, M, th, s2all = data[t]
        cs, cn = layer_correction(p)
        llth = math.log(math.log(th))
        P = M - eg - llth
        S = s2all + cs
        D = math.log(math.log(th + cn)) - llth
        G = P + S - D
        x2lo, x2hi = R.x2_of_x1(p)
        Pb = float(A.up(R.positive_part(p)))
        S2b = float(A.lo(R.s2_lower(p, x2hi)))
        Db = float(A.lo(R.d_lower(p, x2lo)))
        U = Pb - S2b - Db
        norm = math.sqrt(p) * math.log(p)
        print(f"\n  x1 = {p}  (values times sqrt(x1) log x1)")
        print(f"    (P)   exact {P * norm:+.5f}   upper bound {Pb * norm:+.5f}")
        print(f"    -(S)  exact {-S * norm:+.5f}   lower bound {S2b * norm:+.5f}")
        print(f"    (D)   exact {D * norm:+.5f}   lower bound {Db * norm:+.5f}")
        print(f"    logG  exact {G * norm:+.5f}   U           {U * norm:+.5f}")
        gap = min(Pb - P, -S - S2b, D - Db)
        check(gap > 0, f"x1 = {p}: every piece on the correct side (min gap {gap:.2e})")
        check(gap > 1e-11, f"x1 = {p}: min gap exceeds float summation error (~1e-13)")
        if p >= 10**9:
            check(G <= U < 0, f"x1 = {p}: exact log G = {G:.4e} <= U = {U:.4e} < 0 (working regime)")
    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: R1 bound valid against exact CA numbers in the regime where U < 0.")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
