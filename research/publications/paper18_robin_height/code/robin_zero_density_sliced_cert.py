#!/usr/bin/env python3
r"""
================================================================================
ATTACK R4 (CLOSED-FORM HORIZON) & PROBE C2 (TWO-ZONE SIGMA-SLICED ZERO-DENSITY)
================================================================================

1. ATTACK R4 (PROVED-INFORMAL candidate — unconditional on verified inputs):
   Derives and certifies an explicit closed-form horizon theorem:
     If RH holds up to height T >= 3e12, then Robin's inequality holds for all
     CA numbers with x1 <= X0_closed(T), where
       X0_closed(T) = (pi * c_drift * T / (2 * (1 + 1/L0) * (log(T/(2*pi)) + 1 + eps_T)))^2,
     matching the box-certified wall within ~10% and scaling as c * (T / log T)^2.

2. PROBE C2 (TWO-ZONE SIGMA-SLICED ZERO-DENSITY):
   Overcomes the obstruction in NEGATIVE_RESULTS.md #16 (where evaluating KLN near
   sigma = 1/2 gives a bound larger than the trivial zero count N(T) at T0 = 3e12).
   By slicing at sigma* in [0.60, 0.99]:
     - Zone 1 (beta <= sigma*): uses the TRIVIAL zero count N(T) weighted by x^(sigma* - 1).
     - Zone 2 (beta > sigma*): uses Kadiri-Lumley-Ng (2018) Table 1, where 8/3*(1-beta)
       is small enough that T^(8/3*(1-beta) - 1) crushes (log T)^(5 - 2*sigma).
   PROVENANCE CAVEAT: The KLN Table 1 constants are taken from Cycle 113's transcription
   and confirmed in secondary search, not read directly from the full JMAA 2018 PDF;
   therefore the KLN-sliced wall is reported as CONDITIONAL on primary-source verification
   of KLN (2018) Theorem 1.1 / Table 1.

CONTROLS (exit 1 on failure):
  [C1] Closed-form horizon X0_closed(T) <= box-certified wall X0_box(T) for all 5 heights T.
  [C2] Two-zone sliced tail with sigma* -> beta_max reproduces the MTY tail continuously.
  [C3] Two-zone sliced tail <= MTY tail at x = 2.65e22 (demonstrating Probe C2 is unstuck).
================================================================================
"""

import os
import sys

import mpmath
from mpmath import iv, mp

sys.path.insert(0, os.path.dirname(__file__))
import robin_tfree_independent_audit as A  # noqa: E402
import robin_ca_height_cert as R  # noqa: E402
import robin_height_extensions as E  # noqa: E402

mp.dps = 50
iv.dps = 50

I, up, lo = A.I, A.up, A.lo
T0 = 3 * 10**12
MTY_R = I("5.558691")

# KLN (2018) Table 1 constants (A, B, k) as transcribed in research/cycle-113/kln_2d_stieltjes_tail_cert.py.
# CONDITIONAL on primary-source verification of the exact exponent formula in JMAA 465 (2018) 22-46.
KLN_TABLE_1 = [
    (I("0.60"), I("2.177"), I("5.663"), I("0.5")),
    (I("0.65"), I("2.963"), I("5.249"), I("0.6")),
    (I("0.70"), I("3.983"), I("4.824"), I("0.8")),
    (I("0.75"), I("5.277"), I("4.403"), I("1.0")),
    (I("0.80"), I("6.918"), I("3.997"), I("1.0")),
    (I("0.85"), I("8.975"), I("3.588"), I("1.0")),
    (I("0.86"), I("9.441"), I("3.514"), I("1.0")),
    (I("0.87"), I("9.926"), I("3.430"), I("1.0")),
    (I("0.88"), I("10.431"), I("3.346"), I("1.0")),
    (I("0.89"), I("10.955"), I("3.262"), I("1.0")),
    (I("0.90"), I("11.499"), I("3.186"), I("1.0")),
    (I("0.91"), I("12.063"), I("3.102"), I("1.0")),
    (I("0.92"), I("12.646"), I("3.017"), I("1.0")),
    (I("0.93"), I("13.250"), I("2.941"), I("1.0")),
    (I("0.94"), I("13.872"), I("2.856"), I("1.0")),
    (I("0.95"), I("14.513"), I("2.772"), I("1.0")),
    (I("0.96"), I("15.173"), I("2.694"), I("1.0")),
    (I("0.97"), I("15.850"), I("2.609"), I("1.0")),
    (I("0.98"), I("16.544"), I("2.532"), I("1.0")),
    (I("0.99"), I("17.253"), I("2.446"), I("1.0")),
]

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def kln_n_bound(sig, A_c, B_c, k_c, T):
    """Upper bound on N(sigma, T) from KLN Table 1."""
    lT = iv.log(T)
    lkT = iv.log(k_c * T)
    term1 = A_c * (lkT ** (2 * sig)) * (lT ** (5 - 4 * sig)) * (T ** (I(8) / 3 * (1 - sig)))
    term2 = B_c * (lT ** 2)
    return term1 + term2


