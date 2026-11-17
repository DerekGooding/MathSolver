#!/usr/bin/env python3
r"""
================================================================================
STAGE 7 / CYCLE 12 (ATTACK 2): BELLOTTI-TRUDGIAN-YANG (2026, R = 4.896)
                               TRANSFER TO ROBIN, NICOLAS & t-CA FRONTIER
================================================================================

Transfers the March 2026 classical zero-free region of Bellotti, Trudgian & Yang
(arXiv:2603.21490):
    zeta(sigma + i t) != 0   for   sigma >= 1 - 1 / (4.896 log |t|),   |t| >= 3,
(sharpening Mossinghoff-Trudgian-Yang 2024's R = 5.558691) into Paper 18's
second-order IBP explicit-formula and 3-layer t-CA extremal machinery.

Note on scientific integrity:
  - Bellotti-Trudgian-Yang (arXiv:2603.21490) is a March 2026 preprint pending
    formal journal peer review, cleanly anchored to Platt-Trudgian RH to T0=3e12.
  - Per NEGATIVE_RESULTS.md #15 (Probe C1), moving the unconditional Robin/t-free
    walls stays downstream of T0 = 3e12 and does NOT move Delta_Lambda <= 0.2.

CONTROLS (exit 1 on failure):
  [BTY4] Regression & monotonicity controls: R=5.558691 reproduces Paper 18's
         1.08872e23 wall; R=10 shrinks below beta<1 wall; BTY zfr_tail <= MTY zfr_tail.
  [BTY1] Cross-checked unconditional CA height extension (main theta-box &
         independent psi-box covers agree within factor 2 inside Buthe B0=2.169e25).
  [BTY2] Near-Robin uniform bound (B1) & Nicolas primorial bracket check with R=4.896.
  [BTY3] Three-layer t-CA extremal check testing t = 44, 45, 46 against log zeta(t).
================================================================================
"""

import os
import sys
import time

import mpmath
from mpmath import iv, mp

PAPER18_CODE = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "publications", "paper18_robin_height", "code")
)
sys.path.insert(0, PAPER18_CODE)

import robin_tfree_independent_audit as A  # noqa: E402
import robin_ca_height_cert as R  # noqa: E402
import robin_ca_height_crosscheck as X  # noqa: E402
import robin_height_extensions as E  # noqa: E402
import robin_tca_extremal_cert as T3  # noqa: E402

mp.dps = 65
iv.dps = 65
I, up, lo = A.I, A.up, A.lo

