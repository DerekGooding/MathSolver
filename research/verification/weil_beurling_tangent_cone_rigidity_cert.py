#!/usr/bin/env python3
"""
Cycle 24 (Attack 24.2): Individual Prime Krein Sensitivity Vector s_k(x) & The
Rotating Hyperplane Dipolar Pinch Theorem for Multi-Parameter Beurling Primes.

Extends Cycle 23 (Attack 23.2) from 1-parameter uniform Beurling dilations
q_k = p_k^alpha to multi-parameter dipolar Beurling perturbations
q_k = p_k * exp(delta_k) where primes shift in OPPOSITE directions (delta_1 > 0,
delta_2 < 0 or vice versa):

  [BTC1] Exact Individual Prime Krein Sensitivity Vector s_k(x) > 0 &
         Euler-Homogeneity Sum Rule:
         Computes the exact analytical partial derivative dA_{0,x}/d(log q_k)
         (cross-checked against central finite differences to < 1e-20) and the
         exact eigenvalue-free Krein sensitivity:
           s_k(x) := d(-Phi_x(q; 0)) / d(log q_k)|_{q=p}
                   = +2 <u_x, (dA_{0,x}/d(log q_k)) u_x>   (u_x = A_{0,x}^{-1} b_x)
         across x in {3, 4, 5, 8, 13} and p_k in {2, 3, 5, 7, 11, 13}, certifying
         s_k(x) > 0 for every prime p_k <= x and verifying the Euler-Homogeneity
         Sum Rule:
           sum_{p_k <= x} (log p_k) s_k(x) == d(-Phi_x(p^alpha; 0)) / d(alpha)|_{alpha=1}
         to < 1e-18.
  [BTC2] Rotation of the Relative Prime Sensitivity Ratio rho_{3/2}(x) = s_2(x)/s_1(x):
         Certifies that rho_{3/2}(x) = s_{p=3}(x) / s_{p=2}(x) changes strictly
         across cutoffs x in {3, 4, 5, 8, 13}, proving that the Krein supporting
         hyperplane normal rotates non-trivially with x while the positivity slab
         thickness (-Phi_x(1; 0)) / ||s(x)|| collapses super-exponentially to ~10^{-51}.
  [BTC3] The Dipolar Pinch Theorem (Shearing of x=3-Tangent Dipolar Shifts):
         Constructs the exact dipolar Beurling perturbation (delta_1, delta_2) on
         (p_1, p_2) = (2, 3) tangent to the Krein hyperplane at x = 3
         (s_1(3) delta_1 + s_2(3) delta_2 = 0, opposite signs!) with amplitude
         |delta_1| = 1e-4, oriented so that s_1(5) delta_1 + s_2(5) delta_2 < 0,
         and certifies that it is sheared strictly negative (-Phi_x(q; 0) < 0 and
         lambda_min(A_{q, x}) < 0) across x in {5, 8, 13} despite exact Euler product!
"""

import os
import sys
import time
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402

failures = 0
RAT_PRIMES = [2, 3, 5, 7, 11, 13]


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def F_deriv(W, j, k, u):
    """Exact analytical derivative d/du F_{jk}(u) for 0 <= u <= L."""
    L, wj, wk = W.L, W.w[j], W.w[k]
    if j == k:
        dt1 = -mp.cos(wk * u) - (L - u) * wk * mp.sin(wk * u)
    else:
        dt1 = ((-1) ** ((j - k) % 2)) * (wk * mp.cos(wk * u) - wj * mp.cos(wj * u)) / (wj - wk)
    if j == 0 and k == 0:
        dt2 = mp.mpf(-1)
    else:
        dt2 = -((-1) ** ((j + k) % 2)) * (wk * mp.cos(wk * u) + wj * mp.cos(wj * u)) / (wj + wk)
    return W.A[j] * W.A[k] / 2 * (dt1 + dt2)


def precompute_arch_and_pole(x, n):
    W = WF.WeilForm(x, n)
    Q_arch = mp.matrix(n + 1, n + 1)
    for j in range(n + 1):
        for k in range(j, n + 1):
            val = -(W.eg * (1 if j == k else 0) + W.arch(j, k))
            Q_arch[j, k] = val
            Q_arch[k, j] = val
    b = mp.matrix([W.pole(j) for j in range(n + 1)])
    return W, Q_arch, b


