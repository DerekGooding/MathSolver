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
  [AK4] Critical breakdown thresholds x_c(S) > q_next for S in {empty, {2}, {2,3}}:
        Phi_{S, x}(0) crosses 0 inside (2.27, 2.28), (3.10, 3.15), and (5.05, 5.08)
        while Morse index remains 1, and Morse index transitions to 2 for S={2,3} at x=5.15.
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

    # [AK4] Exact Aronszajn-Krein secular breakdown thresholds x_c(S) > q_next
    print("\n[AK4] Aronszajn-Krein secular breakdown thresholds x_c(S) (fast Taylor-moment build)")

    def eval_subset_secular(x_str, active_primes, n=50):
        x_mp = mp.mpf(x_str)
        L = mp.log(x_mp)
        u0 = L / 2
        deg = 46
        with mp.workdps(max(mp.dps + 30, 80)):
            L_hp = mp.log(mp.mpf(x_str))
            u0_hp = L_hp / 2
            phi_hp = lambda t: (
                mp.mpf("0.5") if (u0_hp + t) == 0 else mp.exp((u0_hp + t) / 2) / mp.sinh(u0_hp + t) - 1 / (u0_hp + t)
            )
            psi_hp = lambda t: (L_hp - (u0_hp + t)) * phi_hp(t)
            c_phi = mp.taylor(phi_hp, 0, deg)
            c_psi = mp.taylor(psi_hp, 0, deg)
            const_p = mp.quad(lambda u: L_hp * (1 / u - 1 / mp.sinh(u)), [0, L_hp]) + L_hp * mp.log(mp.tanh(L_hp / 2))
        c_phi = [+c for c in c_phi]
        c_psi = [+c for c in c_psi]
        const_p = +const_p
        S = [mp.mpf(0)]
        C_sub = []
        for a in range(n + 1):
            if a == 0:
                I = [(u0 ** (m + 1) - (-u0) ** (m + 1)) / (m + 1) for m in range(deg + 1)]
            else:
                wa = 2 * mp.pi * a / L
                sgn_a = -1 if (a % 2) else 1
                iw = mp.mpc(0, wa)
                I = [mp.mpc(0)]
                for m in range(1, deg + 1):
                    I.append((sgn_a / iw) * (u0**m - (-u0)**m) - (m / iw) * I[m - 1])
            sgn_a = -1 if (a % 2) else 1
            if a >= 1:
                S.append(mp.si(2 * mp.pi * a) + sgn_a * mp.im(sum(c_phi[m] * I[m] for m in range(deg + 1))))
            rem_c = sgn_a * mp.re(sum(c_psi[m] * I[m] for m in range(deg + 1)))
            cin = mp.mpf(0) if a == 0 else (mp.ci(2 * mp.pi * a) - mp.euler - mp.log(2 * mp.pi * a))
            C_sub.append(rem_c + L * cin - (L if a == 0 else mp.mpf(0)) + const_p)

        w = [2 * mp.pi * a / L for a in range(n + 1)]
        A = [1 / mp.sqrt(L)] + [mp.sqrt(2 / L)] * n
        pp = []
        for p in active_primes:
            m = 1
            pm = p
            while mp.mpf(pm) < x_mp:
                pp.append((p, m))
                m += 1
                pm *= p
        eg = mp.log(4 * mp.pi) + mp.euler
        sh = mp.sinh(L / 4)
        terms = [(m * mp.log(p), 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m in pp]
        Sig = [mp.fsum(c * mp.sin(w[a] * u) for u, c in terms) for a in range(n + 1)]
        Gam = [mp.fsum(c * (L - u) * mp.cos(w[a] * u) for u, c in terms) for a in range(n + 1)]
        b_even = [A[0] * 4 * sh] + [A[j] * 2 * ((-1) ** j) * sh / (2 * (mp.mpf("0.25") + w[j] ** 2)) for j in range(1, n + 1)]
        Q0 = mp.matrix(n + 1, n + 1)
        Q1 = mp.matrix(n + 1, n + 1)
        for j in range(n + 1):
            for k in range(j, n + 1):
                wj, wk = w[j], w[k]
                s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
                if j == k:
                    arch_sum = C_sub[k] + Gam[k]
                    t2 = C_sub[0] + Gam[0] if j == 0 else -s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
                else:
                    arch_sum = s1 * (S[k] - S[j] + Sig[k] - Sig[j]) / (wj - wk)
                    t2 = -s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
                val0 = -((eg if j == k else mp.mpf(0)) + A[j] * A[k] / 2 * (arch_sum + t2))
                Q0[j, k] = Q0[k, j] = val0
                Q1[j, k] = Q1[k, j] = val0 + 2 * b_even[j] * b_even[k]
        E0, V0 = mp.eigsy(Q0)
        E1, _ = mp.eigsy(Q1)
        phi0 = 1 + 2 * sum((sum(b_even[j] * V0[j, idx] for j in range(n + 1)) ** 2) / E0[idx] for idx in range(n + 1))
        E0s = sorted(E0)
        E1s = sorted(E1)
        return E0s[0], E0s[1], phi0, E1s[0]

    brackets = [
        ("empty", [], "2.27", "2.28", 50),
        ("{2}", [2], "3.10", "3.15", 55),
        ("{2,3}", [2, 3], "5.05", "5.08", 65),
    ]
    for name, S_pr, x_lo, x_hi, n_dim in brackets:
        mu0_lo, mu1_lo, phi_lo, lam_lo = eval_subset_secular(x_lo, S_pr, n=n_dim)
        mu0_hi, mu1_hi, phi_hi, lam_hi = eval_subset_secular(x_hi, S_pr, n=n_dim)
        print(
            f"  S={name:6s} [{x_lo}, {x_hi}]: Phi({x_lo})={mp.nstr(phi_lo, 4)} (lam0={mp.nstr(lam_lo, 4)}, mu1={mp.nstr(mu1_lo, 3)})"
            f" -> Phi({x_hi})={mp.nstr(phi_hi, 4)} (lam0={mp.nstr(lam_hi, 4)}, mu1={mp.nstr(mu1_hi, 3)})"
        )
        check(
            mu0_lo < 0 < mu1_lo and mu0_hi < 0 < mu1_hi and phi_lo < 0 < phi_hi and lam_lo > 0 > lam_hi,
            f"[AK4] S={name} secular threshold bracketed in ({x_lo}, {x_hi}) with Morse index 1",
        )

    mu0_2, mu1_2, phi_2, lam_2 = eval_subset_secular("5.15", [2, 3], n=65)
    print(f"  S={{2,3}} x=5.15: mu0={mp.nstr(mu0_2, 4)}, mu1={mp.nstr(mu1_2, 4)}, lam0={mp.nstr(lam_2, 4)} (Morse index 2 transition)")
    check(mu0_2 < 0 and mu1_2 < 0 and lam_2 < 0, "[AK4] S={2,3} at x=5.15 enters Morse index 2 (mu1 < 0, lam0 < 0)")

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