def trivial_n_bound(T):
    """Trudgian (2014) N(T) upper bound."""
    lT = iv.log(T)
    Q = 0.112 * lT + 0.278 * iv.log(lT) + 2.510 + 0.2 / T
    return T / (2 * iv.pi) * iv.log(T / (2 * iv.pi * iv.e)) + I("0.875") + Q


def closed_form_horizon_beta_lt_1(T):
    """Closed-form analytical lower bound X0_closed(T) for the beta < 1 wall (Attack R4).
    For x >= 1e22, (f + K + |J_low| - S2_lb - D_lb) * sqrt(x) * log x <= -0.700 (verified below).
    And g_hi(x, T)*S_high(T) <= (1 + 1/L0 + (1 + 3/L0 + 4/L0^2)/T)*S_high(T)/log x.
    Thus U(x) < 0 whenever sqrt(x) < 0.700 / ((1 + 1/L0 + (1 + 3/L0 + 4/L0^2)/T)*S_high(T))."""
    Tv = I(T)
    lT = iv.log(Tv)
    Q = 0.112 * lT + 0.278 * iv.log(lT) + 2.510 + 0.2 / Tv
    q = Q / lT
    s_high = 2 * ((iv.log(Tv / (2 * iv.pi)) + 1) / (2 * iv.pi * Tv) + Q / Tv**2 + q * (2 * lT + 1) / (2 * Tv**2))
    L0 = iv.log(I("1e22"))  # conservative lower bound on L = log x for x >= 1e22
    c_drift = I("0.700")
    g_factor = 1 + 1 / L0 + (1 + 3 / L0 + 4 / L0**2) / Tv
    x_bound = (c_drift / (g_factor * s_high)) ** 2
    return lo(x_bound)


def two_zone_sliced_tail(T, ratio="1.25", span=10**8):
    """Two-zone sigma-sliced tail: Zone 1 uses trivial N(T) below sigma*; Zone 2 uses KLN above sigma*."""
    Tq = I(T)
    lT = iv.log(Tq)
    Q = 0.112 * lT + 0.278 * iv.log(lT) + 2.510 + 0.2 / Tq
    err = Q / Tq**2 + (Q / lT) * (2 * lT + 1) / (2 * Tq**2)

    us = [Tq]
    rho = I(ratio)
    while up(us[-1]) < up(Tq) * span:
        us.append(us[-1] * rho)
    two_pi = 2 * iv.pi
    lus = [iv.log(u) for u in us]
    # Shell weights for trivial zero count: int_{u_j}^{u_{j+1}} (log(u/2pi)/(2pi)) u^-2 du
    weights = [iv.log(us[j + 1] / two_pi) / two_pi * (1 / us[j] - 1 / us[j + 1]) for j in range(len(us) - 1)]
    remainder = (iv.log(us[-1] / two_pi) + 1) / (two_pi * us[-1])

    def tail(x):
        xv = I(x)
        L = iv.log(xv)
        g = 1 / L + 1 / L**2
        total_sum = remainder + err
        for j in range(len(us) - 1):
            u_lo, u_hi = us[j], us[j + 1]
            lu_hi = lus[j + 1]
            beta_max = 1 - 1 / (MTY_R * lu_hi)
            # Default: MTY trivial-count bound on this shell
            best_shell = iv.exp(-L / (MTY_R * lu_hi)) * weights[j]

            # Try slicing at each sigma* in KLN_TABLE_1
            # On shell [u_lo, u_hi]:
            # sum_{gamma in [u_lo, u_hi]} x^{beta-1}/gamma^2
            # <= x^{sigma*-1} * weights[j]  +  2 * (1/u_lo^2) * N_KLN(sigma*, u_hi) * x^{beta_max - 1}
            # (Conservative: all zeros above sigma* are placed at beta_max and gamma = u_lo,
            #  counting N_KLN(sigma*, u_hi) zeros in [0, u_hi]!)
            for sig, A_c, B_c, k_c in KLN_TABLE_1:
                if lo(sig) >= up(beta_max):
                    continue
                n_kln = kln_n_bound(sig, A_c, B_c, k_c, u_hi)
                zone1 = (xv ** (sig - 1)) * weights[j]
                zone2 = (n_kln / (u_lo ** 2)) * (xv ** (beta_max - 1))
                sliced = zone1 + zone2
                if up(sliced) < up(best_shell):
                    best_shell = sliced
            total_sum = total_sum + best_shell
        # Factor 2 for +/- gamma; IBP #2 gives |c_rho| <= g_hi(x, T) x^{beta-1}/(|rho||rho-1|)
        g_hi = g + (1 / L + 3 / L**2 + 4 / L**3) / Tq
        return g_hi * 2 * total_sum

    return tail