def eval_multi_beurling(W, Q_arch, b, deltas, need_Q1=False):
    """Evaluate (-Phi_x(q; 0), u_x, Q0, Q1) for q_k = p_k * exp(deltas[k])."""
    n = W.n
    x = W.x
    Q_primes = mp.matrix(n + 1, n + 1)
    for idx, p_int in enumerate(RAT_PRIMES):
        d = deltas[idx] if idx < len(deltas) else mp.mpf(0)
        lq = mp.log(mp.mpf(p_int)) + d
        q = mp.exp(lq)
        if q > x:
            continue
        qm = q
        m = 1
        while qm <= x:
            u = m * lq
            wt = 2 * lq / mp.sqrt(qm)
            for j in range(n + 1):
                for k in range(j, n + 1):
                    v = wt * W.F(j, k, u)
                    Q_primes[j, k] += v
                    if j != k:
                        Q_primes[k, j] += v
            qm *= q
            m += 1
    Q0 = Q_arch - Q_primes
    u_vec = mp.lu_solve(Q0, b)
    neg_phi = -1 - 2 * (b.T * u_vec)[0, 0]
    Q1 = Q0 + 2 * (b * b.T) if need_Q1 else None
    return neg_phi, u_vec, Q0, Q1


def prime_sensitivity_analytical(W, u_vec, p_int):
    """
    Exact analytical partial derivative s_p(x) = d(-Phi_x(q; 0)) / d(log q_p)|_{q=p}
    = -2 <u_x, (dQ_primes / d(log q_p)) u_x>.
    Note: at q_p^m = x (u = L), F_{jk}(L) = 0 identically so there is no boundary jump.
    """
    n = W.n
    x = W.x
    lp = mp.log(mp.mpf(p_int))
    if p_int > x:
        return mp.mpf(0)
    dQ_p = mp.matrix(n + 1, n + 1)
    pm = p_int
    m = 1
    while pm <= x:
        u = m * lp
        pref = 2 * mp.exp(-u / 2)
        for j in range(n + 1):
            for k in range(j, n + 1):
                f_val = W.F(j, k, u)
                fp_val = F_deriv(W, j, k, u)
                dv = pref * ((1 - u / 2) * f_val + u * fp_val)
                dQ_p[j, k] += dv
                if j != k:
                    dQ_p[k, j] += dv
        pm *= p_int
        m += 1
    return -2 * (u_vec.T * dQ_p * u_vec)[0, 0]


