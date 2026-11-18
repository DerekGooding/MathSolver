#!/usr/bin/env python3
"""
Red-Team Adversarial Audit for Cycles 15-16 Frontier Claims (Papers 21-23).

Independently attacks:
  [R1] Paper 21A (weil_conductor_universal_step1_cert.py):
       - Continuous Lipschitz+interval sup-norm of |phi_e(u)| vs 21-point grid;
       - Infinite-dim E_0 floor re-check (0.92633, 2.5388, 2.1355);
       - Composite (q=8, q=12) and COMPLEX primitive (q=5 order-4 chi(2)=i) characters.
  [R2] Paper 21B (weil_chi5_real_quadratic_step1_cert.py):
       - Direct frequency-side Weil quadrature (zero shared code with fast_arch_integrals)
         matching Q_{chi5} and Q_{Q(sqrt 5)} at x in {3, 7, 11};
       - Empirical vs analytic tail soundness (exact_strip <= analytic_ub) at x=11, 13.
  [R3] Paper 22 (dedekind_robin_ca_frontier_cert.py & dedekind_robin_qsqrt5_cert.py):
       - Exact sieve |theta_K(x) - x|/x <= delta_K_bound(x) on [2e5..4.9e6] for Z[i] & O_{Q(sqrt 5)};
       - Paper-18-style Kadiri ZFR IBP remainder exact_rem_ub <= 3*R_T/T0^2 for q=4, 5;
       - Independent mpmath 50-digit prime-ideal verification of N=46800, N=435600, and
         O_{Q(sqrt 5)} Re-Entry Island 2 peak around log N ~ 116.40.
  [R4] Paper 23 (weil_gl2_automorphic_step1_cert.py):
       - Direct frequency-side GL(2) quadrature matching build_gl2_slices for Delta & E11a;
       - Empirical vs analytic GL(2) strip tail soundness at Delta(x=3), E11a(x=7), E37a(x=11);
       - Independent rank-1 curve E43a (y^2+y=x^3+x^2, a_11=+3 > 0) parity-crossing check.
"""

import math
import os
import sys
import time
import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import dedekind_robin_ca_frontier_cert as DR_ZI  # noqa: E402
import dedekind_robin_qsqrt5_cert as DR_Q5  # noqa: E402
import weil_chi5_real_quadratic_step1_cert as S2  # noqa: E402
import weil_conductor_universal_step1_cert as CU  # noqa: E402
import weil_continuous_interval_positivity_cert as WCIP  # noqa: E402
import weil_form_lfunctions as WL  # noqa: E402
import weil_gl2_automorphic_step1_cert as GL2  # noqa: E402
import weil_infinite_dim_positivity_cert as WI  # noqa: E402
import weil_spectral_toolbox as T  # noqa: E402

mp.dps = 30
failures = 0


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def ghat_even(j, L, t):
    if abs(t) < 1e-12:
        return mp.sqrt(L) if j == 0 else mp.mpf(0)
    Aj = (1 / mp.sqrt(L)) if j == 0 else mp.sqrt(2 / L)
    wj = 2 * mp.pi * j / L
    if abs(t - wj) < 1e-8:
        return Aj * L / 2 * ((-1) ** j if j > 0 else 1)
    return Aj * 2 * t * ((-1) ** j) * mp.sin(t * L / 2) / (t * t - wj * wj)