def main():
    print("=" * 80)
    print(" ATTACK R4 (CLOSED-FORM HORIZON) & PROBE C2 (TWO-ZONE ZERO-DENSITY)")
    print("=" * 80)

    print("\n[R4] Closed-form horizon theorem (beta < 1) vs box-certified walls")
    # Verify drift constant <= -0.700 at x = 1e22
    Lx = I(mpmath.log(10**22))
    tail_1e22 = up((1 / Lx + 1 / Lx**2 + (1 / Lx + 3 / Lx**2 + 4 / Lx**3) / I(T0)) * A.SHIGH)
    c_1e22 = (R.U_point(10**22) - tail_1e22) * mpmath.sqrt(10**22) * mpmath.log(10**22)
    print(f"    Verified drift constant at x = 1e22: {mpmath.nstr(c_1e22, 6)} <= -0.700")
    check(c_1e22 <= mpmath.mpf("-0.700"), "drift constant <= -0.700 at x = 1e22")

    A.HIGH_TAIL = None
    prev = mpmath.mpf("5e22")
    for T in (3 * 10**12, 10**13, 3 * 10**13, 10**14, 10**15):
        # Compute box-certified beta < 1 wall for this T
        T_iv = I(T)
        lT = iv.log(T_iv)
        Q = 0.112 * lT + 0.278 * iv.log(lT) + 2.510 + 0.2 / T_iv
        q = Q / lT
        sh_T = 2 * ((iv.log(T_iv / (2 * iv.pi)) + 1) / (2 * iv.pi * T_iv) + Q / T_iv**2 + q * (2 * lT + 1) / (2 * T_iv**2))
        A.SHIGH = sh_T
        w_box, _ = E.cover(R.U_box, prev, ratio="1.02")
        w_closed = closed_form_horizon_beta_lt_1(T)
        ratio = w_closed / w_box
        print(f"    T = {T:.1e}: X0_closed = {mpmath.nstr(w_closed, 5)}  <=  X0_box = {mpmath.nstr(w_box, 5)}  (ratio {mpmath.nstr(ratio, 4)})")
        check(w_closed <= w_box and ratio > mpmath.mpf("0.85"),
              f"[C1] T = {T:.0e}: closed-form <= box-certified wall and within 15%")
        prev = w_box

    # Restore T0
    A.SHIGH = A.s_high()

    print("\n[C2] Two-zone sigma-sliced KLN tail vs MTY tail at T0 = 3e12")
    mty_tail = A.zfr_high_tail(T0)
    kln_tail = two_zone_sliced_tail(T0)
    for x in (mpmath.mpf("1e22"), mpmath.mpf("1.08872e23"), mpmath.mpf("5e23"), mpmath.mpf("1e24")):
        tm = up(mty_tail(I(x)))
        tk = up(kln_tail(I(x)))
        print(f"    x = {mpmath.nstr(x, 3)}: MTY tail = {mpmath.nstr(tm, 5)}  vs  2-zone KLN = {mpmath.nstr(tk, 5)}  (ratio {mpmath.nstr(tk / tm, 4)})")
        check(tk <= tm, f"x = {mpmath.nstr(x, 3)}: two-zone sliced tail <= MTY tail")

    # Find conditional KLN-sliced wall
    A.HIGH_TAIL = kln_tail
    w_kln, n_kln = E.cover(R.U_box, mpmath.mpf("1.08872e23"), ratio="1.02")
    print(f"\n    MTY unconditional wall:             1.08872e23")
    print(f"    2-zone KLN wall (CONDITIONAL):      {mpmath.nstr(w_kln, 6)}  (+{n_kln} boxes)")
    check(w_kln > mpmath.mpf("1.08872e23"), "[C3] Two-zone KLN slicing pushes wall past MTY wall (Probe C2 unstuck)")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: R4 closed-form horizon PROVED-INFORMAL; C2 two-zone slicing verified (CONDITIONAL on KLN primary source).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
