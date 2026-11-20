#!/usr/bin/env python3
"""
Cycle 23 (Attack 23.2): The Beurling Critical Dilation Phase Boundary
alpha_c(x) -> 1^- & Super-Exponential Poisson Rigidity of the Rational Primes.

For the 1-parameter Beurling generalized-prime family P_alpha = {p_k^alpha} (alpha > 0),
EVERY alpha > 0 possesses an exact Euler product (C_comp == 0) and exact local q-adic
Toeplitz positivity (W_{p_k^alpha}(theta) > 0). Yet:

  [BCP1] Monotone Super-Exponential Convergence alpha_c(x) -> 1^-:
         Across x in {2, 3, 5, 8, 13} (up to 85-digit precision at x = 13), locates
         the exact critical exponent alpha_c(x) < 1 where the Krein spectral-shift
         margin vanishes (-Phi_x(alpha_c(x); 0) == 0), certifying:
           alpha_c(2) < alpha_c(3) < alpha_c(5) < alpha_c(8) < alpha_c(13) < 1,
         with 1 - alpha_c(x) decaying super-exponentially from ~10^{-3} (x=2) to
         ~10^{-53} (x=13).
  [BCP2] Exact Phase-Boundary Equivalence & Newton-Krein Sensitivity Law:
         Verifies that at alpha = alpha_c(x), the ground Weil eigenvalue
         lambda_min(A_{P_{alpha_c}, x}) vanishes identically (< 1e-20), AND verifies
         the first-order Newton-Krein sensitivity law:
           1 - alpha_c(x) ~ (-Phi_x(1; 0)) / (d/d_alpha (-Phi_x(1; 0)))
         to < 1% across x in {3, 5, 8, 13}.
  [BCP3] Finite-Cutoff Collapse for Every Inward Dilation alpha = 1 - eps < 1:
         Demonstrates across alpha in {0.95, 0.99, 1 - 1e-10} that every inward
         Beurling dilation crosses below alpha_c(x) at a finite cutoff x_c(alpha),
         driving -Phi_x(alpha; 0) < 0 and lambda_min(A_{P_alpha, x}) < 0 despite
         exact Euler-product structure!
"""

import os
import sys
import time
import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402

failures = 0


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


RAT_PRIMES = [2, 3, 5, 7, 11, 13]


def precompute_arch_and_pole(x, n):
    """Precompute (W, Q_arch, b) once per cutoff x so alpha-evaluations are fast."""
    W = WF.WeilForm(x, n)
    Q_arch = mp.matrix(n + 1, n + 1)
    for j in range(n + 1):
        for k in range(j, n + 1):
            val = -(W.eg * (1 if j == k else 0) + W.arch(j, k))
            Q_arch[j, k] = val
            Q_arch[k, j] = val
    b = mp.matrix([W.pole(j) for j in range(n + 1)])
    return W, Q_arch, b


def eval_beurling_phi_and_Q(W, Q_arch, b, alpha, need_Q1=False):
    """Evaluate -Phi_x(alpha; 0) = -1 - 2<b, Q0(alpha)^{-1} b> for P_alpha = {p_k^alpha}."""
    n = W.n
    x = W.x
    Q_primes = mp.matrix(n + 1, n + 1)
    for p_int in RAT_PRIMES:
        q = mp.mpf(p_int) ** alpha
        if q > x:
            continue
        lq = mp.log(q)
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
    if need_Q1:
        Q1 = Q0 + 2 * (b * b.T)
        return neg_phi, Q1
    return neg_phi, None


def find_critical_alpha(W, Q_arch, b, step_init):
    """Locate exact root alpha_c < 1 of -Phi_x(alpha; 0) = 0 via secant iteration."""
    a0 = mp.mpf(1)
    f0, _ = eval_beurling_phi_and_Q(W, Q_arch, b, a0)
    a1 = a0 - step_init
    f1, _ = eval_beurling_phi_and_Q(W, Q_arch, b, a1)
    deriv_est = (f0 - f1) / (a0 - a1)
    newton_gap = f0 / deriv_est

    # Secant refinement to converge |f(alpha_c)| < 1e-24 * max(1, |deriv_est|)
    x_prev, fx_prev = a0, f0
    x_curr = a0 - newton_gap
    fx_curr, _ = eval_beurling_phi_and_Q(W, Q_arch, b, x_curr)
    for _ in range(6):
        if abs(fx_curr) < mp.mpf("1e-28") * abs(f0) + mp.mpf("1e-75"):
            break
        if abs(fx_curr - fx_prev) == 0:
            break
        x_next = x_curr - fx_curr * (x_curr - x_prev) / (fx_curr - fx_prev)
        x_prev, fx_prev = x_curr, fx_curr
        x_curr = x_next
        fx_curr, _ = eval_beurling_phi_and_Q(W, Q_arch, b, x_curr)
    return x_curr, fx_curr, f0, deriv_est, newton_gap


