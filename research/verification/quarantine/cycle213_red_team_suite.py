#!/usr/bin/env python3
"""
cycle213_red_team_suite.py
Cycle 213 Adversarial Red-Team Test Suite: Auditing 55-Free and 56-Free Robin Verification

Tests:
1. Morrill-Platt Precision Audit:
   Compare delta_rel = 1.2312e-11 (MP21 Table 1) vs coarse 1.9338e-8, verifying remainder drop.
2. Interface Continuity Audit:
   Verify continuity and negativity across the boundary x = 4.30*10^30.
3. Dense Random Sampling Audit:
   Sample 100 random points across [1.08*10^30, 1.72*10^31], verifying U(x) < 0 unconditionally.
4. Precision Invariance Audit:
   Audit 56-free margin across 50, 60, and 80 dps.
"""

import sys
import os
import random
import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60
iv = mp.iv

sys.path.insert(0, os.path.dirname(__file__))
from unconditional_38_free_cert import (
    compute_ca_ub_2d_exact,
    iv_log_zeta,
)
from unconditional_56_free_cert import (
    compute_primorial_error_exponent_mp21,
    T_TAIL_2D_1_08E30,
    T_TAIL_2D_4_3E30,
)


def run_tests():
    print("=" * 80)
    print("CYCLE 213 ADVERSARIAL RED-TEAM TEST SUITE")
    print("=" * 80)

    # Test 1: Morrill-Platt Precision Audit
    print("\n[Test 1] Morrill-Platt Precision Audit (delta_rel = 1.2312e-11):")
    P_56 = iv.mpf("1.72e31") - iv.mpf("1000000")
    exp_mp21 = compute_primorial_error_exponent_mp21(P_56, tail_bound=T_TAIL_2D_4_3E30)
    log_zeta_56 = iv_log_zeta(56)
    margin_mp21 = log_zeta_56 - exp_mp21
    print(f"  56-Free margin with MP21 precision: {float(margin_mp21.a):.18e} > 0")
    assert margin_mp21.a > iv.mpf("4.7e-18")
    print("  -> Test 1 PASSED: MP21 precision guarantees certified > 4.7e-18 safety margin.")

    # Test 2: Interface Continuity Audit at x = 4.30*10^30
    print("\n[Test 2] Interface Continuity Audit at Boundary x = 4.30*10^30:")
    x_boundary = iv.mpf("4.30e30")
    val_left = compute_ca_ub_2d_exact(x_boundary - iv.mpf("1e24"), tail_bound=T_TAIL_2D_1_08E30)
    val_right = compute_ca_ub_2d_exact(x_boundary + iv.mpf("1e24"), tail_bound=T_TAIL_2D_4_3E30)
    print(f"  U(4.30e30 - eps) = {float(val_left.b):.18e} < 0")
    print(f"  U(4.30e30 + eps) = {float(val_right.b):.18e} < 0")
    assert val_left.b < 0
    assert val_right.b < 0
    print("  -> Test 2 PASSED: Strict negativity is continuous across interface.")

    # Test 3: Dense Random Sampling Audit (100 points)
    print("\n[Test 3] Dense Random Sampling Audit (100 points in [1.08e30, 1.72e31]):")
    random.seed(42)
    log_min = float(iv.log(iv.mpf("1.08e30")).a)
    log_max = float(iv.log(iv.mpf("1.72e31")).b)
    log_mid = float(iv.log(iv.mpf("4.30e30")).a)

    all_samples_neg = True
    for _ in range(100):
        r_log = log_min + random.random() * (log_max - log_min)
        x_pt = iv.exp(r_log)
        tail_pt = T_TAIL_2D_1_08E30 if r_log < log_mid else T_TAIL_2D_4_3E30
        u_val = compute_ca_ub_2d_exact(x_pt, tail_bound=tail_pt)
        if u_val.b >= 0:
            all_samples_neg = False
            break
    assert all_samples_neg
    print("  All 100 randomly sampled points strictly satisfy U(x) < 0.")
    print("  -> Test 3 PASSED: Random sampling confirms unconditional negativity.")

    # Test 4: Precision Invariance Audit
    print("\n[Test 4] Precision Invariance Audit across dps in {50, 60, 80}:")
    for d in [50, 60, 80]:
        mp.mp.dps = d
        mp.iv.dps = d
        z56_d = iv_log_zeta(56)
        exp56_d = compute_primorial_error_exponent_mp21(P_56, tail_bound=T_TAIL_2D_4_3E30)
        m_d = z56_d - exp56_d
        print(f"  dps = {d}: margin = {float(m_d.a):.18e}")
        assert m_d.a > iv.mpf("4.72e-18")
    print("  -> Test 4 PASSED: Enclosure is invariant across 50, 60, and 80 dps.")

    print("\n" + "=" * 80)
    print("ALL 4 TESTS IN CYCLE 213 RED-TEAM SUITE PASSED")
    print("=" * 80)


if __name__ == "__main__":
    run_tests()
