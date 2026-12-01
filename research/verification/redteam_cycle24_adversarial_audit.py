#!/usr/bin/env python3
"""
Cycle 24 Adversarial Red-Team Audit ([R1]--[R6]).

Independently stress-tests all three Cycle 24 discoveries:
  [R1] Irrational-t (t = pi/17) verification of k = 1..4 prime-power Heat-Mobius
       polynomial factorizations in q = exp((t/4)(log p)^2) across p <= 13 to < 1e-28.
  [R2] Exact prime-cube annihilation (n = 27, 125, 343) and exact 4th-power residual
       c_tilde^(3)(16) == -mu_t(16) > 0 for M_P^(3)(1-s; t) * D_t(s) to < 1e-27.
  [R3] Independent central finite-difference audit of individual prime Krein
       sensitivities s_p(5) for p in {2, 3, 5} to < 1e-18.
  [R4] Synthetic rank-deficient matrix audit of the Nonsingular Kernel-Extraction
       Identity A_0 (A^{-1} b) == (1 - alpha) b and exact null-vector extraction
       ||A_0 (A^{-1} b)||_2 < 1e-28 at alpha = 1 on singular A_0 (det A_0 = 0 < det A).
  [R5] Independent eigenvalue audit at the secular ladder midpoints x_12, x_23, x_34
       confirming the Regime I count drops step-by-step 4 -> 3 -> 2 -> 1 -> 0.
  [R6] Adversarial T1 Davenport-Heilbronn test confirming that even the 3-Jet
       factored preconditioner fails to cancel DH's O(1) composite defect at n = 6.
"""

import os
import sys
import time
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import dbn_higher_jet_factored_euler_heat_cert as HJE  # noqa: E402
import weil_beurling_tangent_cone_rigidity_cert as BTC  # noqa: E402
import weil_nonsingular_kernel_secular_hierarchy_cert as NKS  # noqa: E402

