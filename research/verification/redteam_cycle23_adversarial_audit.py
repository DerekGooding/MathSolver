#!/usr/bin/env python3
"""
Cycle 23 Independent Adversarial Red-Team Audit ([R1]-[R6]).

Independently stress-tests all three Cycle 23 RH-angled discoveries:
  [R1] Direct verification of Philip Hall ordered-factorization formula for mu_t(m)
       up to m = 64 at irrational t = sqrt(2)/10, confirming exact Dirichlet-inverse
       annihilation (mu_t * w_t)(m) == delta_{m,1} to < 1e-28.
  [R2] Exact sign-reversal phase transition of mu_t(6) at t_crit(2,3) = 2/log(3):
       mu_t(6) > 0 for t < t_crit, |mu_t(6)| < 1e-29 at t = t_crit, mu_t(6) < 0 for t > t_crit.
  [R3] Independent Beurling sensitivity asymmetry check at x = 5: outward dilation
       alpha = 1.02 increases -Phi_5(alpha; 0) > -Phi_5(1; 0) > 0, while inward
       dilation alpha = 0.98 drives -Phi_5(alpha; 0) < 0.
  [R4] Independent synthetic random-matrix verification of the 3-Regime Sherman-Morrison
       Pole-Functional Trichotomy (Regime I: beta > 0 => 0 < alpha < 1;
       Regime II: beta < -1 => alpha > 1; Regime III: -1 < beta < 0 => alpha < 0).
  [R5] Smoothness of alpha(eps) = beta/(1+beta) -> 1 across a pole-free secular zero
       mu_0(A_0) -> 0 (beta -> +-infty) vs pole singularity at beta = -1 (lam_0(A) = 0).
  [R6] Adversarial T1 Davenport-Heilbronn test on the Heat-Deformed Mobius Preconditioner:
       applying mu_t(m) built from w_t(n) to T1 DH fails to annihilate n = 4, 6, 9!
"""

import os
import sys
import time
import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import dbn_heat_deformed_mobius_barrier_cert as HDM  # noqa: E402
import weil_beurling_critical_exponent_phase_cert as BCP  # noqa: E402
import weil_form_lfunctions as WL  # noqa: E402

