#!/usr/bin/env python3
r"""
================================================================================
R1 EXTENSIONS: zero-free region (B3), horizon theorem (B4), near-Robin for all n (B1)
================================================================================

Builds on robin_ca_height_cert.py (R1) and robin_ca_height_crosscheck.py (independent
derivation). Both use, for zeros with |gamma| > T, only beta < 1. Here that tail is replaced by
the classical zero-free region of Mossinghoff-Trudgian-Yang (Res. Number Theory 10 (2024) 11,
arXiv:2212.06867, checked 2026-11-13): no zeros with beta >= 1 - 1/(5.558691 log|t|), |t| >= 2.
Hence x^{beta-1} <= exp(-log x/(R log|gamma|)) for every zero, and the tail term becomes
    2 g(x) * 2 * sum_{gamma>T} exp(-log x/(R log gamma))/gamma^2,
bounded by partial summation against N(T) (see zfr_high_tail in robin_tfree_independent_audit.py
and the independently coded zfr_tail in robin_ca_height_crosscheck.py). The new tail is pointwise
<= the old one, so every box already certified stays certified; the covers below start at the
old walls.

[B3] New unconditional wall X_HI (T = 3e12, the verified height): main and cross-check.
[B4] Horizon table: IF RH were verified to height T, the same method gives RI for all CA numbers
     with x1 <= X0(T). Rows with T > 3.000175e12 are CONDITIONAL and not results. The check
     X0(T) <= B(T) (Buthe range: 4.92 sqrt(x/log x) <= T) is enforced.
[B1] Near-Robin for all n (unconditional): sup over CA numbers beyond the wall of the bound,
     in the forms G(n) < 1 + eps* and G(n) < exp(c/log log n), compared with Axler 2023
     Thm 1.3: sigma(n)/n < e^gamma log log n (1 + 0.0094243/(log log n)^3), n not in A.

Controls (exit 1 on failure): the zero-free tail is <= the trivial tail; with R -> infinity it
reproduces the trivial tail to within the shell discretisation (validates the implementation);
main and cross-check tails agree to 5%; walls agree to a factor 2.
================================================================================
"""

import os
import sys

import mpmath
from mpmath import iv, mp

sys.path.insert(0, os.path.dirname(__file__))
import robin_tfree_independent_audit as A  # noqa: E402
import robin_ca_height_cert as R  # noqa: E402
import robin_ca_height_crosscheck as X  # noqa: E402

iv.dps = 60
mp.dps = 60

T0 = 3 * 10**12
W_MAIN = mpmath.mpf("5.75899e22")    # wall of robin_ca_height_cert.py (cover from 2e8, ratio 1.01)
W_CROSS = mpmath.mpf("5.81658e22")   # wall of robin_ca_height_crosscheck.py (cover from 2e8)
BUTHE_B0 = mpmath.mpf("2.169e25")

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def cover(Ufun, start, ratio="1.01", stop=None):
    """Advance boxes [a, a*ratio] from start while Ufun(a, b) < 0. Returns the wall."""
    a = mpmath.mpf(start)
    r = mpmath.mpf(ratio)
    n = 0
    while stop is None or a < stop:
        b = a * r
        if Ufun(a, b) >= 0:
            return a, n
        n += 1
        a = b
    return a, n


def buthe_B(T):
    """Largest x with 4.92 sqrt(x/log x) <= T."""
    lo_, hi_ = mpmath.mpf(10) ** 10, mpmath.mpf(10) ** 40
    for _ in range(300):
        m = mpmath.sqrt(lo_ * hi_)
        if 4.92 * mpmath.sqrt(m / mpmath.log(m)) <= T:
            lo_ = m
        else:
            hi_ = m
    return lo_


def trivial_tail_main(x):
    L = iv.log(A.I(x))
    g_hi = 1 / L + 1 / L**2 + (1 / L + 3 / L**2 + 4 / L**3) / A.I(T0)
    return g_hi * A.SHIGH


