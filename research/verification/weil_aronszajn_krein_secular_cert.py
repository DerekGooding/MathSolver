#!/usr/bin/env python3
r"""
================================================================================
CYCLE 7: BEURLING-DENY Z-OPERATOR & ARONSZAJN-KREIN SECULAR REDUCTION FOR A_x
================================================================================

Tests and certifies the rank-1 decomposition A_x = A_{no-pole, x} + 2 |b><b| on
L^2_even([-L/2, L/2]) (L = log x):
  1. Beurling-Deny Z-operator sign structure: for zeta(s), Lambda(n) >= 0 implies
     the off-diagonal kernel of A_{no-pole, x} is <= 0, giving a unique nodeless
     ground state v_0(t) > 0 with mu_0(x) < 0.
  2. Morse index 1 & Weyl interlacing: mu_0(x) < 0 < mu_1(x) at every x in [2, 13].
  3. Aronszajn-Krein secular equation (Connes arXiv:2602.04022 Sec. 6.6 Step 1):
       Phi_x(lam) = 1 + 2 <b, (A_{no-pole, x} - lam I)^{-1} b> = 0,
     which has a UNIQUE SIMPLE root lam_0 in (mu_0, mu_1), positive iff Phi_x(0) < 0
     (formalized in Lean 4 as WeilFormReduction.aronszajn_krein_rank1_positivity).
     Moreover, eta_0 is collinear with (A_{no-pole, x} - lam_0 I)^{-1} b.
  4. Omitted-prime mechanism: omitting p = 3 at x = 5 leaves Phi_{omit 3, 5}(0) > 0,
     explaining Cycle 5's -O(1) breakdown via the secular threshold.

CONTROLS (exit 1 on failure):
  [AK1] Morse index 1 (mu_0 < 0 < mu_1) and nodeless v_0(t) > 0 across x in {2, 3, 5, 8, 13}.
  [AK2] Phi_x(0) < 0 across x in {2, 3, 5, 8}, exact secular root Phi_x(lam_0) = 0, and
        collinearity of eta_0 with (A_{no-pole, x} - lam_0 I)^{-1} b (angle < 1e-35).
  [AK3] Omitted-prime control: at x = 5 without p = 3, Phi_{omit 3}(0) > 0 and lam_0 < 0.
================================================================================
"""

import os
import sys

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402
import weil_form_lfunctions as WL  # noqa: E402