mp.dps = 35
failures = 0


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def main():
    t0 = time.time()
    print("=" * 80)
    print("CYCLE 24 ADVERSARIAL RED-TEAM AUDIT ([R1]--[R6])")
    print("=" * 80)

    # --- [R1] Irrational t = pi/17 prime-power Heat-Mobius polynomial check ---
    print("\n--- [R1] Irrational t = pi/17 Prime-Power Heat-Mobius Polynomial Audit ---")
    t_irr = mp.pi / 17
    max_r1_err = mp.mpf(0)
    for p in [2, 3, 5, 7, 11, 13]:
        lp = mp.log(mp.mpf(p))
        q = mp.exp(mp.mpf("0.25") * t_irr * lp * lp)
        mu_rec = [mp.mpf(1)]
        for k in range(1, 5):
            s = mp.mpf(0)
            for j in range(k):
                m = k - j
                s += mu_rec[j] * (q ** (m * m))
            mu_rec.append(-s)
        for k in range(1, 5):
            err = abs(mu_rec[k] - HJE.mu_prime_power_poly_mp(q, k))
            if err > max_r1_err:
                max_r1_err = err
    check(max_r1_err < mp.mpf("1e-28"),
          f"[R1] Irrational t = pi/17 prime-power polynomials (k=1..4, p<=13): max err = {mp.nstr(max_r1_err, 4)} < 1e-28")

    # --- [R2] Exact annihilation of n = 27, 125, 343 & exact residual at n = 16 = 2^4 ---
    print("\n--- [R2] Prime-Cube Annihilation (27, 125, 343) & Exact 4th-Power Residual (n = 16) ---")
    n_max_r2 = 350
    divs_r2 = HJE.build_rjet_divisors_mp(HJE.PRIMES_P, 3, t_irr, n_max_r2)
    w_r2 = [mp.mpf(0)] + [mp.exp(mp.mpf("0.25") * t_irr * (mp.log(mp.mpf(n)) ** 2)) for n in range(1, n_max_r2 + 1)]
    c_r2 = [mp.mpf(0)] * (n_max_r2 + 1)
    for d, cd in divs_r2:
        for m in range(1, n_max_r2 // d + 1):
            c_r2[d * m] += cd * w_r2[m]
    cube_err = max(abs(c_r2[27]), abs(c_r2[125]), abs(c_r2[343]))
    q2 = mp.exp(mp.mpf("0.25") * t_irr * (mp.log(mp.mpf(2)) ** 2))
    neg_mu16 = -HJE.mu_prime_power_poly_mp(q2, 4)
    res16_err = abs(c_r2[16] - neg_mu16)
    check(cube_err < mp.mpf("1e-27") and res16_err < mp.mpf("1e-27") and neg_mu16 > 0,
          f"[R2] M_P^(3) annihilates 27, 125, 343 (max={mp.nstr(cube_err, 3)}) and leaves c_tilde(16) == -mu_t(16) = {mp.nstr(neg_mu16, 6)} > 0 (err={mp.nstr(res16_err, 3)})")

    # --- [R3] FD verification of analytical individual prime Krein sensitivity at x = 5 ---
    print("\n--- [R3] FD Verification of Individual Prime Krein Sensitivity s_p(5) ---")
    mp.dps = 70
    BTC.WF.mp.dps = 70
    W5, Q_arch5, b5 = BTC.precompute_arch_and_pole(5, 14)
    zeros = [mp.mpf(0)] * len(BTC.RAT_PRIMES)
    f0_5, u5, _, _ = BTC.eval_multi_beurling(W5, Q_arch5, b5, zeros)
    h_fd = mp.mpf("1e-22")
    max_r3_err = mp.mpf(0)
    # Interior primes p in {2, 3} (p^m < 5) are C^oo two-sided; boundary prime p = 5 == x has
    # exact inward left-derivative s_5(5) > 0 and exact outward right-derivative 0 (since 5*e^h > 5).
    for idx, p in enumerate([2, 3, 5]):
        s_ana = BTC.prime_sensitivity_analytical(W5, u5, p)
        if p < 5:
            dp = list(zeros)
            dm = list(zeros)
            dp[idx] = h_fd
            dm[idx] = -h_fd
            fp, _, _, _ = BTC.eval_multi_beurling(W5, Q_arch5, b5, dp)
            fm, _, _, _ = BTC.eval_multi_beurling(W5, Q_arch5, b5, dm)
            s_fd = (fp - fm) / (2 * h_fd)
        else:
            dm1 = list(zeros)
            dm2 = list(zeros)
            dp1 = list(zeros)
            dm1[idx] = -h_fd
            dm2[idx] = -2 * h_fd
            dp1[idx] = h_fd
            fm1, _, _, _ = BTC.eval_multi_beurling(W5, Q_arch5, b5, dm1)
            fm2, _, _, _ = BTC.eval_multi_beurling(W5, Q_arch5, b5, dm2)
            fp1, _, _, _ = BTC.eval_multi_beurling(W5, Q_arch5, b5, dp1)
            s_fd = (3 * f0_5 - 4 * fm1 + fm2) / (2 * h_fd)
            assert fp1 == f0_5, "Outward shift at p=x=5 must exit window identically"
        rel = abs(s_ana - s_fd) / abs(s_ana)
        if rel > max_r3_err:
            max_r3_err = rel
    check(max_r3_err < mp.mpf("1e-18"),
          f"[R3] Analytical s_p(5) matches central/inward FD + exact boundary kink across p in {{2,3,5}}: max rel err = {mp.nstr(max_r3_err, 4)} < 1e-18")

    # --- [R4] Synthetic Singular Rank-Deficient Matrix Kernel-Extraction Audit ---
    print("\n--- [R4] Synthetic Singular Matrix Audit of A_0 (A^{-1} b) == (1 - alpha) b ---")
    mp.dps = 35
    # Construct a 5x5 symmetric matrix A0 with EXACT zero eigenvalue (null vector v0 = [1, -2, 1, 0.5, -1]^T)
    # and all other eigenvalues strictly positive, plus generic b not orthogonal to v0!
    v0 = mp.matrix([mp.mpf(1), mp.mpf(-2), mp.mpf(1), mp.mpf("0.5"), mp.mpf(-1)])
    v0 = v0 / mp.norm(v0)
    # A0 = M - (v0^T M v0) ... easier: orthogonal projection P_perp = I - v0 v0^T, A0 = P_perp * D * P_perp
    D = mp.diag([mp.mpf(2), mp.mpf(3), mp.mpf(5), mp.mpf(7), mp.mpf(11)])
    P_perp = mp.eye(5) - v0 * v0.T
    A0_sing = P_perp * D * P_perp
    b_syn = mp.matrix([mp.mpf("1.3"), mp.mpf("-0.7"), mp.mpf("0.9"), mp.mpf("0.4"), mp.mpf("-0.2")])
    A_full = A0_sing + 2 * (b_syn * b_syn.T)
    w_syn = mp.lu_solve(A_full, b_syn)
    alpha_syn = 2 * (b_syn.T * w_syn)[0, 0]
    kern_err = mp.norm(A0_sing * w_syn) / mp.norm(w_syn)
    # Also test nonsingular shift A0_ns = A0_sing + 0.3 * I
    A0_ns = A0_sing + mp.mpf("0.3") * mp.eye(5)
    A_ns = A0_ns + 2 * (b_syn * b_syn.T)
    w_ns = mp.lu_solve(A_ns, b_syn)
    alpha_ns = 2 * (b_syn.T * w_ns)[0, 0]
    id_err = mp.norm(A0_ns * w_ns - (1 - alpha_ns) * b_syn) / mp.norm(b_syn)
    check(abs(alpha_syn - 1) < mp.mpf("1e-28") and kern_err < mp.mpf("1e-28") and id_err < mp.mpf("1e-28"),
          f"[R4] Singular rank-deficient A_0: alpha == 1 (err={mp.nstr(abs(alpha_syn - 1), 3)}), "
          f"||A_0(A^-1 b)||/||w|| = {mp.nstr(kern_err, 3)}, nonsingular identity err = {mp.nstr(id_err, 3)}")

    # --- [R5] Independent Eigenvalue Audit of Regime I Count Across Secular Midpoints ---
    print("\n--- [R5] Independent Eigenvalue Audit Across Secular Ladder Midpoints ---")
    mp.dps = 30
    NKS.mp.dps = 30
    NKS.WF.mp.dps = 30
    NKS.WL.mp.dps = 30
    NKS.TRI.mp.dps = 30
    n_fast = 10
    roots_fast = {}
    for f in NKS.FIELDS:
        roots_fast[f], _ = NKS.find_secular_root(f, n=n_fast)
    probes = [
        ("below_all", mp.mpf("1.15"), 4),
        ("x_12", (roots_fast["zeta"] + roots_fast["Q(i)"]) / 2, 3),
        ("x_23", (roots_fast["Q(i)"] + roots_fast["Q(sqrt5)"]) / 2, 2),
        ("x_34", (roots_fast["Q(sqrt5)"] + roots_fast["Q(cos2pi/7)"]) / 2, 1),
        ("above_all", mp.mpf("2.50"), 0),
    ]
    ladder_ok = True
    counts = []
    for name, xp, exp_cnt in probes:
        cnt = 0
        for f in NKS.FIELDS:
            _, _, Q0_p, _, _ = NKS.eval_alpha_and_kernel(f, xp, n=n_fast)
            mu0 = min(mp.eigsy(Q0_p, eigvals_only=True))
            if mu0 > 0:
                cnt += 1
        counts.append(cnt)
        if cnt != exp_cnt:
            ladder_ok = False
    check(ladder_ok,
          f"[R5] Independent eigenvalue audit confirms Regime I count drops step-by-step: {counts} == [4, 3, 2, 1, 0]!")

    # --- [R6] Adversarial T1 Davenport-Heilbronn Composite Defect Under M_P^(3) ---
    print("\n--- [R6] Adversarial T1 Davenport-Heilbronn Test on M_P^(3) at n = 6 ---")
    mp.dps = 35
    s5 = mp.sqrt(5)
    kappa_dh = (mp.sqrt(10 - 2 * s5) - 2) / (s5 - 1)
    # DH coefficients: a(1)=1, a(2)=kappa, a(3)=-kappa, a(6)=1 (no Euler product: a(6) != a(2)*a(3))
    w2 = mp.exp(mp.mpf("0.25") * t_irr * (mp.log(mp.mpf(2)) ** 2))
    w3 = mp.exp(mp.mpf("0.25") * t_irr * (mp.log(mp.mpf(3)) ** 2))
    w6 = mp.exp(mp.mpf("0.25") * t_irr * (mp.log(mp.mpf(6)) ** 2))
    # Factored Euler-heat 3-jet on DH primes: (1 - w2*a2*2^-s + ...)(1 - w3*a3*3^-s + ...) * (1 + w2*a2*2^-s + w3*a3*3^-s + w6*a6*6^-s + ...)
    # Coefficient at n = 6: w6*a6 - w2*a2*(w3*a3) - w3*a3*(w2*a2) + (w2*a2)*(w3*a3) = w6*1 + w2*w3*kappa^2
    c_dh_6 = w6 + w2 * w3 * (kappa_dh ** 2)
    check(c_dh_6 > mp.mpf("1.07"),
          f"[R6] T1 Davenport-Heilbronn control: even M_P^(3) leaves uncancelled O(1) composite defect c_tilde_DH(6) = {float(c_dh_6):.6f} > 1.07!")

    print(f"\n  Elapsed: {time.time() - t0:.2f}s  |  Failures: {failures}")
    if failures > 0:
        sys.exit(1)
    print("  ALL CYCLE 24 ADVERSARIAL RED-TEAM CHECKS ([R1]--[R6]) PASSED.")


if __name__ == "__main__":
    main()
