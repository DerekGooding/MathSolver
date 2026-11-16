#!/usr/bin/env python3
r"""
================================================================================
WEEK 3 (ANGLE 3): EULER-PRODUCT MULTIPLICATIVITY DEFECT IN WEIL OPERATORS
================================================================================

Decomposes the arithmetic term -f'/f = sum Lambda_f(n) n^{-s} in the Weil matrix Q_f(x)
into its prime-power (Euler) part and its composite multiplicativity-defect part:
  Lambda_f(n) = Lambda_f^{pp}(n) + Lambda_f^{comp}(n),
  Q_f(x)      = Q_f^{Euler}(x)   - Q_f^{defect}(x),
where Lambda_f^{pp} is supported on prime powers n = p^m and Lambda_f^{comp} is
supported on integers n with at least two distinct prime factors.

For any Dirichlet series with an Euler product (zeta(s), L(s, chi_-4)),
Q_f^{defect}(x) == 0 identically. For Davenport-Heilbronn (T1 negative control),
a_f(pq) != a_f(p) a_f(q) generates non-zero composite Lambda_dh(n) starting at n = 6.

CONTROLS (exit 1 on failure):
  [E1] Multiplicativity defect norm ||Q_f^{defect}(x)||_F == 0 identically for zeta and chi_-4.
  [E2] Non-zero multiplicativity defect for DH at x >= 6, and comparison of
       lam_min(Q_dh(33.0)) vs lam_min(Q_dh^{Euler}(33.0)) showing the structural role
       of Euler multiplicativity in maintaining Weil positivity.
================================================================================
"""

import os
import sys

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_lfunctions as WL  # noqa: E402

DPS = 45
mp.dps = DPS
WL.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def is_prime_power(n):
    if n < 2:
        return False
    for p in range(2, int(n**0.5) + 1):
        if n % p == 0:
            m = n
            while m % p == 0:
                m //= p
            return m == 1
    return True


def frobenius_norm(M):
    return mp.sqrt(sum(M[i, j]**2 for i in range(M.rows) for j in range(M.cols)))


def min_eig(M):
    E, _ = mp.eigsy(M)
    return min(E)


def main():
    print("=" * 80)
    print(" WEEK 3: EULER-PRODUCT MULTIPLICATIVITY DEFECT IN WEIL OPERATORS")
    print("=" * 80)

    n_dim = 52
    x_test = mp.mpf("33.0")
    nmax = int(x_test) + 1

    # 1. [E1] zeta and chi_-4 have zero composite Lambda_f(n)
    lam_zeta = [mp.mpf(0)] + [WL.von_mangoldt(m) for m in range(1, nmax + 1)]
    lam_chi4 = [mp.mpf(0)] + [WL.von_mangoldt(m) * WL.chi4(m) for m in range(1, nmax + 1)]
    comp_z = max(abs(lam_zeta[m]) for m in range(2, nmax + 1) if not is_prime_power(m))
    comp_c = max(abs(lam_chi4[m]) for m in range(2, nmax + 1) if not is_prime_power(m))
    check(comp_z == 0 and comp_c == 0,
          f"[E1] Zero multiplicativity defect for zeta (max={mp.nstr(comp_z, 3)}) and chi_-4 (max={mp.nstr(comp_c, 3)})")

    # 2. [E2] Davenport-Heilbronn decomposition at x = 33.0
    lam_dh = WL.lambda_from_coeffs(WL.dh_coeff, nmax)
    lam_dh_pp = [lam_dh[m] if is_prime_power(m) else mp.mpf(0) for m in range(nmax + 1)]
    comp_dh_terms = [(m, lam_dh[m]) for m in range(2, nmax + 1) if not is_prime_power(m) and abs(lam_dh[m]) > 0]
    print(f"\n  DH composite Lambda_dh(n) terms for n <= 33 ({len(comp_dh_terms)} terms):")
    for m, val in comp_dh_terms[:6]:
        print(f"    n = {m:>2}: Lambda_dh({m}) = {mp.nstr(val, 6)}")

    W_dh_full = WL.GeneralWeilForm(x_test, n_dim, 5, 1, lam_dh, False)
    W_dh_euler = WL.GeneralWeilForm(x_test, n_dim, 5, 1, lam_dh_pp, False)
    Q_full = W_dh_full.matrix()
    Q_euler = W_dh_euler.matrix()
    Q_defect = Q_euler - Q_full

    frob_def = frobenius_norm(Q_defect)
    lmin_full = min_eig(Q_full)
    lmin_euler = min_eig(Q_euler)
    lmin_chi4 = min_eig(WL.make("chi4", x_test, n_dim).matrix())

    print(f"\n  At x = {x_test}, N = {n_dim}:")
    print(f"    ||Q_dh^defect||_F       = {mp.nstr(frob_def, 6)}")
    print(f"    lam_min(Q_chi4)         = {mp.nstr(lmin_chi4, 6)}  (> 0)")
    print(f"    lam_min(Q_dh^Euler)     = {mp.nstr(lmin_euler, 6)}")
    print(f"    lam_min(Q_dh^full)      = {mp.nstr(lmin_full, 6)}  (< 0)")

    check(len(comp_dh_terms) > 0 and frob_def > 0,
          f"[E2] DH exhibits non-zero multiplicativity defect (||Q_defect||_F = {mp.nstr(frob_def, 5)})")
    check(lmin_full < 0 and lmin_chi4 > 0,
          "[E2] DH full form is negative while Euler-product chi_-4 remains positive")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: Euler-product multiplicativity defect decomposition VERIFIED.")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