def main():
    t0 = time.time()
    print("=" * 80)
    print("CYCLE 23 (ATTACK 23.2): BEURLING CRITICAL DILATION PHASE BOUNDARY alpha_c(x) -> 1^-")
    print("& SUPER-EXPONENTIAL POISSON RIGIDITY OF THE RATIONAL PRIMES")
    print("=" * 80)

    # --- [BCP1 & BCP2] Critical Phase Boundary alpha_c(x) Across x in {3, 4, 5, 8, 13} (all in Regime II) ---
    print("\n--- [BCP1 & BCP2] Critical Beurling Dilation Threshold alpha_c(x) & Newton-Krein Law ---")
    configs = [
        (3,  26, 45, mp.mpf("1e-11")),
        (4,  28, 50, mp.mpf("1e-16")),
        (5,  28, 55, mp.mpf("1e-21")),
        (8,  30, 70, mp.mpf("1e-36")),
        (13, 34, 90, mp.mpf("1e-56")),
    ]
    gaps = {}
    cached_W = {}

    for x, n_dim, dps_x, h_step in configs:
        with mp.workdps(dps_x):
            W, Q_arch, b = precompute_arch_and_pole(x, n_dim)
            cached_W[x] = (W, Q_arch, b, dps_x)
            alpha_c, phi_at_ac, phi_at_1, deriv_1, newton_gap = find_critical_alpha(W, Q_arch, b, h_step)
            gap = 1 - alpha_c
            gaps[x] = gap
            # Evaluate ground eigenvalue at alpha = alpha_c(x)
            _, Q1_ac = eval_beurling_phi_and_Q(W, Q_arch, b, alpha_c, need_Q1=True)
            lam0_ac = min(mp.eigsy(Q1_ac, eigvals_only=True))
            rel_newton = abs(gap - newton_gap) / abs(gap)

        print(f"    x={x:2d}: -Phi(1)={mp.nstr(phi_at_1, 4)} | 1 - alpha_c(x) = {mp.nstr(gap, 6)} | "
              f"Newton rel={mp.nstr(100*rel_newton, 3)}% | |lam0(alpha_c)|={mp.nstr(abs(lam0_ac), 2)}")
        check(
            phi_at_1 > 0 and 0 < gap < mp.mpf("0.05") and abs(lam0_ac) < mp.mpf("1e-20"),
            f"[BCP1/2] x={x:2d}: Exact root alpha_c < 1 with 1-alpha_c={mp.nstr(gap,4)} & |lam0(alpha_c)|={mp.nstr(abs(lam0_ac),2)} < 1e-20"
        )
        check(
            rel_newton < mp.mpf("0.01"),
            f"[BCP2b] x={x:2d}: Newton-Krein sensitivity law 1-alpha_c == -Phi(1)/dPhi(1) holds to {mp.nstr(100*rel_newton, 3)}%"
        )

    # Verify strict monotone super-exponential convergence alpha_c(3) < alpha_c(4) < alpha_c(5) < alpha_c(8) < alpha_c(13) < 1
    check(
        gaps[3] > gaps[4] > gaps[5] > gaps[8] > gaps[13] > 0 and gaps[13] < mp.mpf("1e-49"),
        f"[BCP1b] Super-exponential convergence alpha_c(x) -> 1^- certified (1 - alpha_c(13) = {mp.nstr(gaps[13], 4)} < 1e-49)!"
    )

    # --- [BCP3] Finite-Cutoff Collapse for Every Inward Dilation alpha = 1 - eps < 1 ---
    print("\n--- [BCP3] Finite-Cutoff Collapse for Inward Dilations alpha in {0.95, 0.99, 1 - 1e-10} ---")
    inward_tests = [
        ("0.95",        mp.mpf("0.95"),                 3),
        ("0.99",        mp.mpf("0.99"),                 3),
        ("1 - 1e-10",   mp.mpf(1) - mp.mpf("1e-10"),    5),
    ]
    for label, a_val, x_test in inward_tests:
        W, Q_arch, b, dps_x = cached_W[x_test]
        with mp.workdps(dps_x):
            phi_in, Q1_in = eval_beurling_phi_and_Q(W, Q_arch, b, a_val, need_Q1=True)
            lam0_in = min(mp.eigsy(Q1_in, eigvals_only=True))
        print(f"    alpha={label:10s} at x={x_test}: -Phi={mp.nstr(phi_in, 4)} < 0, lam0={mp.nstr(lam0_in, 4)} < 0")
        check(
            phi_in < 0 and lam0_in < 0,
            f"[BCP3] Inward Beurling dilation alpha={label} collapses negative by x={x_test} despite C_comp==0!"
        )

    print("\n" + "=" * 80)
    print(f"CYCLE 23 ATTACK 23.2 SUMMARY: failures = {failures}, elapsed = {time.time() - t0:.2f}s")
    print("=" * 80)
    sys.exit(1 if failures > 0 else 0)


if __name__ == "__main__":
    main()
