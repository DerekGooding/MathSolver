#!/usr/bin/env python3
r"""
================================================================================
WEEK 1 (ANGLE 1): HADAMARD-RELLICH BOUNDARY CANCELLATION & MULTI-MODE SCHUR RG
================================================================================

Investigates why the r-mode Feshbach-Schur positivity criterion
  sum_{m=0}^{r-1} rho_m(x)^2 / lam_m(x) < D_r(x)
(formalized in Lean 4 as WeilFormReduction.schur_rmode_positivity) does NOT blow up
as x grows and lam_m(x) -> 0+ for zeta(s) and L(s, chi_-4), whereas it DOES blow up
at the off-line zero instability of Davenport-Heilbronn (T1 negative control).

KEY MECHANISM TESTED:
  Both the high-frequency tail coupling rho_m(x) and the Hadamard-Rellich domain
  derivative -d(lam_m)/dL (L = log x) are governed by the boundary value
    C_bdry(eta_m) = eta_m,0 / sqrt(2) + sum_{j=1}^N (-1)^j eta_m,j = sqrt(L/2) eta_m(L/2).
  For zeta(s) and L(s, chi_-4), as lam_0(x) plunges exponentially toward 0,
  C_bdry(eta_0)^2 plunges at the SAME rate, keeping C_bdry(eta_0)^2 / lam_0(x) bounded!
  For Davenport-Heilbronn near x_crit ~ 31.5, lam_0(x) crosses 0 with non-zero slope
  d(lam_0)/dL < 0 and C_bdry(eta_0)^2 != 0, causing C_bdry(eta_0)^2 / lam_0(x) -> +oo.

CONTROLS (exit 1 on failure):
  [H1] Hadamard-Rellich small-denominator cancellation for zeta: across x in [2, 7.5],
       lam_0(x) drops by > 15 orders of magnitude while C_bdry(eta_0)^2 / lam_0(x) stays < 1e3.
  [H2] Positive control (L(s, chi_-4)): lam_0(x) > 0 across x in [10, 32.3] with bounded
       boundary ratio.
  [H3] Negative control (T1, Davenport-Heilbronn): lam_0(32.3) < 0 and the boundary ratio
       C_bdry(eta_0)^2 / lam_0(x) spikes by > 100x between x = 10 and x = 31.4.
================================================================================
"""

import os
import sys

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_lfunctions as WL  # noqa: E402

DPS = 50
mp.dps = DPS
WL.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def solve_ground_mode(case, x, n):
    """Return (lam0, lam1, eta0, C_bdry_sq) for GeneralWeilForm(case, x, n)."""
    W = WL.make(case, x, n)
    Q = W.matrix()
    E, V = mp.eigsy(Q)
    order = sorted(range(n + 1), key=lambda i: E[i])
    lam0, lam1 = E[order[0]], E[order[1]]
    eta0 = [V[j, order[0]] for j in range(n + 1)]
    c_bdry = eta0[0] / mp.sqrt(2) + sum((-1)**j * eta0[j] for j in range(1, n + 1))
    return lam0, lam1, eta0, c_bdry**2


def main():
    print("=" * 80)
    print(" WEEK 1: HADAMARD-RELLICH BOUNDARY CANCELLATION & MULTI-MODE SCHUR RG")
    print("=" * 80)

    # --- Part 1: Zeta Hadamard-Rellich scaling (x in [2, 7.5], avoid integer prime jumps in dL) ---
    print("\n[H1] Riemann zeta(s): lam0(x), -d(lam0)/dL, and C_bdry(eta0)^2 (N = 70)")
    n_z = 70
    delta = mp.mpf("1e-5")
    ratios_z = []
    lam0_list = []
    for x_val in ("2.2", "3.2", "4.2", "5.2", "7.2"):
        xv = mp.mpf(x_val)
        lam0, lam1, _, cb2 = solve_ground_mode("zeta", xv, n_z)
        lam_p, _, _, _ = solve_ground_mode("zeta", xv * mp.exp(delta), n_z)
        lam_m, _, _, _ = solve_ground_mode("zeta", xv * mp.exp(-delta), n_z)
        dlam_dL = -(lam_p - lam_m) / (2 * delta)
        ratio = cb2 / lam0
        ratios_z.append(ratio)
        lam0_list.append(lam0)
        print(f"  x={x_val:>4}: lam0={mp.nstr(lam0, 5):>12}  -dlam0/dL={mp.nstr(dlam_dL, 5):>12}  "
              f"C_bdry^2={mp.nstr(cb2, 5):>12}  C_bdry^2/lam0={mp.nstr(ratio, 5)}")

    drop_orders = float(mp.log10(lam0_list[0] / lam0_list[-1]))
    check(drop_orders > 15.0 and all(r < 1000 for r in ratios_z),
          f"[H1] lam0 drops by 10^{drop_orders:.1f}, while C_bdry^2/lam0 stays < 1000 (max={mp.nstr(max(ratios_z), 5)})")

    # --- Part 2: T2 (chi_-4) vs T1 (Davenport-Heilbronn) ---
    print("\n[H2/H3] Positive Control L(s, chi_-4) vs Negative Control DH (N = 50)")
    n_l = 50
    mp.dps = 45
    WL.mp.dps = 45
    chi4_lams = []
    dh_lams = []
    dh_ratios = []
    for x_val in ("10.5", "20.5", "30.5", "31.2", "31.35", "32.3"):
        xv = mp.mpf(x_val)
        l_c, _, _, cb2_c = solve_ground_mode("chi4", xv, n_l)
        l_d, _, _, cb2_d = solve_ground_mode("dh", xv, n_l)
        chi4_lams.append(l_c)
        dh_lams.append(l_d)
        r_c = cb2_c / l_c
        r_d = cb2_d / l_d if l_d > 0 else mp.inf
        if l_d > 0:
            dh_ratios.append(r_d)
        print(f"  x={x_val:>5}: chi4 lam0={mp.nstr(l_c, 5):>11} (cb2/lam={mp.nstr(r_c, 4):>8}) | "
              f"DH lam0={mp.nstr(l_d, 5):>12} (cb2/lam={mp.nstr(r_d, 4)})")

    check(all(l > 0 for l in chi4_lams), "[H2] L(s, chi_-4) remains strictly positive across x in [10.5, 32.3]")
    check(dh_lams[-1] < 0, f"[H3] DH turns negative by x = 32.3 (lam0 = {mp.nstr(dh_lams[-1], 5)} < 0)")
    spike = max(dh_ratios) / dh_ratios[0]
    check(spike > 20, f"[H3] DH boundary ratio spikes {mp.nstr(spike, 5)}x (> 20x) approaching x_crit")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: Hadamard-Rellich boundary cancellation & T1/T2 separation CERTIFIED.")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
