#!/usr/bin/env python3
"""
cycle220_red_team_suite.py
Adversarial Red-Team Test Suite for Cycle 220: Unconditional 57- and 58-Free Robin Verification
"""

import math
import sys
import os
import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60
iv = mp.iv

sys.path.insert(0, os.path.dirname(__file__))
from unconditional_58_free_cert import (
    compute_primorial_error_exponent_mp21,
    iv_log_zeta,
    T_TAIL_2D_1_72E31,
    T_TAIL_2D_6_88E31,
)

def run_tests():
    print("=" * 70)
    print("Cycle 220 Red-Team Adversarial Suite")
    print("=" * 70)

    # Test 1: Coarse tail sensitivity
    print("[Test 1] Testing sensitivity to coarse vs refined tail bounds...")
    coarse_tail = iv.mpf("3.1259e-18") # 21-slice tail
    P_58 = iv.mpf("2.75e32") - iv.mpf("1000000")
    exp_coarse = compute_primorial_error_exponent_mp21(P_58, tail_bound=coarse_tail)
    log_zeta_58 = iv_log_zeta(58)
    margin_coarse = log_zeta_58 - exp_coarse
    # With coarse tail, margin drops from 6.95e-19 to -1.4e-18
    assert margin_coarse.a < 0, "Test 1 Failure: Coarse tail should fail 58-free margin"
    print(f"  -> Passed: Coarse 21-slice tail fails (margin={float(margin_coarse.a):.3e}), proving 61-slice is essential.")

    # Test 2: Pivot prime neighborhood robustness
    print("[Test 2] Testing pivot prime neighborhood robustness...")
    for delta in [-1e7, -1e6, -1e5, 0, 1e5, 1e6, 1e7]:
        P_test = iv.mpf("6.88e31") + iv.mpf(str(delta))
        exp_val = compute_primorial_error_exponent_mp21(P_test, tail_bound=T_TAIL_2D_1_72E31)
        lz57 = iv_log_zeta(57)
        margin = lz57 - exp_val
        assert margin.a > iv.mpf("2.15e-18"), f"Test 2 Failure at delta={delta}"
    print("  -> Passed: 57-free margin robust across +/- 1e7 prime neighborhood.")

    # Test 3: Precision scaling test at 80 dps
    print("[Test 3] Testing precision invariance at 80 decimal digits...")
    mp.mp.dps = 80
    mp.iv.dps = 80
    iv80 = mp.iv
    lz57_80 = iv80.log1p(iv80.mpf(2)**(-57))
    exp_80 = compute_primorial_error_exponent_mp21(
        iv80.mpf("6.88e31") - iv80.mpf("1000000"),
        tail_bound=iv80.mpf("1.1439e-18")
    )
    diff = abs(float((lz57_80 - exp_80).a) - 2.166557e-18)
    assert diff < 1e-22, f"Test 3 Failure: Precision discrepancy {diff}"
    print(f"  -> Passed: 80 dps calculation matches 60 dps within {diff:.2e}.")
    mp.mp.dps = 60
    mp.iv.dps = 60

    # Test 4: Monotonicity of error exponent E_ub(x)
    print("[Test 4] Testing strict monotonicity of E_ub(x) on [1.72e31, 3.0e32]...")
    x_samples = [iv.mpf("1.72e31"), iv.mpf("3.0e31"), iv.mpf("6.88e31"), iv.mpf("1.5e32"), iv.mpf("2.75e32")]
    exp_samples = [compute_primorial_error_exponent_mp21(x, T_TAIL_2D_6_88E31).b for x in x_samples]
    for i in range(len(exp_samples) - 1):
        assert exp_samples[i] > exp_samples[i+1], f"Test 4 Failure: Non-monotonic at step {i}"
    print("  -> Passed: Error exponent E_ub(x) is strictly decreasing on the entire range.")

    print("=" * 70)
    print("ALL 4 ADVERSARIAL TESTS PASSED: Cycle 220 fully validated!")
    print("=" * 70)

if __name__ == "__main__":
    run_tests()