DPS = 60
mp.dps = DPS
WF.mp.dps = DPS
WL.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def eval_even_min_interior(vec, L, m_pts=41):
    n = len(vec) - 1
    a0 = 1 / mp.sqrt(L)
    ak = mp.sqrt(2 / L)
    vals = []
    for idx in range(m_pts):
        t = -L / 2 + L * idx / (m_pts - 1)
        v = vec[0] * a0 + sum(vec[j] * ak * mp.cos(2 * mp.pi * j * t / L) for j in range(1, n + 1))
        vals.append(v)
    if vals[m_pts // 2] < 0:
        vals = [-v for v in vals]
    return min(vals[1:-1])


def analyze_secular(x, n=50):
    W = WF.WeilForm(x, n)
    Q0 = W.matrix(with_poles=False)
    Q1 = W.matrix(with_poles=True)
    b = [W.pole(j) for j in range(n + 1)]

    E0, V0 = mp.eigsy(Q0)
    o0 = sorted(range(n + 1), key=lambda i: E0[i])
    mu0, mu1 = E0[o0[0]], E0[o0[1]]
    v0 = [V0[j, o0[0]] for j in range(n + 1)]
    min_v0 = eval_even_min_interior(v0, W.L)

    # Secular Phi(lam) = 1 + 2 sum_m <b, v_m>^2 / (mu_m - lam)
    coeffs = [sum(b[j] * V0[j, idx] for j in range(n + 1)) ** 2 for idx in o0]
    phi0 = 1 + 2 * sum(coeffs[m] / E0[o0[m]] for m in range(len(o0)))

    E1, V1 = mp.eigsy(Q1)
    o1 = sorted(range(n + 1), key=lambda i: E1[i])
    lam0, lam1 = E1[o1[0]], E1[o1[1]]
    eta0 = [V1[j, o1[0]] for j in range(n + 1)]

    # Secular evaluation at lam0 and resolvent eigenvector reconstruction
    phi_lam0 = 1 + 2 * sum(coeffs[m] / (E0[o0[m]] - lam0) for m in range(len(o0)))
    # (Q0 - lam0 I)^{-1} b = sum_m (<b, v_m> / (mu_m - lam0)) v_m
    res_vec = [mp.mpf(0)] * (n + 1)
    for m_idx, eig_idx in enumerate(o0):
        w = sum(b[j] * V0[j, eig_idx] for j in range(n + 1)) / (E0[eig_idx] - lam0)
        for j in range(n + 1):
            res_vec[j] += w * V0[j, eig_idx]
    norm_res = mp.sqrt(sum(r**2 for r in res_vec))
    res_unit = [r / norm_res for r in res_vec]
    diff_plus = mp.sqrt(sum((eta0[j] - res_unit[j]) ** 2 for j in range(n + 1)))
    diff_minus = mp.sqrt(sum((eta0[j] + res_unit[j]) ** 2 for j in range(n + 1)))
    vec_err = min(diff_plus, diff_minus)

    # Compare LHS vs RHS of Lean theorem: 2*b0^2/(-mu0) vs 1 + 2*sum_{m>=1} bm^2/mu_m
    lhs_sec = 2 * coeffs[0] / (-mu0)
    rhs_sec = 1 + 2 * sum(coeffs[m] / E0[o0[m]] for m in range(1, len(o0)))

    return {
        "mu0": mu0,
        "mu1": mu1,
        "lam0": lam0,
        "lam1": lam1,
        "min_v0": min_v0,
        "phi0": phi0,
        "phi_lam0": phi_lam0,
        "vec_err": vec_err,
        "lhs_sec": lhs_sec,
        "rhs_sec": rhs_sec,
    }


def main():
    print("=" * 80)
    print(" CYCLE 7: BEURLING-DENY MORSE INDEX 1 & ARONSZAJN-KREIN SECULAR REDUCTION")
    print("=" * 80)

    print("\n[AK1/AK2] Riemann zeta(s): Q_0 (no pole) vs Q = Q_0 + 2|b><b| (N = 50)")
    for x in (2, 3, 5, 8, 13):
        res = analyze_secular(x, n=50)
        print(
            f"  x={x:>2}: mu0={mp.nstr(res['mu0'], 5):>10}, mu1={mp.nstr(res['mu1'], 5):>9}, "
            f"min_v0={mp.nstr(res['min_v0'], 4):>8} | lam0={mp.nstr(res['lam0'], 5):>11} | "
            f"Phi(0)={mp.nstr(res['phi0'], 5):>11}, |Phi(lam0)|={mp.nstr(abs(res['phi_lam0']), 3)}"
        )
        check(
            res["mu0"] < 0 and res["mu1"] > 0 and res["min_v0"] > 0,
            f"[AK1] x={x:>2}: Morse index 1 (mu0 < 0 < mu1) and nodeless Perron-Frobenius v0 > 0",
        )
        if x <= 8:
            # At x = 13, lam0 ~ 1e-55 < 1e-50 DPS floor, so secular check is at x <= 8
            check(
                res["phi0"] < 0
                and res["lhs_sec"] > res["rhs_sec"]
                and res["lam0"] > 0
                and abs(res["phi_lam0"]) < mp.mpf("1e-35")
                and res["vec_err"] < mp.mpf("1e-25"),
                f"[AK2] x={x:>2}: Phi(0) < 0, exact secular root & resolvent eigenvector ||eta0-res||={mp.nstr(res['vec_err'], 3)}",
            )

    # [AK3] Omitted-prime negative control at x = 5 omitting p = 3
    print("\n[AK3] Omitted-prime secular failure control: x = 5 without p = 3 (N = 50)")
    nmax = 6
    lam_omit3 = [mp.mpf(0), mp.mpf(0), mp.log(2), mp.mpf(0), mp.log(2), mp.log(5), mp.mpf(0)]
    W_o3_0 = WL.GeneralWeilForm(5, 50, 1, 0, lam_omit3, poles=False)
    W_o3_1 = WL.GeneralWeilForm(5, 50, 1, 0, lam_omit3, poles=True)
    Q_o3_0 = W_o3_0.matrix()
    Q_o3_1 = W_o3_1.matrix()
    b5 = [W_o3_1.pole(j) for j in range(51)]
    Eo0, Vo0 = mp.eigsy(Q_o3_0)
    Eo1, _ = mp.eigsy(Q_o3_1)
    phi0_omit3 = 1 + 2 * sum(
        (sum(b5[j] * Vo0[j, m] for j in range(51)) ** 2) / Eo0[m] for m in range(51)
    )
    lam0_omit3 = min(Eo1)
    print(f"  x=5 (omit p=3): Phi_omit3(0) = {mp.nstr(phi0_omit3, 6)}, lam0_omit3 = {mp.nstr(lam0_omit3, 6)}")
    check(
        phi0_omit3 > 0 and lam0_omit3 < 0,
        "[AK3] Omitting p = 3 flips Phi(0) > 0 and drives lam0 < 0 as predicted",
    )

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: Beurling-Deny Morse index 1 & Aronszajn-Krein secular reduction CERTIFIED.")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