def main():
    print("=" * 80)
    print(" R1 extensions: zero-free region, horizon, near-Robin for all n")
    print("=" * 80)

    print("\n[Z] Tail implementation controls")
    zm = A.zfr_high_tail(T0)
    zx = X.zfr_tail(T0)
    znoR = A.zfr_high_tail(T0, R=A.I("1e30"))
    for x in (mpmath.mpf("1e22"), mpmath.mpf("1e25")):
        tm, tx, tt, tn = A.up(zm(A.I(x))), X.hi(zx(X.V(x))), A.up(trivial_tail_main(x)), A.up(znoR(A.I(x)))
        print(f"    x = {mpmath.nstr(x, 3)}: trivial {mpmath.nstr(tt, 5)}  zfr(main) {mpmath.nstr(tm, 5)}  "
              f"zfr(cross) {mpmath.nstr(tx, 5)}  R->inf {mpmath.nstr(tn, 5)}")
        check(tm <= tt and tx <= tt * mpmath.mpf("1.001"), "zero-free tail <= trivial tail")
        check(0.99 <= tn / tt <= 1.10, f"R -> infinity reproduces trivial tail (ratio {mpmath.nstr(tn / tt, 5)})")
        check(abs(tm / tx - 1) < 0.05, f"main and cross-check tails agree (ratio {mpmath.nstr(tm / tx, 5)})")

    print("\n[B3] New unconditional wall with the MTY zero-free region (T = 3e12)")
    A.HIGH_TAIL = zm
    X.TAIL = zx
    wm, nm = cover(R.U_box, W_MAIN)
    wx, nx = cover(X.U_box, W_CROSS)
    print(f"    main:        wall {mpmath.nstr(W_MAIN, 6)} -> {mpmath.nstr(wm, 6)}  (+{nm} boxes)")
    print(f"    cross-check: wall {mpmath.nstr(W_CROSS, 6)} -> {mpmath.nstr(wx, 6)}  (+{nx} boxes)")
    check(wm > W_MAIN and wx > W_CROSS, "both walls move outward")
    check(wm / 2 <= wx <= 2 * wm, "walls agree within a factor 2")
    check(wm < BUTHE_B0, "new wall inside Buthe range B(3e12)")
    X_HI = min(wm, wx)
    t_new, E_new = A.tstar_at(int(X_HI))
    digits = X_HI * (1 - mpmath.mpf("1e-9")) / mpmath.log(10)
    print(f"    => RI for all CA with x1 <= {mpmath.nstr(X_HI, 6)}: all 5040 < n <= 10^({mpmath.nstr(digits, 4)})")
    print(f"    => t-free at that pivot: t* = {t_new}  (E_core = {mpmath.nstr(A.up(E_new), 6)}; "
          f"log zeta({t_new}) >= {mpmath.nstr(A.lo(A.log_zeta_lower(t_new)), 6)})")

    print("\n[B1] Near-Robin for every n > 5040 (unconditional, T = 3e12, zero-free region on)")
    eps_sup, c_sup = mpmath.mpf(0), mpmath.mpf(0)
    a = wm
    while a < BUTHE_B0:
        b = min(a * mpmath.mpf("1.05"), BUTHE_B0)
        u = R.U_box(a, b)
        eps_sup = max(eps_sup, u)
        c_sup = max(c_sup, max(u, 0) * mpmath.log(b))
        a = b
    pB = A.up(R.positive_part(BUTHE_B0))      # beyond B: drop S2, D >= 0; positive part and its L-multiple decrease
    eps_sup = max(eps_sup, pB)
    c_sup = max(c_sup, pB * mpmath.log(BUTHE_B0))
    c_fin = c_sup * mpmath.mpf("1.0015")      # 1/log x1 <= (1 + 0.07/log x1)/log log N, and N <= n <= N' conversion
    cross = mpmath.sqrt(mpmath.mpf("0.0094243") / c_fin)
    print(f"    sup log G over all CA numbers:            eps* <= {mpmath.nstr(eps_sup, 5)}")
    print(f"    sup (log G) * log x1:                      c    <= {mpmath.nstr(c_fin, 5)}")
    print(f"    => for all n > 5040: sigma(n) < e^gamma n loglog n * exp(min({mpmath.nstr(eps_sup, 3)}, {mpmath.nstr(c_fin, 3)}/loglog n))")
    print(f"    Axler 2023 Thm 1.3 is 1 + 0.0094243/(loglog n)^3; ours is sharper while loglog n < {mpmath.nstr(cross, 4)}")
    print(f"    (Axler's uniform value just above our RI range, loglog n ~ 50.3: {mpmath.nstr(mpmath.mpf('0.0094243') / mpmath.mpf('50.3') ** 3, 3)})")
    check(eps_sup > 0, "near-Robin bound is positive beyond the wall (sanity: RI not claimed there)")
    check(eps_sup < mpmath.mpf("1e-11"), "near-Robin bound eps* < 1e-11")

    print("\n[B4] Horizon table: RH verified to height T  =>  RI for CA x1 <= X0(T)")
    print("     (rows with T > 3.000175e12 are CONDITIONAL on a verification that does not exist)")
    prev = wm
    rows = [(T0, wm)]
    for T in (10**13, 3 * 10**13, 10**14, 10**15):
        A.HIGH_TAIL = A.zfr_high_tail(T)
        w, _ = cover(R.U_box, prev, ratio="1.02")
        BT = buthe_B(T)
        check(w < BT, f"T = {T:.0e}: wall {mpmath.nstr(w, 4)} inside Buthe range B(T) = {mpmath.nstr(BT, 4)}")
        rows.append((T, w))
        prev = w
    for T, w in rows:
        A.HIGH_TAIL = A.zfr_high_tail(T)
        t, _ = A.tstar_at(int(w))
        fit = w / (mpmath.mpf(T) / mpmath.log(T)) ** 2
        tag = "verified" if T <= 3000175332800 else "CONDITIONAL"
        print(f"    T = {T:.1e} [{tag:>11}]: X0 = {mpmath.nstr(w, 5)}  n <= 10^({mpmath.nstr(w / mpmath.log(10), 4)})  "
              f"t* = {t}  X0/(T/log T)^2 = {mpmath.nstr(fit, 4)}")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: extensions certified (PROVED-INFORMAL candidates; horizon rows beyond 3e12 conditional).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