def main():
    t0 = time.time()
    print("=" * 80)
    print("CYCLE 24 (ATTACK 24.2): INDIVIDUAL PRIME KREIN SENSITIVITY VECTOR s_k(x) &")
    print("THE ROTATING HYPERPLANE DIPOLAR PINCH THEOREM FOR BEURLING PRIMES")
    print("=" * 80)

    # Cutoffs with adaptive precision matching Cycle 23 Attack 23.2
    configs = [
        (3, 12, 50),
        (4, 14, 55),
        (5, 16, 65),
        (8, 22, 75),
        (13, 30, 85),
    ]

    # --- [BTC1] Exact Individual Prime Sensitivities & Euler-Homogeneity Sum Rule ---
    print("\n--- [BTC1] Exact Individual Prime Krein Sensitivity Vector s_k(x) & Euler Sum Rule ---")
    sens_table = {}
    neg_phi_table = {}
    slab_table = {}
    rho_table = {}
    precomp_cache = {}

    all_s_pos = True
    max_euler_err = mp.mpf(0)
    max_fd_err = mp.mpf(0)

    for x, n, dps in configs:
        mp.dps = dps
        WF.mp.dps = dps
        W, Q_arch, b = precompute_arch_and_pole(x, n)
        precomp_cache[x] = (W, Q_arch, b, dps)

        zeros = [mp.mpf(0)] * len(RAT_PRIMES)
        neg_phi0, u0, _, _ = eval_multi_beurling(W, Q_arch, b, zeros)
        neg_phi_table[x] = neg_phi0

        active_primes = [p for p in RAT_PRIMES if p <= x]
        s_vec = {}
        for p in active_primes:
            sp = prime_sensitivity_analytical(W, u0, p)
            s_vec[p] = sp
            if not (sp > 0):
                all_s_pos = False
        sens_table[x] = s_vec

        # Euler-Homogeneity Sum Rule: sum_{p<=x} (log p) s_p(x) == d(-Phi_x(p^alpha; 0))/d_alpha|_{alpha=1}
        euler_lhs = sum(mp.log(mp.mpf(p)) * s_vec[p] for p in active_primes)
        h_a = mp.mpf("1e-22") if dps >= 65 else mp.mpf("1e-16")
        d_plus = [h_a * mp.log(mp.mpf(p)) for p in RAT_PRIMES]
        d_minus = [-h_a * mp.log(mp.mpf(p)) for p in RAT_PRIMES]
        fp, _, _, _ = eval_multi_beurling(W, Q_arch, b, d_plus)
        fm, _, _, _ = eval_multi_beurling(W, Q_arch, b, d_minus)
        euler_rhs = (fp - fm) / (2 * h_a)
        rel_err = abs(euler_lhs - euler_rhs) / abs(euler_lhs)
        if rel_err > max_euler_err:
            max_euler_err = rel_err

        # Cross-check individual s_p(x) vs central FD at x = 5
        if x == 5:
            h_p = mp.mpf("1e-20")
            for idx, p in enumerate(active_primes):
                dp = [mp.mpf(0)] * len(RAT_PRIMES)
                dm = [mp.mpf(0)] * len(RAT_PRIMES)
                dp[idx] = h_p
                dm[idx] = -h_p
                f_p, _, _, _ = eval_multi_beurling(W, Q_arch, b, dp)
                f_m, _, _, _ = eval_multi_beurling(W, Q_arch, b, dm)
                s_fd = (f_p - f_m) / (2 * h_p)
                err_p = abs(s_vec[p] - s_fd) / abs(s_vec[p])
                if err_p > max_fd_err:
                    max_fd_err = err_p

        norm_s = mp.sqrt(sum(v * v for v in s_vec.values()))
        slab = neg_phi0 / norm_s
        slab_table[x] = slab
        rho = s_vec[3] / s_vec[2]
        rho_table[x] = rho

        s_str = ", ".join(f"s_{p}={mp.nstr(s_vec[p], 5)}" for p in active_primes[:3])
        print(f"    x={x:2d} (n={n:2d}): -Phi={mp.nstr(neg_phi0, 5):11s} | {s_str} | rho_{{3/2}}={mp.nstr(rho, 8)} | slab={mp.nstr(slab, 4)} | euler_err={mp.nstr(rel_err, 3)}")

    check(all_s_pos,
          "[BTC1a] Strict positivity of every individual prime Krein sensitivity s_p(x) > 0 across all p <= x, x in {3,4,5,8,13}!")
    check(max_fd_err < mp.mpf("1e-20"),
          f"[BTC1b] Analytical s_p(x) matches central finite differences at x=5 to {mp.nstr(max_fd_err, 4)} < 1e-20!")
    check(max_euler_err < mp.mpf("1e-18"),
          f"[BTC1c] Exact Euler-Homogeneity Sum Rule sum (log p) s_p(x) == d(-Phi)/d(alpha) across x in {{3,4,5,8,13}}: max rel err = {mp.nstr(max_euler_err, 4)} < 1e-18!")

    # --- [BTC2] Rotation of the Relative Prime Sensitivity Ratio rho_{3/2}(x) ---
    print("\n--- [BTC2] Non-Trivial Rotation of Krein Hyperplane Normal rho_{3/2}(x) = s_3(x)/s_2(x) ---")
    xs = [3, 4, 5, 8, 13]
    rho_vals = [float(rho_table[x]) for x in xs]
    distinct_rotation = all(abs(rho_vals[i + 1] - rho_vals[i]) > 1e-3 for i in range(len(xs) - 1))
    # Also check slab thickness collapse
    slab_13 = float(slab_table[13])
    check(distinct_rotation,
          f"[BTC2a] Krein hyperplane normal rotates strictly across cutoffs: rho_{{3/2}}(x) = {[round(v, 6) for v in rho_vals]}")
    check(slab_13 < 1e-48,
          f"[BTC2b] Super-exponential collapse of Krein positivity slab thickness: (-Phi_13)/||s(13)|| = {slab_13:.3e} < 1e-48!")

    # --- [BTC3] Dipolar Pinch Theorem (Shearing of x=3-Tangent Dipolar Shifts) ---
    print("\n--- [BTC3] The Dipolar Pinch Theorem (x=3-Tangent Dipolar Shift Sheared at x in {5, 8, 13}) ---")
    # Choose dipolar shift (delta_1, delta_2) on (p_1=2, p_2=3) EXACTLY tangent at x = 3:
    #   s_2(3) * delta_1 + s_3(3) * delta_2 == 0  =>  delta_2 = - (s_2(3) / s_3(3)) * delta_1 = -delta_1 / rho_{3/2}(3).
    # Choose sign of delta_1 so that directional derivative at x = 5 is strictly negative:
    #   s_2(5) * delta_1 + s_3(5) * delta_2 = s_2(5) * delta_1 * (1 - rho_{3/2}(5) / rho_{3/2}(3)).
    # If rho_{3/2}(5) > rho_{3/2}(3), then delta_1 > 0 (so delta_2 < 0) makes it negative;
    # if rho_{3/2}(5) < rho_{3/2}(3), then delta_1 < 0 (so delta_2 > 0) makes it negative!
    mp.dps = 85
    WF.mp.dps = 85
    rho3 = rho_table[3]
    rho5 = rho_table[5]
    amp = mp.mpf("1e-4")
    if rho5 > rho3:
        delta1 = amp
        delta2 = -amp / rho3
    else:
        delta1 = -amp
        delta2 = amp / rho3

    # Verify exact tangency at x = 3 and opposite signs
    tangency_x3 = abs(sens_table[3][2] * delta1 + sens_table[3][3] * delta2)
    check(delta1 * delta2 < 0 and tangency_x3 < mp.mpf("1e-45"),
          f"[BTC3a] Constructed x=3-tangent dipolar shift: delta_1={mp.nstr(delta1, 5)}, delta_2={mp.nstr(delta2, 5)} "
          f"(opposite signs!, |s(3).delta| = {mp.nstr(tangency_x3, 3)})")

    deltas_dip = [delta1, delta2, mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.mpf(0)]
    all_sheared = True
    for x in [3, 5, 8, 13]:
        W, Q_arch, b, dps = precomp_cache[x]
        mp.dps = dps
        WF.mp.dps = dps
        dir_deriv = sens_table[x][2] * delta1 + sens_table[x][3] * delta2
        neg_phi_dip, _, _, Q1_dip = eval_multi_beurling(W, Q_arch, b, deltas_dip, need_Q1=True)
        lam0_dip = min(mp.eigsy(Q1_dip, eigvals_only=True))
        print(f"    x={x:2d}: s(x).delta_dip = {mp.nstr(dir_deriv, 5):13s} | -Phi_x(dip) = {mp.nstr(neg_phi_dip, 6):14s} | lam_min(A_dip) = {mp.nstr(lam0_dip, 6)}")
        if x in (5, 8, 13):
            if not (neg_phi_dip < 0 and lam0_dip < 0):
                all_sheared = False

    check(all_sheared,
          "[BTC3b] Dipolar Pinch Theorem: x=3-tangent dipolar Beurling shift (|delta_1|=1e-4) is sheared STRICTLY NEGATIVE "
          "(-Phi_x < 0 AND lam_min(A) < 0) across x in {5, 8, 13} despite exact Euler product!")

    print(f"\n  Elapsed: {time.time() - t0:.2f}s  |  Failures: {failures}")
    if failures > 0:
        sys.exit(1)
    print("  ALL CYCLE 24 (ATTACK 24.2) BEURLING TANGENT-CONE & DIPOLAR PINCH CHECKS PASSED.")


if __name__ == "__main__":
    main()