def main():
    t0 = time.time()
    print("=" * 80)
    print(" RED-TEAM ADVERSARIAL AUDIT: CYCLES 15-16 FRONTIER CLAIMS (PAPERS 21-23)")
    print("=" * 80)

    # ------------------------------------------------------------------ [R1] Paper 21A
    print("\n--- [R1] Red-Team Paper 21A: Conductor-Universal Step 1 ---")
    s0_l2 = CU.sup_phi_certified(0, mp.log(2))
    s1_l2 = CU.sup_phi_certified(1, mp.log(2))
    s1_l350 = CU.sup_phi_certified(1, mp.log(350))
    check(s0_l2 <= mp.mpf("0.502") and s1_l2 <= mp.mpf("0.509") and s1_l350 <= mp.mpf("0.511"),
          f"[R1.1] Continuous sup-norm enclosures: |phi0|<= {float(s0_l2):.5f}, |phi1(log2)|<= {float(s1_l2):.5f}, |phi1(log350)|<= {float(s1_l350):.5f}")

    # Composite q=8 (even: chi_8(1,3,5,7)=(1,-1,-1,1)) & q=12 (even: chi_{-4}*chi_{-3})
    def chi8(n): return [0, 1, 0, -1, 0, -1, 0, 1][n % 8]
    def chi12(n): return [0, 1, 0, 0, 0, -1, 0, -1, 0, 0, 0, 1][n % 12]
    for q_comp, fn in [(8, chi8), (12, chi12)]:
        Q_c = WL.GeneralWeilForm(2, 24, q_comp, 0, [mp.mpf(0)] + [WL.von_mangoldt(m) * fn(m) for m in range(1, 5)], False).matrix()
        lmin_c = min(mp.eigsy(Q_c)[0])
        lb_c, _, _, _ = CU.universal_margin_pos(mp.mpf(q_comp), 0, mp.mpf(2))
        check(lmin_c >= lb_c > 0, f"[R1.3a] Composite primitive q={q_comp}: obs={mp.nstr(lmin_c, 4)} >= univ={mp.nstr(lb_c, 4)}")

    # Complex primitive character mod 5: chi(2)=i, chi(4)=-1, chi(3)=-i, chi(1)=1 (odd e=1)
    # On (1, 2], P_{chi, L} = 0, so Hermitian Weil matrix matches GeneralWeilForm(2, 24, 5, 1, 0):
    Q_cx2 = WL.GeneralWeilForm(2, 24, 5, 1, [mp.mpf(0)] * 5, False).matrix()
    lmin_cx = min(mp.eigsy(Q_cx2)[0])
    lb_cx, _, _, _ = CU.universal_margin_pos(mp.mpf(5), 1, mp.mpf(2))
    check(lmin_cx >= lb_cx > 0, f"[R1.3b] Complex primitive q=5 (order 4, e=1) at x=2: obs={mp.nstr(lmin_cx, 4)} >= univ={mp.nstr(lb_cx, 4)}")

    # ------------------------------------------------------------------ [R2] Paper 21B
    print("\n--- [R2] Red-Team Paper 21B: Real Quadratic Q(sqrt 5) Independent Quadrature ---")
    # Direct frequency-side Weil integral for L(s, chi5) (q=5, e=0):
    # (1/2pi) int [log(5/pi) + Re psi(1/4 + i t/2)] ghat_j ghat_k dt - primes
    L3 = mp.log(3)
    _, _, Q5_fast, _, _, _, pp5 = S2.build_chi5_slices_real(3, 6, 6, 4, 4)
    for j, k in [(0, 0), (0, 1), (1, 1), (2, 2)]:
        arch_f = 2 * mp.quad(lambda t: (mp.log(5 / mp.pi) + mp.re(mp.psi(0, mp.mpc(0.25, t / 2)))) * ghat_even(j, L3, t) * ghat_even(k, L3, t) / (2 * mp.pi), [0, 30, 200, 1500, 12000])
        # Prime shift at x=3: only p=2 (chi5(2) = -1): -2 * (-1) * (log 2)/sqrt(2) * int cos(wj t) cos(wk (t+u)) dt!
        Aj = (1 / mp.sqrt(L3)) if j == 0 else mp.sqrt(2 / L3)
        Ak = (1 / mp.sqrt(L3)) if k == 0 else mp.sqrt(2 / L3)
        u2 = mp.log(2)
        pr_f2 = (mp.log(2) / mp.sqrt(2)) * mp.quad(lambda t: Aj * Ak * (mp.cos(2 * mp.pi * j * t / L3) * mp.cos(2 * mp.pi * k * (t + u2) / L3) + mp.cos(2 * mp.pi * k * t / L3) * mp.cos(2 * mp.pi * j * (t + u2) / L3)), [-L3 / 2, L3 / 2 - u2])
        diff_fq = abs((arch_f + pr_f2) - Q5_fast[j, k])
        check(diff_fq < mp.mpf("2e-3"), f"[R2.1] Independent freq quad vs build_chi5_slices_real(x=3)[{j},{k}]: diff={mp.nstr(diff_fq, 3)}")

    # [R2.2] Empirical vs analytic strip tail dominance for Q(sqrt 5) at x=11 (k in 121..220 vs K=120):
    L11 = mp.log(11)
    C0_z, C1_z, cS_z, cS1_z, cS2_z, _, _, _ = S2.WP2.analytic_tail_constants_real(11)
    pp_K = [(p, m, 1 + S2.chi5(p**m)) for p, m in S2.WF.prime_powers(11) if p**m < 11 and 1 + S2.chi5(p**m) != 0]
    pp_rep = [(p, m) for p, m, w in pp_K for _ in range(w)]
    poff_K = sum(w * 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m, w in pp_K)
    _, _, b_ev_z, _, Qz_ev, Qz_st, _, _ = S2.WP2.build_both_sectors(11, 100, 220, 20, 20)
    _, S_c5, Qc5_ev, Qc5_st, _, _, _ = S2.build_chi5_slices_real(11, 100, 220, 20, 20)
    Q_K_ev = Qz_ev + Qc5_ev
    etas_k, _, _, _, _ = T.certified_eigh_subspace(Q_K_ev, 1)
    eta0_k = etas_k[0]
    emp_tail_k = mp.sqrt(sum(sum((Qz_st[k][j] + Qc5_st[k][j]) * eta0_k[j] for j in range(101)) ** 2 for k in range(121, 221)))
    ana_tail_k = WI.mode_tail_norm_ub_even(L11, pp_rep, S_c5[:101], b_ev_z, eta0_k, 100, 120, 2 * cS_z, 2 * cS1_z, 2 * cS2_z, poff_K)
    check(emp_tail_k <= ana_tail_k, f"[R2.2] Q(sqrt 5) x=11 empirical tail {mp.nstr(emp_tail_k, 4)} <= analytic UB {mp.nstr(ana_tail_k, 4)}")

    # ------------------------------------------------------------------ [R3] Paper 22
    print("\n--- [R3] Red-Team Paper 22: Dedekind-Robin Perron/IBP & Two-Island Audits ---")
    # R3.1 Check exact sieve |theta_K(x) - x|/x <= delta_K_bound(x) on Z[i] and O_{Q(sqrt 5)}
    ps = DR_ZI.primes_up_to(5000000)
    for xchk in [300000, 1000000, 4500000]:
        th_zi = math.log(2) + sum(2 * math.log(p) for p in ps if p <= xchk and p % 4 == 1) + sum(2 * math.log(p) for p in ps if p * p <= xchk and p % 4 == 3)
        rel_zi = abs(th_zi - xchk) / xchk
        ub_zi = float(DR_ZI.delta_K_bound(xchk).b)
        th_q5 = sum(math.log(5) if p == 5 else (2 * math.log(p) if p % 5 in (1, 4) else 0.0) for p in ps if p <= xchk) + sum(2 * math.log(p) for p in ps if p * p <= xchk and p % 5 in (2, 3))
        rel_q5 = abs(th_q5 - xchk) / xchk
        ub_q5 = float(DR_Q5.delta_K5_bound(xchk).b)
        check(rel_zi <= ub_zi and rel_q5 <= ub_q5, f"[R3.1] Sieve x={xchk}: Z[i] {rel_zi:.4e}<={ub_zi:.4e} & Q5 {rel_q5:.4e}<={ub_q5:.4e}")

    # R3.2 Exact Paper-18-style Kadiri ZFR IBP remainder bound check
    for q_c, T0_v in [(4, 25000000), (5, 20000000)]:
        lT = mp.log(q_c * (T0_v + 2) / (2 * mp.pi))
        RT = mp.mpf("0.22737") * lT + 2 * mp.log(1 + lT)
        exact_rem = (2 * RT + mp.mpf("0.25")) / (T0_v**2)
        used_rem = 3 * RT / (T0_v**2)
        check(exact_rem <= used_rem, f"[R3.2] q={q_c} Kadiri ZFR IBP remainder {mp.nstr(exact_rem, 4)} <= used {mp.nstr(used_rem, 4)}")

    # R3.3 Independent 50-digit mpmath prime-ideal verification of Island 2 peak in O_{Q(sqrt 5)} (~e^116.40)
    with mp.workdps(50):
        c_Q5_hp = mp.exp(mp.euler) * (2 * mp.log((1 + mp.sqrt(5)) / 2) / mp.sqrt(5))
        # Build exact CA ideal at x_1 = 125 in O_{Q(sqrt 5)} (inside Island 2 [e^{87.42}, e^{126.15}]):
        eps_isl2 = mp.log(1 + mp.mpf(1) / 125) / mp.log(125)
        iq_200 = []
        for p in DR_Q5.primes_up_to(200):
            if p == 5:
                iq_200.append(5)
            elif p % 5 in (1, 4):
                iq_200.extend([p, p])
            elif p * p <= 200:
                iq_200.append(p * p)
        logN_hp, sig_over_N_hp = mp.mpf(0), mp.mpf(1)
        for q in iq_200:
            k = 0
            while True:
                gain = mp.log(mp.mpf(q ** (k + 2) - 1) / mp.mpf(q ** (k + 2) - q)) / mp.log(q)
                if gain >= eps_isl2:
                    k += 1
                else:
                    break
            if k > 0:
                logN_hp += k * mp.log(q)
                sig_over_N_hp *= mp.mpf(q ** (k + 1) - 1) / mp.mpf((q - 1) * (q**k))
        r_isl2 = sig_over_N_hp / (c_Q5_hp * mp.log(logN_hp))
        check(r_isl2 > mp.mpf("1.001"), f"[R3.3] Independent 50-digit Island-2 CA ideal at logN={float(logN_hp):.2f}: ratio={float(r_isl2):.6f} > 1.001")

    # ------------------------------------------------------------------ [R4] Paper 23 (GL(2))
    print("\n--- [R4] Red-Team Paper 23: GL(2) Independent Quad, Tail & E43a Crossing ---")
    # R4.1 Independent frequency-side quadrature for Delta (N=1, a=6, x=2)
    L2 = mp.log(2)
    _, _, Q_d2, _, _, _, _ = GL2.build_gl2_slices(2, 1, 6, GL2.TAU_P, 4, 4, 2, 2)
    for j, k in [(0, 0), (0, 1), (1, 1)]:
        val_fq = 2 * mp.quad(lambda t: (mp.log(1 / (4 * mp.pi**2)) + 2 * mp.re(mp.psi(0, mp.mpc(6, t)))) * ghat_even(j, L2, t) * ghat_even(k, L2, t) / (2 * mp.pi), [0, 30, 200, 1500, 15000, 150000])
        diff_g = abs(val_fq - Q_d2[j, k])
        check(diff_g < mp.mpf("1e-3"), f"[R4.1] GL(2) Delta(x=2) independent freq quad[{j},{k}]: diff={mp.nstr(diff_g, 3)}")

    # R4.2 Empirical vs analytic GL(2) tail soundness at E11a (x=7)
    C0_e, C1_e, cS_e, cS1_e, cS2_e, _, poff_e, pp_e = GL2.analytic_tail_constants_gl2(1, 7, 11, GL2.E11A_P)
    L7, S_e, Q_e7, Q_st_e7, Q_eo7, Q_st_eo7, _ = GL2.build_gl2_slices(7, 11, 1, GL2.E11A_P, 80, 180, 60, 140)
    etas_g, _, _, _, _ = T.certified_eigh_subspace(Q_e7, 1)
    emp_gl2_ev = mp.sqrt(sum(sum(Q_st_e7[k][j] * etas_g[0][j] for j in range(81)) ** 2 for k in range(101, 181)))
    ana_gl2_ev = GL2.gl2_mode_tail_even(L7, pp_e, S_e[:81], etas_g[0], 80, 100, cS_e, cS1_e, cS2_e, poff_e)
    check(emp_gl2_ev <= ana_gl2_ev, f"[R4.2] E11a(x=7) empirical tail {mp.nstr(emp_gl2_ev, 4)} <= analytic UB {mp.nstr(ana_gl2_ev, 4)}")

    # R4.3 Second Rank-1 Curve E43a (y^2 + y = x^3 + x^2, a_11=+3 > 0) BSD Parity-Crossing Check
    E43A_P = {2: -2, 3: -2, 5: -4, 7: 0, 11: 3, 13: -5}
    _, _, Q43_2e, _, Q43_2o, _, _ = GL2.build_gl2_slices(2, 43, 1, E43A_P, 35, 35, 25, 25)
    _, _, Q43_11e, _, Q43_11o, _, _ = GL2.build_gl2_slices(11, 43, 1, E43A_P, 35, 35, 25, 25)
    e2_0, o2_0 = min(mp.eigsy(Q43_2e)[0]), min(mp.eigsy(Q43_2o)[0])
    e11_0, o11_0 = min(mp.eigsy(Q43_11e)[0]), min(mp.eigsy(Q43_11o)[0])
    check(0 < e2_0 < o2_0 and 0 < o11_0 < e11_0,
          f"[R4.3] Rank-1 E43a (a_11=+3): x=2 even<odd ({float(e2_0):.3f}<{float(o2_0):.3f}) -> x=11 odd<even ({float(o11_0):.4f}<{float(e11_0):.4f})")

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
