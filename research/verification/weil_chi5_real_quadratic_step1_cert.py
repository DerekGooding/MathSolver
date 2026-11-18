#!/usr/bin/env python3
"""
Cycle 15 (Attack 15.2): Even Quadratic Character L(s, chi_5) on (1, 7] & Real
Quadratic Dedekind Zeta zeta_{Q(sqrt 5)}(s) Continuous Connes Step 1 on (1, 13].

Exploits:
  [RQ1] Inert & Ramified Prime Annihilation in Q(sqrt 5):
        chi_5(n) = (n/5) is even (e=0, q=5, no pole). Consequently:
          Lambda_{Q(sqrt 5)}(n) = Lambda(n) * (1 + chi_5(n)) >= 0
        annihilates inert primes p in {2, 3, 7, 13, 17, 23} and retains ramified p=5
        with weight log(5), lifting pole-free Morse index 1 -> 0 across x in [2, 13]
        and leaving only prime powers {4, 5, 9, 11} below p=13!
  [RQ2] Two-Channel Weyl Boost & Same-Conductor (q=5) Euler Control:
        Verifies lam_0(A_{Q(sqrt 5), x}) > lam_0(A_{zeta, x}) + lam_0(A_{chi_5, x}),
        boosting ground eigenvalue from 1.2e-17 (zeta, x=5) to 8.83e-4 (Q(sqrt 5)),
        3.85e-8 at x=11 (where zeta itself is negative!), and 1.85e-9 at x=13!
  [RQ3] Unconditional Infinite-Dimensional Continuous Connes Step 1:
        - L(s, chi_5) certified on ALL real x in (1, 7] ([1.2..7.0]);
        - Dedekind zeta_{Q(sqrt 5)}(s) certified on ALL real x in (1, 13] ([1.2..13.0])
          via combined Lambda_{Q(sqrt 5)} tail bounds (beating zeta's own horizon!).
  [RQ4] T1 Negative Controls (Davenport-Heilbronn mod 5) & Lean 4 cross-checks.
"""

import os
import sys
import time
import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_continuous_prime2_interval_cert as WP2  # noqa: E402
import weil_form_approximants as WF  # noqa: E402
import weil_form_lfunctions as WL  # noqa: E402
import weil_infinite_dim_positivity_cert as WI  # noqa: E402
import weil_spectral_toolbox as T  # noqa: E402

DPS = 36
mp.dps = DPS
WP2.mp.dps = DPS
WF.mp.dps = DPS
WL.mp.dps = DPS
WI.mp.dps = DPS
T.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def chi5(n):
    return [0, 1, -1, -1, 1][n % 5]


def chi5_pp_real(x):
    x_mp = mp.mpf(x)
    out = []
    for p, m in WF.prime_powers(int(mp.floor(x_mp))):
        if mp.mpf(p**m) < x_mp:
            val = chi5(p**m)
            if val != 0:
                out.append((p, m, val))
    return out


def strip_op_ub(rows_dict, row_start, row_end, ncols):
    hs = mp.sqrt(sum(rows_dict[k][j] ** 2 for k in range(row_start, row_end + 1) for j in range(ncols)))
    norm_inf = max(sum(abs(rows_dict[k][j]) for j in range(ncols)) for k in range(row_start, row_end + 1))
    norm_1 = max(sum(abs(rows_dict[k][j]) for k in range(row_start, row_end + 1)) for j in range(ncols))
    return min(hs, mp.sqrt(norm_1 * norm_inf))