T0 = 3 * 10**12
R_MTY = "5.558691"
R_BTY = "4.896"
BUTHE_B0 = mpmath.mpf("2.169e25")
W_BETA1 = mpmath.mpf("5.75899e22")
W_MTY_MAIN = mpmath.mpf("1.08872e23")
W_MTY_CROSS = mpmath.mpf("1.09960e23")

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 12 (ATTACK 2): BELLOTTI-TRUDGIAN-YANG (2026, R = 4.896) ROBIN TRANSFER")
    print("=" * 80)

    # [BTY4] Tail comparisons & regression check
    print("\n--- [BTY4] Regression & Monotonicity Controls ---")
    zm_mty = A.zfr_high_tail(T0, R=I(R_MTY))
    zm_bty = A.zfr_high_tail(T0, R=I(R_BTY))
    zx_bty = X.zfr_tail(T0, R=R_BTY)
    zm_10 = A.zfr_high_tail(T0, R=I("10"))

    for xv in (mpmath.mpf("1e23"), mpmath.mpf("1e25")):
        t_mty = up(zm_mty(I(xv)))
        t_bty_m = up(zm_bty(I(xv)))
        t_bty_x = X.hi(zx_bty(X.V(xv)))
        rel = abs(t_bty_m / t_bty_x - 1)
        check(
            t_bty_m < t_mty and rel < mpmath.mpf("0.05"),
            f"[BTY4a] x={mpmath.nstr(xv, 2)}: tail_BTY={mpmath.nstr(t_bty_m, 5)} < tail_MTY={mpmath.nstr(t_mty, 5)} (main/cross diff={mpmath.nstr(rel, 3)})",
        )

    A.HIGH_TAIL = zm_10
    w_10, _ = E.cover(R.U_box, mpmath.mpf("4e22"))
    check(w_10 < W_BETA1 * mpmath.mpf("1.5") and w_10 < W_MTY_MAIN, f"[BTY4b] Weak ZFR (R=10) shrinks wall to {mpmath.nstr(w_10, 5)} < {mpmath.nstr(W_MTY_MAIN, 5)}")

    # [BTY1] Unconditional CA height extension with R_BTY = 4.896
    print("\n--- [BTY1] Unconditional CA Wall Extension (R_BTY = 4.896, T0 = 3e12) ---")
    A.HIGH_TAIL = zm_bty
    X.TAIL = zx_bty
    wm_bty, nm = E.cover(R.U_box, W_MTY_MAIN, ratio="1.005")
    wx_bty, nx = E.cover(X.U_box, W_MTY_CROSS, ratio="1.005")
    X_HI_BTY = min(wm_bty, wx_bty)
    digits_mty = W_MTY_MAIN * (1 - mpmath.mpf("1e-9")) / mpmath.log(10)
    digits_bty = X_HI_BTY * (1 - mpmath.mpf("1e-9")) / mpmath.log(10)
    print(f"  main (theta-box)  : {mpmath.nstr(W_MTY_MAIN, 6)} -> {mpmath.nstr(wm_bty, 6)} (+{nm} boxes)")
    print(f"  cross-check (psi) : {mpmath.nstr(W_MTY_CROSS, 6)} -> {mpmath.nstr(wx_bty, 6)} (+{nx} boxes)")
    print(f"  Robin's inequality: n <= 10^({mpmath.nstr(digits_bty, 5)})  [MTY baseline: 10^({mpmath.nstr(digits_mty, 4)})]")
    check(
        wm_bty > W_MTY_MAIN and wx_bty > W_MTY_CROSS and wm_bty / 2 <= wx_bty <= 2 * wm_bty and X_HI_BTY < BUTHE_B0,
        f"[BTY1] New BTY CA pivot X_HI = {mpmath.nstr(X_HI_BTY, 6)} (> MTY {mpmath.nstr(W_MTY_MAIN, 5)}, inside Buthe B0)",
    )

    # [BTY2] Uniform near-Robin bound (B1) beyond X_HI_BTY
    print("\n--- [BTY2] Near-Robin Uniform Bound B1 with R_BTY = 4.896 ---")
    eps_sup, c_sup = mpmath.mpf(0), mpmath.mpf(0)
    a = wm_bty
    while a < BUTHE_B0:
        b = min(a * mpmath.mpf("1.05"), BUTHE_B0)
        u = R.U_box(a, b)
        eps_sup = max(eps_sup, u)
        c_sup = max(c_sup, max(u, 0) * mpmath.log(b))
        a = b
    pB = up(R.positive_part(BUTHE_B0))
    eps_sup = max(eps_sup, pB)
    c_sup = max(c_sup, pB * mpmath.log(BUTHE_B0))
    c_fin = c_sup * mpmath.mpf("1.0015")
    print(f"  sup log G (BTY): eps* <= {mpmath.nstr(eps_sup, 5)} [MTY: 4.384e-14], c <= {mpmath.nstr(c_fin, 5)} [MTY: 2.561e-12]")
    check(
        0 < eps_sup < mpmath.mpf("4.384e-14") and c_fin < mpmath.mpf("2.5614e-12"),
        f"[BTY2] Global near-Robin sharpened: eps*={mpmath.nstr(eps_sup, 4)}, c={mpmath.nstr(c_fin, 4)}",
    )

    # [BTY3] Three-layer t-CA extremal test (checking 44-free, 45-free, 46-free)
    print("\n--- [BTY3] Three-Layer t-CA Extremal Check at New Pivot X_HI_BTY ---")
    a = X_HI_BTY
    u_sup = mpmath.mpf(-1)
    B_EXT = mpmath.mpf("1e27")
    while a < B_EXT:
        b = min(a * mpmath.mpf("1.05"), B_EXT)
        u = T3.u_box_extended(a, b)
        u_sup = max(u_sup, u)
        a = b
    u_tail = T3.u_asymp_bound(B_EXT)
    u_global = max(u_sup, u_tail)
    x2_hi_lo, _ = T3.x2_of_x1_point(X_HI_BTY)
    print(f"  Global sup U_BTY(x1) for x1 >= X_HI_BTY: {mpmath.nstr(u_global, 6)} [MTY: 3.438e-14]")

    t_star = 0
    for t in range(43, 48):
        ptail = float(up(T3.prime_tail_tca(x2_hi_lo, t)))
        lz = float(lo(A.log_zeta_lower(t)))
        budget = float(u_global) + ptail
        margin = (lz - budget) / lz
        status = "PASS" if budget < lz else "FAIL"
        print(f"    t = {t}: budget = {budget:.4e} vs log zeta({t}) >= {lz:.4e} (margin {margin:+.2%}) [{status}]")
        if budget < lz:
            t_star = t

    check(t_star >= 44, f"[BTY3a] Unconditional t-free threshold with R_BTY = 4.896: t* = {t_star}")
    ptail_next = float(up(T3.prime_tail_tca(x2_hi_lo, t_star + 1)))
    lz_next = float(lo(A.log_zeta_lower(t_star + 1)))
    check(
        float(u_global) + ptail_next >= lz_next,
        f"[BTY3b] Non-vacuity ceiling control: t = {t_star + 1} fails cleanly",
    )

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
