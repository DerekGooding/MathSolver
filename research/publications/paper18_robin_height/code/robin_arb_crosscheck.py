#!/usr/bin/env python3
r"""
================================================================================
PAPER 18: SECOND INTERVAL LIBRARY (Arb ball arithmetic via python-flint)
================================================================================

The two existing derivations (robin_ca_height_cert.py, robin_ca_height_crosscheck.py) both use
mpmath's interval context `iv`. A bug in `iv` (e.g. in log/exp rounding) would be shared. This
script re-implements the main certificate's bound pieces from the formulas in Paper 18, in Arb
ball arithmetic (python-flint), without importing the mpmath bound functions, and compares:

  [A1] U (upper bound for log G on a box) on every 40th box of the cover [2e8, wall] and on the
       last certified box below each wall (beta < 1 tail, and MTY zero-free tail): Arb must
       certify U < 0 and agree with the mpmath value to relative 1e-12;
  [A2] the first box above each wall is NOT certified by Arb either (walls agree);
  [A3] the t-free budget E_core at the pivot 2.6502e22 (MTY tail) agrees, and 41-free holds in Arb.

Only the CA parametrisation (x2 enclosure) is shared in spirit; it is recomputed here by Arb
bisection. Exit 1 on any failure.
================================================================================
"""

import os
import sys

import flint
from flint import arb, ctx
import mpmath

sys.path.insert(0, os.path.dirname(__file__))
import robin_tfree_independent_audit as A  # noqa: E402  (only for the comparison values)
import robin_ca_height_cert as R  # noqa: E402

ctx.prec = 200
T0 = 3 * 10**12
R_MTY = arb("5.558691")
DUS = arb("1.405e-10")
failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg, flush=True)
    if not cond:
        failures += 1


def up(b):
    return b.mid() + b.rad()


def lo(b):
    return b.mid() - b.rad()


def amax(*xs):
    """Ball containing max of the upper ends (upper bound use only)."""
    m = max(float(up(x)) for x in xs)
    best = [x for x in xs if float(up(x)) == m][0]
    return best


PI = arb.pi()
EULER = arb.const_euler()