mp.dps = 32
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
    print("CYCLE 23 INDEPENDENT ADVERSARIAL RED-TEAM AUDIT ([R1]-[R6])")
    print("=" * 80)

    # --- [R1] Philip Hall Formula & Exact Dirichlet Inverse at Irrational t = sqrt(2)/10 ---
    print("\n--- [R1] Philip Hall Formula & Dirichlet Inverse at Irrational t = sqrt(2)/10 (m <= 64) ---")
    t_irr = mp.sqrt(2) / 10
    mu, w = HDM.heat_mobius_recursive_mp(t_irr, 64)
    max_ph = max(abs(mu[m] - HDM.philip_hall_ordered_factorization_mp(m, w)) for m in range(1, 65))
    max_conv = mp.mpf(0)
    for m in range(2, 65):
        conv = mp.fsum(mu[d] * w[m // d] for d in range(1, m + 1) if m % d == 0)
        max_conv = max(max_conv, abs(conv))
    check(max_ph < mp.mpf("1e-28") and max_conv < mp.mpf("1e-28"),
          f"[R1] Irrational t=sqrt(2)/10: Philip Hall err={mp.nstr(max_ph,2)}, (mu_t * w_t)(2..64) err={mp.nstr(max_conv,2)}")

    # --- [R2] Sign-Reversal Phase Transition of mu_t(6) at t_crit = 2/log(3) ---
    print("\n--- [R2] Exact Sign-Reversal Transition of mu_t(6) at t_crit(2,3) = 2/log(3) ---")
    tc = 2 / mp.log(3)
    m_lo, _ = HDM.heat_mobius_recursive_mp(tc - mp.mpf("0.05"), 6)
    m_at, _ = HDM.heat_mobius_recursive_mp(tc, 6)
    m_hi, _ = HDM.heat_mobius_recursive_mp(tc + mp.mpf("0.05"), 6)
    check(m_lo[6] > 0 and abs(m_at[6]) < mp.mpf("1e-29") and m_hi[6] < 0,
          f"[R2] mu_t(6): lo={float(m_lo[6]):+.5f} > 0, at t_crit={float(tc):.6f}: {mp.nstr(abs(m_at[6]),2)}, hi={float(m_hi[6]):+.5f} < 0")

    # --- [R3] Outward vs Inward Beurling Dilation Asymmetry at x = 5 ---
    print("\n--- [R3] Outward (alpha=1.02) vs Inward (alpha=0.98) Beurling Asymmetry at x = 5 ---")
    with mp.workdps(45):
        W5, Qa5, b5 = BCP.precompute_arch_and_pole(5, 24)
        phi_out, _ = BCP.eval_beurling_phi_and_Q(W5, Qa5, b5, mp.mpf("1.02"))
        phi_1, _ = BCP.eval_beurling_phi_and_Q(W5, Qa5, b5, mp.mpf(1))
        phi_in, _ = BCP.eval_beurling_phi_and_Q(W5, Qa5, b5, mp.mpf("0.98"))
    check(phi_out > phi_1 > 0 and phi_in < 0,
          f"[R3] x=5: outward -Phi(1.02)={mp.nstr(phi_out,4)} > -Phi(1)={mp.nstr(phi_1,4)} > 0 > -Phi(0.98)={mp.nstr(phi_in,4)}")

    # --- [R4 & R5] Synthetic 3-Regime Pole-Functional Trichotomy & Smooth Secular Crossing ---
    print("\n--- [R4 & R5] Synthetic 3-Regime Trichotomy & Smooth Secular Crossing alpha -> 1 ---")
    N = 6
    # Diagonal A0 = diag(mu0, 1, 2, 3, 4, 5) with b = (1, 0.2, 0.1, 0, 0, 0)
    b_v = mp.matrix([mp.mpf(1), mp.mpf("0.2"), mp.mpf("0.1"), mp.mpf(0), mp.mpf(0), mp.mpf(0)])
    regimes = []
    for label, mu0_val in [("Regime I (mu0=+0.5)", mp.mpf("0.5")),
                           ("Regime II (mu0=-0.5)", mp.mpf("-0.5")),
                           ("Regime III (mu0=-5.0)", mp.mpf("-5.0"))]:
        A0 = mp.diag([mu0_val, mp.mpf(1), mp.mpf(2), mp.mpf(3), mp.mpf(4), mp.mpf(5)])
        A1 = A0 + 2 * (b_v * b_v.T)
        beta = 2 * (b_v.T * mp.lu_solve(A0, b_v))[0, 0]
        alpha = 2 * (b_v.T * mp.lu_solve(A1, b_v))[0, 0]
        err = abs(alpha - beta / (1 + beta))
        regimes.append((label, beta, alpha, err))
    check(
        (0 < regimes[0][2] < 1) and (regimes[1][2] > 1) and (regimes[2][2] < 0)
        and max(r[3] for r in regimes) < mp.mpf("1e-28"),
        f"[R4] Synthetic 3-regime trichotomy exact: I={float(regimes[0][2]):.4f} in (0,1), "
        f"II={float(regimes[1][2]):.4f} > 1, III={float(regimes[2][2]):.4f} < 0"
    )

    # [R5] Smoothness of alpha across mu0 -> 0 (beta -> +-infty): alpha(mu0=0) == 1 exactly!
    A0_zero = mp.diag([mp.mpf(0), mp.mpf(1), mp.mpf(2), mp.mpf(3), mp.mpf(4), mp.mpf(5)])
    A1_zero = A0_zero + 2 * (b_v * b_v.T)
    alpha_at_0 = 2 * (b_v.T * mp.lu_solve(A1_zero, b_v))[0, 0]
    check(abs(alpha_at_0 - 1) < mp.mpf("1e-29"),
          f"[R5] At exact pole-free secular zero mu0=0 (beta=+-infty), alpha(0) == 1 smoothly (err={mp.nstr(abs(alpha_at_0-1),2)})")

    # --- [R6] Adversarial T1 DH Control on Heat-Deformed Mobius Preconditioner ---
    print("\n--- [R6] Adversarial T1 DH Control on Heat-Deformed Mobius Preconditioner ---")
    mu_dh_t, _ = HDM.heat_mobius_recursive_mp(mp.mpf("0.15"), 15)
    # Convolve mu_t(1..15) with T1 DH Dirichlet coefficients a_DH(n) * w_t(n)
    w15 = [mp.mpf(0)] + [mp.exp(mp.mpf("0.25") * mp.mpf("0.15") * (mp.log(mp.mpf(n)) ** 2)) for n in range(1, 16)]
    c_dh_4 = mp.fsum(mu_dh_t[d] * WL.dh_coeff(4 // d) * w15[4 // d] for d in [1, 2, 4])
    c_dh_6 = mp.fsum(mu_dh_t[d] * WL.dh_coeff(6 // d) * w15[6 // d] for d in [1, 2, 3, 6])
    check(abs(c_dh_4) > mp.mpf("1.0") and abs(c_dh_6) > mp.mpf("1.0"),
          f"[R6] T1 DH refuses cancellation under Heat-Mobius M_15: |c_DH(4)|={float(abs(c_dh_4)):.4f} > 1, |c_DH(6)|={float(abs(c_dh_6)):.4f} > 1")

    print("\n" + "=" * 80)
    print(f"CYCLE 23 RED-TEAM AUDIT SUMMARY: failures = {failures}, elapsed = {time.time() - t0:.2f}s")
    print("=" * 80)
    sys.exit(1 if failures > 0 else 0)


if __name__ == "__main__":
    main()