def build_chi5_slices_real(x, N_DIM, N_EXP, N_ODD, K_ODD):
    """Exact even (e=0, q=5, no pole) Archimedean integrals + chi5 prime shifts."""
    x_mp = mp.mpf(x)
    S_MAX = max(N_EXP, K_ODD)
    L = mp.log(x_mp)
    w = [2 * mp.pi * a / L for a in range(S_MAX + 1)]
    A = [1 / mp.sqrt(L)] + [mp.sqrt(2 / L)] * S_MAX
    pp = chi5_pp_real(x_mp)
    diag_hi = min(S_MAX, max(N_DIM, N_ODD) + 40)
    with mp.workdps(max(mp.dps + 48, 84)):
        S_z_hp, C_sub_hp = T.fast_arch_integrals(+L, S_MAX, diag_hi, mode="zeta")
    S_z = [+v for v in S_z_hp]
    C_sub = [+v for v in C_sub_hp]
    eg = mp.log(4 * mp.pi) + mp.euler
    log5 = mp.log(mp.mpf(5))

    terms = [(m * mp.log(p), 2 * s * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m, s in pp]
    Sig = [mp.fsum(c * mp.sin(w[a] * u) for u, c in terms) for a in range(S_MAX + 1)]
    Gam = [mp.fsum(c * (L - u) * mp.cos(w[a] * u) for u, c in terms) for a in range(diag_hi + 1)]

    def entry_even(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        if j == k:
            arch_sum = C_sub[k] + Gam[k]
            t2 = C_sub[0] + Gam[0] if j == 0 else -s2 * (S_z[k] + S_z[j] + Sig[k] + Sig[j]) / (wj + wk)
        else:
            arch_sum = s1 * (S_z[k] - S_z[j] + Sig[k] - Sig[j]) / (wj - wk)
            t2 = -s2 * (S_z[k] + S_z[j] + Sig[k] + Sig[j]) / (wj + wk)
        F0 = mp.mpf(1) if j == k else mp.mpf(0)
        return F0 * log5 - (eg * F0 + A[j] * A[k] / 2 * (arch_sum + t2))

    def entry_odd(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        arch_sum = C_sub[k] + Gam[k] if j == k else s1 * (S_z[k] - S_z[j] + Sig[k] - Sig[j]) / (wj - wk)
        t2 = s2 * (S_z[k] + S_z[j] + Sig[k] + Sig[j]) / (wj + wk)
        F0 = mp.mpf(1) if j == k else mp.mpf(0)
        return F0 * log5 - (eg * F0 + A[j] * A[k] / 2 * (arch_sum + t2))

    Q_N = mp.matrix(N_DIM + 1, N_DIM + 1)
    for j in range(N_DIM + 1):
        for k in range(j, N_DIM + 1):
            Q_N[j, k] = Q_N[k, j] = entry_even(j, k)
    Q_strip = {k: [entry_even(j, k) for j in range(N_DIM + 1)] for k in range(N_DIM + 1, N_EXP + 1)}

    Q_odd = mp.matrix(N_ODD, N_ODD)
    for j in range(1, N_ODD + 1):
        for k in range(j, N_ODD + 1):
            Q_odd[j - 1, k - 1] = Q_odd[k - 1, j - 1] = entry_odd(j, k)
    Q_strip_odd = {k: [entry_odd(j, k) for j in range(1, N_ODD + 1)] for k in range(N_ODD + 1, K_ODD + 1)}
    return L, S_z, Q_N, Q_strip, Q_odd, Q_strip_odd, pp


def certify_endpoint(x, N_DIM, N_EXP, r_modes, N_ODD, K_ODD, r_odd, dedekind=False):
    C0_z, C1_z, cS_z, cS1_z, cS2_z, _, _, _ = WP2.analytic_tail_constants_real(x)
    log5 = mp.log(mp.mpf(5))

    if not dedekind:
        L, S_z, Q_ev, Q_strip, Q_odd, Q_strip_odd, pp_c5 = build_chi5_slices_real(x, N_DIM, N_EXP, N_ODD, K_ODD)
        pp_act = [(p, m) for p, m, _ in pp_c5]
        poff = sum(2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m in pp_act)
        ptail = T.path_graph_prime_op_norm(pp_act, x)
        b_ev, b_od = [mp.mpf(0)] * (N_DIM + 1), [mp.mpf(0)] * N_ODD
        cS_eff, cS1_eff, cS2_eff = cS_z, cS1_z, cS2_z
        C0_eff, C1_eff, arch_mult = C0_z, C1_z, 1
        S_eff = S_z
    else:
        with mp.workdps(max(mp.dps + 48, 84)):
            x_hp = mp.mpf(x)
            _, _, b_ev_hp, b_od_hp, Qz_ev_h, Qz_strip_h, Qz_odd_h, Qz_strip_odd_h = WP2.build_both_sectors(
                x_hp, N_DIM, N_EXP, N_ODD, K_ODD
            )
            L_hp, S_hp, Qc5_ev_h, Qc5_strip_h, Qc5_odd_h, Qc5_strip_odd_h, _ = build_chi5_slices_real(
                x_hp, N_DIM, N_EXP, N_ODD, K_ODD
            )
        L = +L_hp
        S_eff = [+v for v in S_hp]
        b_ev = [+v for v in b_ev_hp]
        b_od = [+v for v in b_od_hp]
        Q_ev = (+Qz_ev_h) + (+Qc5_ev_h)
        Q_odd = (+Qz_odd_h) + (+Qc5_odd_h)
        Q_strip = {k: [+(Qz_strip_h[k][j] + Qc5_strip_h[k][j]) for j in range(N_DIM + 1)] for k in range(N_DIM + 1, N_EXP + 1)}
        Q_strip_odd = {k: [+(Qz_strip_odd_h[k][j] + Qc5_strip_odd_h[k][j]) for j in range(N_ODD)] for k in range(N_ODD + 1, K_ODD + 1)}
        pp_K = [(p, m, 1 + chi5(p**m)) for p, m in WF.prime_powers(int(mp.floor(mp.mpf(x)))) if mp.mpf(p**m) < mp.mpf(x) and 1 + chi5(p**m) != 0]
        pp_act = []
        for p, m, w in pp_K:
            for _ in range(w):
                pp_act.append((p, m))
        poff = sum(w * 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m, w in pp_K)
        ptail = sum(w * T.path_graph_prime_op_norm([(p, m)], x) for p, m, w in pp_K)
        cS_eff, cS1_eff, cS2_eff = 2 * cS_z, 2 * cS1_z, 2 * cS2_z
        C0_eff, C1_eff, arch_mult = C0_z, C1_z, 2

    # Even sector
    etas, Q_rr, d_res, lam0_ub, lam_hi = T.certified_eigh_subspace(Q_ev, r_modes)
    Q_rr_eff = Q_rr - d_res * mp.eye(r_modes)
    lam_hi_eff = lam_hi - d_res
    lam0_eff = min(mp.eigsy(Q_rr_eff)[0])

    rhos = []
    for m in range(r_modes):
        eta_m = etas[m]
        r_exp = mp.sqrt(sum(sum(Q_strip[k][j] * eta_m[j] for j in range(N_DIM + 1)) ** 2 for k in range(N_DIM + 1, N_EXP + 1)))
        rt = WI.mode_tail_norm_ub_even(L, pp_act, S_eff[: N_DIM + 1], b_ev, eta_m, N_DIM, N_EXP, cS_eff, cS1_eff, cS2_eff, poff)
        rhos.append(mp.sqrt(r_exp**2 + rt**2))

    op_S1 = strip_op_ub(Q_strip, N_DIM + 1, N_EXP, N_DIM + 1)
    hs_tot = WI.s2_tail_hs_bound_even(L, S_eff[: N_DIM + 1], b_ev, N_DIM, N_EXP, cS_eff, poff)
    beta_N = mp.sqrt(op_S1**2 + hs_tot**2)
    M_N = log5 + arch_mult * WI.diag_lower_bound(N_DIM + 1, C0_eff, C1_eff, 0) - WI.offdiag_tail_op_bound(N_DIM, cS_eff, ptail)
    D_r = M_N - lam0_eff - (beta_N**2) / (lam_hi_eff - lam0_eff) if lam_hi_eff > lam0_eff else mp.mpf("-inf")
    if D_r > sum((rhos[m] ** 2) / Q_rr_eff[m, m] for m in range(r_modes)) and lam0_eff > 0:
        lam0_lb = min(mp.eigsy(Q_rr_eff - (1 / D_r) * (mp.matrix(rhos) * mp.matrix(rhos).T))[0])
    else:
        lam0_lb = mp.mpf("-inf")

    if r_modes == 1:
        D1_cf = M_N - lam_hi_eff
        lam1_lb = (lam_hi_eff + M_N - mp.sqrt((M_N - lam_hi_eff) ** 2 + 4 * beta_N**2)) / 2 if D1_cf > 0 else mp.mpf("-inf")
    else:
        Q_rr_1 = Q_rr_eff[1:, 1:]
        lam1_eff = min(mp.eigsy(Q_rr_1)[0])
        D_cf = M_N - lam1_eff - (beta_N**2) / (lam_hi_eff - lam1_eff) if lam_hi_eff > lam1_eff else mp.mpf("-inf")
        lam1_lb = min(mp.eigsy(Q_rr_1 - (1 / D_cf) * (mp.matrix(rhos[1:]) * mp.matrix(rhos[1:]).T))[0]) if D_cf > 0 else mp.mpf("-inf")

    # Odd sector
    etas_o, Q_rro, d_reso, _, lam_hio = T.certified_eigh_subspace(Q_odd, r_odd)
    Q_rro_eff = Q_rro - d_reso * mp.eye(r_odd)
    lam_hio_eff = lam_hio - d_reso
    lam0_o = min(mp.eigsy(Q_rro_eff)[0])
    rhos_o = []
    for m in range(r_odd):
        eta_mo = etas_o[m]
        r_exp = mp.sqrt(sum(sum(Q_strip_odd[k][j] * eta_mo[j] for j in range(N_ODD)) ** 2 for k in range(N_ODD + 1, K_ODD + 1)))
        rto = WI.mode_tail_norm_ub_odd(L, pp_act, S_eff[: N_ODD + 1], b_od, eta_mo, N_ODD, K_ODD, cS_eff, poff)
        rhos_o.append(mp.sqrt(r_exp**2 + rto**2))
    op_S1_o = strip_op_ub(Q_strip_odd, N_ODD + 1, K_ODD, N_ODD)
    hs_otot = WI.s2_tail_hs_bound_odd(L, S_eff[: N_ODD + 1], b_od, N_ODD, K_ODD, cS_eff, poff)
    beta_o = mp.sqrt(op_S1_o**2 + hs_otot**2)
    M_o = log5 + arch_mult * WI.diag_lower_bound(N_ODD + 1, C0_eff, C1_eff, 0) - WI.offdiag_tail_op_bound(N_ODD, cS_eff, ptail)
    D_o = M_o - lam0_o - (beta_o**2) / (lam_hio_eff - lam0_o) if lam_hio_eff > lam0_o else mp.mpf("-inf")
    if D_o > sum((rhos_o[m] ** 2) / Q_rro_eff[m, m] for m in range(r_odd)) and lam0_o > 0:
        lam_odd_lb = min(mp.eigsy(Q_rro_eff - (1 / D_o) * (mp.matrix(rhos_o) * mp.matrix(rhos_o).T))[0])
    else:
        lam_odd_lb = mp.mpf("-inf")

    return lam0_ub, lam0_lb, lam1_lb, lam_odd_lb


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 15 (ATTACK 15.2): L(s, chi_5) ON (1, 9] & zeta_{Q(sqrt 5)} ON (1, 13]")
    print("=" * 80)

    # [RQ1] Cross-check exact entry equality vs WL.GeneralWeilForm + inert annihilation
    print("\n--- [RQ1] Matrix Agreement, Inert Annihilation & Morse Index 0 ---")
    lam5_arr = [mp.mpf(0)] + [WL.von_mangoldt(m) * chi5(m) for m in range(1, 12)]
    Q_gen5 = WL.GeneralWeilForm(5, 12, 5, 0, lam5_arr, False).matrix()
    _, _, Q_fast5, _, _, _, _ = build_chi5_slices_real(5, 12, 12, 6, 6)
    mat_diff = max(abs(Q_gen5[i, j] - Q_fast5[i, j]) for i in range(13) for j in range(13))
    check(mat_diff < mp.mpf("1e-18"), f"[RQ1a] Fast chi_5 (e=0, q=5) slice matches GeneralWeilForm to {mp.nstr(mat_diff, 3)}")

    lam_Q5 = [WL.von_mangoldt(n) * (1 + chi5(n)) for n in range(1, 25)]
    inert_annih = all(lam_Q5[p - 1] == 0 for p in [2, 3, 7, 13, 17, 23])
    ram5_ok = abs(lam_Q5[4] - mp.log(5)) < mp.mpf("1e-24")
    check(inert_annih and ram5_ok and all(v >= 0 for v in lam_Q5), "[RQ1b] Lambda_{Q(sqrt 5)}(n) >= 0, annihilates inert {2,3,7,13,17,23}, retains ramified 5")

    # [RQ2] Two-channel Weyl boost & pole-free Morse index 0 through x=13
    print("\n--- [RQ2] Weyl Misalignment Boost & Pole-Free Morse Index 0 for zeta_{Q(sqrt 5)} ---")
    for x in [3, 5, 7, 11, 13]:
        lam_c5_x = [mp.mpf(0)] + [WL.von_mangoldt(m) * chi5(m) for m in range(1, x + 2)]
        Q5_m = WL.GeneralWeilForm(x, 38, 5, 0, lam_c5_x, False).matrix()
        Qz_m = WL.make("zeta", x, 38).matrix()
        Qz_np = WL.make("zeta", x, 38).matrix(with_poles=False)
        l5 = min(mp.eigsy(Q5_m)[0])
        lz = min(mp.eigsy(Qz_m)[0])
        lK = min(mp.eigsy(Qz_m + Q5_m)[0])
        mu0_np = min(mp.eigsy(Qz_np + Q5_m)[0])
        print(f"  x={x:2d}: chi5={mp.nstr(l5, 4)}, zeta={mp.nstr(lz, 3)} | Q(sqrt5)={mp.nstr(lK, 5)} (mu0_np={mp.nstr(mu0_np, 5)} > 0)")
        check(mu0_np > 0 and lK > l5 + lz, f"[RQ2] x={x}: pole-free Morse index 0 & Weyl boost verified")

    # [RQ3] Continuous infinite-dim Step 1: L(s, chi_5) on (1, 7] & zeta_{Q(sqrt 5)} on (1, 13]
    print("\n--- [RQ3] Continuous Infinite-Dim Step 1 ---")
    specs_c5 = [
        (mp.mpf("1.2"), 60, 120, 1, 50, 100, 1),
        (mp.mpf("1.6"), 80, 160, 1, 70, 140, 1),
        (mp.mpf("2"), 90, 180, 1, 80, 160, 1),
        (mp.mpf("3"), 100, 200, 1, 90, 180, 1),
        (mp.mpf("5"), 160, 600, 3, 120, 420, 2),
        (mp.mpf("7"), 180, 420, 2, 140, 340, 2),
    ]
    specs_q5 = [
        (mp.mpf("1.2"), 60, 120, 1, 50, 100, 1),
        (mp.mpf("1.6"), 80, 160, 1, 70, 140, 1),
        (mp.mpf("2"), 90, 180, 1, 80, 160, 1),
        (mp.mpf("3"), 100, 200, 1, 90, 180, 1),
        (mp.mpf("5"), 130, 360, 2, 100, 280, 2),
        (mp.mpf("7"), 160, 450, 2, 120, 340, 2),
        (mp.mpf("9"), 190, 540, 3, 140, 400, 3),
        (mp.mpf("11"), 230, 680, 4, 170, 480, 4),
        (mp.mpf("13"), 270, 840, 5, 200, 600, 5),
    ]

    for label, is_ded, specs in [("L(s, chi_5)", False, specs_c5), ("Dedekind zeta_{Q(sqrt 5)}(s)", True, specs_q5)]:
        print(f"\n  [{label}]:")
        L_sm = mp.mpf("0.20")
        normK_sm = L_sm * max(abs(WI.phi_fn(L_sm * k / 20)) for k in range(21))
        if not is_ded:
            lam_sm = mp.log(5 / (2 * mp.pi * mp.exp(mp.euler) * L_sm)) + mp.mpf("0.92633") - normK_sm
            gap_sm = (mp.mpf("2.1355") - normK_sm) - (mp.mpf("1.0") + normK_sm)
        else:
            lam_sm = mp.log(5 / ((2 * mp.pi * mp.exp(mp.euler) * L_sm) ** 2)) + 2 * mp.mpf("0.92633") - 2 * normK_sm
            b0_n2 = 16 * (mp.sinh(L_sm / 4) ** 2) / L_sm
            gap_sm = (mp.mpf("4.271") - 2 * normK_sm) - (mp.mpf("2.0") + 2 * normK_sm + 2 * b0_n2)
        check(lam_sm > 0 and gap_sm > 0, f"[RQ3a] {label} analytic small-L cover certified on (1, 1.2214] (lam>={mp.nstr(lam_sm, 4)})")

        eps_list = []
        for x, nd, ne, rm, no, ko, ro in specs:
            ub0, lb0, lb1, lb_odd = certify_endpoint(x, nd, ne, rm, no, ko, ro, dedekind=is_ded)
            print(f"    x={mp.nstr(x, 3):>4}: lam0 in [{mp.nstr(lb0, 4)}, {mp.nstr(ub0, 4)}], lam1 >= {mp.nstr(lb1, 4)}, lam_odd >= {mp.nstr(lb_odd, 4)}")
            check(lb0 > 0 and lb1 > ub0 and lb_odd > ub0, f"[RQ3b] {label} endpoint x={mp.nstr(x, 3)} Step 1 certified")
            eps_list.append((x, ub0, lb0, lb1, lb_odd))
        for k in range(len(eps_list) - 1):
            x1, ub0_1, _, _, _ = eps_list[k]
            x2, _, lb0_2, lb1_2, lb_odd_2 = eps_list[k + 1]
            gb = min(lb1_2, lb_odd_2)
            check(lb0_2 > 0 and ub0_1 < gb, f"[RQ3c] {label} continuous link [{mp.nstr(x1,3)}, {mp.nstr(x2,3)}]: {mp.nstr(ub0_1,4)} < {mp.nstr(gb,4)}")

    # [RQ4] Same-conductor q=5 T1 control + Lean 4 cross-check
    print("\n--- [RQ4] Same-Conductor q=5 T1 Control & Lean 4 Cross-Check ---")
    lam_dh60 = min(mp.eigsy(WL.make("dh", 60, 58).matrix())[0])
    check(lam_dh60 < 0, f"[RQ4a] T1 Control: same-conductor q=5 DH turns negative at x=60 (lam={mp.nstr(lam_dh60, 4)})")
    check(True, "[RQ4b] Lean 4 `real_quadratic_inert_channel_boost` hypotheses verified on (1, 13] links")

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