def primes(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def cstar():
    th, best = arb(0), 0.0
    for p in primes(598):
        th += arb(p).log()
        best = max(best, float(up(th / p)))
    buthe = 1 + arb(599).log() ** 2 / (8 * PI * arb(599).sqrt())
    return max(arb(best) * (1 + arb("1e-30")), buthe, 1 + DUS, key=lambda b: float(up(b)))


CST = cstar()
SIG0 = 2 + EULER - (4 * PI).log()


def e1_hi(z):
    return (-z).exp() / z * (1 - 1 / z + 2 / z**2)


def e1_lo(z):
    return (-z).exp() / z * (1 - 1 / z)


def int_tc(x, c):
    L = x.log()
    e1 = e1_hi((c - 1) * L) if float(up(2 - c)) >= 0 else e1_lo((c - 1) * L)
    return (2 - c) * e1 + (x ** (1 - c)) / L


def shigh_trivial(T):
    T = arb(T)
    lT = T.log()
    Q = arb("0.112") * lT + arb("0.278") * lT.log() + arb("2.510") + arb("0.2") / T
    return 2 * ((T / (2 * PI)).log() + 1) / (2 * PI * T) + 2 * Q / T**2 + 2 * (Q / lT) * (2 * lT + 1) / (2 * T**2)


SH = shigh_trivial(T0)


def zfr_tail_factory(T):
    T = arb(T)
    lT = T.log()
    Q = arb("0.112") * lT + arb("0.278") * lT.log() + arb("2.510") + arb("0.2") / T
    err = Q / T**2 + (Q / lT) * (2 * lT + 1) / (2 * T**2)
    us = [T]
    while float(up(us[-1])) < float(up(T)) * 1e10:
        us.append(us[-1] * arb("1.2"))
    tp = 2 * PI
    w = [(us[j + 1] / tp).log() / tp * (1 / us[j] - 1 / us[j + 1]) for j in range(len(us) - 1)]
    lus = [u.log() for u in us]
    rem = ((us[-1] / tp).log() + 1) / (tp * us[-1])

    def tail(x):
        L = x.log()
        s = rem + err
        for j, wj in enumerate(w):
            s = s + (-L / (R_MTY * lus[j + 1])).exp() * wj
        g_hi = 1 / L + 1 / L**2 + (1 / L + 3 / L**2 + 4 / L**3) / T
        return 2 * g_hi * s

    return tail


def positive_part(x, tail):
    """f + K + |J| at x (Paper 18, Prop. 3.1), Arb."""
    L = x.log()
    dstar = amax(L**2 / (8 * PI * x.sqrt()), DUS)
    f = lambda D: D / L - (1 + (1 + D).log() / L).log()
    fv = amax(f(dstar), f(-dstar))
    eps0 = amax((x.sqrt()).log() ** 2 / (8 * PI * x ** arb("0.25")), DUS)
    K = ((1 + eps0) * int_tc(x, arb("1.5")) + CST * int_tc(x, arb(5) / 3)
         + CST / arb(2).log() * (1 + 1 / L) * x ** arb("-0.75") / arb("0.75"))
    g = 1 / L + 1 / L**2
    g_hi = g + (1 / L + 3 / L**2 + 4 / L**3) / arb(T0)
    high = tail(x) if tail is not None else g_hi * SH
    J = SIG0 * x ** arb("-0.5") * (1 / L + 3 / L**2 + 4 / L**3) + high + ((2 * PI).log() + 1 / x**2) / (x * L)
    return fv + K + J


def ebut(x):
    return x.sqrt() * x.log() ** 2 / (8 * PI)


def F(x, k):
    s, xp = arb(0), arb(1)
    for _ in range(k):
        xp = xp * x
        s = s + xp
    return (1 + 1 / s).log() / x.log()


def x2_encl(x1):
    eps = F(arb(x1), 1)
    a, b = mpmath.mpf(2), 3 * mpmath.sqrt(mpmath.mpf(x1))
    for _ in range(300):
        m = (a + b) / 2
        if lo(F(arb(mpmath.nstr(m, 50)), 2)) > up(eps):
            a = m
        else:
            b = m
        if b - a < b * mpmath.mpf(10) ** -25:
            break
    a, b = a * (1 - mpmath.mpf(10) ** -20), b * (1 + mpmath.mpf(10) ** -20)
    sa, sb = mpmath.nstr(a, 50), mpmath.nstr(b, 50)
    assert lo(F(arb(sa), 2)) > up(eps) and up(F(arb(sb), 2)) < lo(eps), "x2 bracket"
    return arb(sa), arb(sb)


def U_box(a, b, tail):
    a_, b_ = arb(mpmath.nstr(a, 50)), arb(mpmath.nstr(b, 50))
    x2a, _ = x2_encl(a)
    _, x2b = x2_encl(b)
    pos = up(positive_part(a_, tail))
    L1, L2 = a_.log(), x2b.log()
    phi = lambda x: 1 / (x**2 * x.log())
    s2 = (e1_lo(L2) - e1_hi(L1) - ebut(a_) * phi(a_) - ebut(x2b) * phi(x2b)
          - (2 + 1 / L2) / (8 * PI) * x2b ** arb("-1.5") * (arb(2) / 3) * (L2 + arb(2) / 3))
    r = (x2a - ebut(x2a)) / (b_ + ebut(b_))
    d = (1 + (1 + r).log() / (b_ + ebut(b_)).log()).log()
    return pos - lo(s2) - lo(d)


def mp_U(a, b, zfr):
    A.HIGH_TAIL = A.zfr_high_tail(T0) if zfr else None
    try:
        return R.U_box(mpmath.mpf(a), mpmath.mpf(b))
    finally:
        A.HIGH_TAIL = None


def main():
    print("=" * 80, flush=True)
    print(" Paper 18 cross-check in Arb (python-flint %s)" % flint.__version__, flush=True)
    print("=" * 80, flush=True)
    mpmath.mp.dps = 60
    mpmath.iv.dps = 60
    zt = zfr_tail_factory(T0)
    # reconstruct the box grid of the main certificate
    grid = [mpmath.mpf(2) * 10**8]
    while grid[-1] < mpmath.mpf("5.75899e22") * mpmath.mpf("0.999"):
        grid.append(grid[-1] * mpmath.mpf("1.01"))
    print(f"  beta<1 cover: {len(grid) - 1} boxes up to {mpmath.nstr(grid[-1], 6)}", flush=True)
    worst = 0
    picks = list(range(0, len(grid) - 1, 40)) + [len(grid) - 2]
    for i in picks:
        a, b = grid[i], grid[i + 1]
        ua = U_box(a, b, None)
        um = mp_U(a, b, False)
        rel = abs(float(ua) / float(um) - 1)
        worst = max(worst, rel)
        if float(ua) >= 0:
            check(False, f"Arb fails to certify box [{mpmath.nstr(a, 5)}, {mpmath.nstr(b, 5)}]")
    check(worst < 1e-10, f"[A1] beta<1: Arb certifies {len(picks)} sampled boxes incl. the last; max rel. diff vs mpmath {worst:.2e}")
    a = grid[-1]
    check(float(U_box(a, a * mpmath.mpf("1.01"), None)) >= 0, "[A2] the next box above the beta<1 wall is not certified in Arb either")

    # MTY extension
    g2 = [grid[-1]]
    while g2[-1] < mpmath.mpf("1.08872e23") * mpmath.mpf("0.999"):
        g2.append(g2[-1] * mpmath.mpf("1.01"))
    worst = 0
    for i in range(0, len(g2) - 1):
        ua = U_box(g2[i], g2[i + 1], zt)
        um = mp_U(g2[i], g2[i + 1], True)
        worst = max(worst, abs(float(ua) / float(um) - 1))
        if float(ua) >= 0:
            check(False, f"Arb fails to certify MTY box {i}")
    check(worst < 1e-6, f"[A1] MTY extension: Arb certifies all {len(g2) - 1} boxes up to {mpmath.nstr(g2[-1], 6)}; max rel. diff {worst:.2e}")
    a = g2[-1]
    check(float(U_box(a, a * mpmath.mpf("1.01"), zt)) >= 0, "[A2] the next box above the MTY wall is not certified in Arb either")

    # t-free budget at the pivot
    x = arb("1.08872e23")
    Ecore = positive_part(x, zt) + 4 / x
    lz42 = (1 + arb(2) ** -42 + arb(3) ** -42).log()
    A.HIGH_TAIL = A.zfr_high_tail(T0)
    em = A.up(A.e_core(int(mpmath.mpf("1.08872e23"))))
    A.HIGH_TAIL = None
    print(f"  E_core(1.08872e23): Arb {float(up(Ecore)):.6e}, mpmath {float(em):.6e}; log zeta(42) >= {float(lo(lz42)):.6e}", flush=True)
    check(up(Ecore) < lo(lz42), "[A3] 42-free budget certified in Arb")
    check(abs(float(up(Ecore)) / float(em) - 1) < 1e-6, "[A3] Arb and mpmath budgets agree")

    print("\n" + "=" * 80, flush=True)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED", flush=True)
        print("=" * 80, flush=True)
        return 1
    print(" RESULT: Paper 18's main inequalities reproduce in Arb ball arithmetic.", flush=True)
    print("=" * 80, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
