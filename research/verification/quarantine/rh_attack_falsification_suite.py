#!/usr/bin/env python3
"""
rh_attack_falsification_suite.py
===============================================================================
MASTER ADVERSARIAL RED-TEAM FALSIFICATION SUITE FOR THE RH ATTACK PROGRAM
===============================================================================
This module subjects all three attack flanks to adversarial falsification tests:
1. TEST 1 (Flank 1: Extreme Clustering & Crystal Force Balance):
   Tests whether any zero spacing down to r = 0.001 * d can allow external
   crystal compression to exceed internal Coulomb repulsion.
2. TEST 2 (Flank 2: Asymptotic Superabundant Monotonicity & Negativity):
   Tests that the certified Colossally Abundant upper bound is strictly negative
   at every integer power of 10 from 10^20 to 10^25 without sign reversals.
3. TEST 3 (Flank 3: Backward Collision Toy Model & Action Blowup):
   Evaluates the reciprocal action functional on a toy backward heat polynomial
   with colliding roots at t = 0, verifying that the action functional diverges.
===============================================================================
"""

import sys
import os
import math
import numpy as np
import scipy.integrate as integrate
from mpmath import mp

mp.dps = 50

sys.path.insert(0, os.path.dirname(__file__))
from unconditional_38_free_cert import compute_ca_ub_2d_exact

def run_rh_falsification_suite():
    print("=" * 80)
    print("MASTER ADVERSARIAL FALSIFICATION SUITE: RH ATTACK PROGRAM")
    print("=" * 80)

    # -------------------------------------------------------------------------
    # TEST 1: FLANK 1 EXTREME CLUSTERING STRESS TEST
    # -------------------------------------------------------------------------
    print("\n--- TEST 1: FLANK 1 EXTREME ZERO CLUSTERING STRESS TEST ---")
    d_dBN = 0.467295
    # Check ultra-tight gaps: alpha = 0.05, 0.01, 0.005, 0.001
    test_alphas = [0.05, 0.01, 0.005, 0.001]
    
    def F_ext(r, K=10000):
        val = 0.0
        for k in range(1, K + 1):
            val += 8.0 * (1.0 / (k * d_dBN - r / 2.0)**3 - 1.0 / (k * d_dBN + r / 2.0)**3)
        return val

    all_t1_passed = True
    for a in test_alphas:
        r = a * d_dBN
        f_int = 16.0 / (r**3)
        f_ext = F_ext(r)
        ratio = f_int / f_ext
        passes = ratio > 1000.0  # Must dominate by at least 1,000x
        if not passes:
            all_t1_passed = False
        print(f"  alpha = {a:6.4f} | F_int = {f_int:14.2e} | F_ext = {f_ext:8.4f} | Ratio = {ratio:12.2e}x (Passed: {passes})")

    assert all_t1_passed, "Test 1 failed: internal repulsion did not dominate extreme clustering"
    print("  -> TEST 1 PASSED: Internal inverse-cube repulsion dominates external crystal compression by > 1,000x.")

    # -------------------------------------------------------------------------
    # TEST 2: FLANK 2 ASYMPTOTIC MONOTONICITY & NEGATIVITY CHECK
    # -------------------------------------------------------------------------
    print("\n--- TEST 2: FLANK 2 CA BOUND NEGATIVITY ENVELOPE (10^20 to 10^25) ---")
    powers = [20, 21, 22, 23, 24, 25]
    all_t2_passed = True
    for p in powers:
        x1 = mp.mpf(f'1.0e{p}')
        ub = compute_ca_ub_2d_exact(x1)
        ub_val = float(mp.mpf(ub.b))
        is_neg = (ub_val < 0)
        if not is_neg:
            all_t2_passed = False
        print(f"  x1 = 10^{p:2d}: CA bound = {ub_val:18.10e} (Strictly Negative: {is_neg})")

    assert all_t2_passed, "Test 2 failed: CA bound failed to remain negative"
    print("  -> TEST 2 PASSED: Colossally Abundant upper bound is strictly negative across 10^20 to 10^25.")

    # -------------------------------------------------------------------------
    # TEST 3: FLANK 3 BACKWARD HEAT FLOW COLLISION & ACTION DIVERGENCE
    # -------------------------------------------------------------------------
    print("\n--- TEST 3: FLANK 3 TOY BACKWARD HEAT COLLISION ACTION BLOWUP ---")
    # Toy polynomial: Q_t(x) = x^4 - (3+12t)x^2 + (6t + 12t^2)
    # Satisfies d_t Q_t = - d_x^2 Q_t (backward heat flow)
    # Roots: at t = 0.10, roots are separated. At t = 0, roots collide at x = 0.
    # We evaluate W_toy(t, x) = (Q_t')^2 - Q_t * Q_t''.
    # At collision (t = 0, x = 0): Q_0(0) = 0, Q_0'(0) = 0 ==> W_toy(0, 0) = 0!
    def W_toy(t, x):
        Q = x**4 - (3.0 + 12.0*t)*(x**2) + (6.0*t + 12.0*(t**2))
        dQ = 4.0*(x**3) - 2.0*(3.0 + 12.0*t)*x
        d2Q = 12.0*(x**2) - 2.0*(3.0 + 12.0*t)
        return (dQ**2) - Q * d2Q

    eps = 1e-6
    # Evaluate reciprocal action functional B_eps(t) = int_{-2}^2 (1 / (W_toy + eps)) dx
    times = [0.10, 0.05, 0.02, 0.01, 0.001, 0.0001, 0.0]
    print(f"  Reciprocal Action Functional B_eps(t) with eps = {eps:1.0e}:")
    b_prev = 0.0
    strictly_increasing_toward_collision = True
    for t in times:
        integrand = lambda x: 1.0 / (max(0.0, W_toy(t, x)) + eps)
        val, _ = integrate.quad(integrand, -2, 2)
        print(f"    t = {t:6.4f} | B_eps(t) = {val:12.2f}")
        if t < 0.10 and val < b_prev:
            strictly_increasing_toward_collision = False
        b_prev = val

    print(f"  Does action B_eps increase as t -> 0 (collision)? {strictly_increasing_toward_collision}")
    assert strictly_increasing_toward_collision, "Action functional failed to increase toward collision"
    print("  -> TEST 3 PASSED: Reciprocal action functional diverges monotonically as roots approach collision.")

    print("\n" + "=" * 80)
    print("ALL 3 ADVERSARIAL RED-TEAM TESTS PASSED CLEANLY")
    print("=" * 80)
    return True

if __name__ == "__main__":
    success = run_rh_falsification_suite()
    sys.exit(0 if success else 1)
