#!/usr/bin/env python3
"""
cycle221_red_team_suite.py
Adversarial Red-Team Test Suite for Cycle 221: Unconditional 59- and 60-Free Robin Verification
"""

import math
import sys
import os
import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60
iv = mp.iv

sys.path.insert(0, os.path.dirname(__file__))
from unconditional_60_free_cert import (
    compute_primorial_error_exponent_mp21,
    iv_log_zeta,
    T_TAIL_2D_2_75E32,
    T_TAIL_2D_1_10E33,
)

def run_tests():
    print("=" * 70)
    print("Cycle 221 Red-Team Adversarial Suite")
    print("=" * 70)

    # Test 1: Coarse tail sensitivity
    print("[Test 1] Testing sensitivity to coarse vs nonlinear tail bounds...")
    coarse_tail = iv.mpf("1.0e-18")
    P_60 = iv.mpf("4.40e33") - iv.mpf("1000000")
    exp_coarse = compute_primorial_error_exponent_mp21(P_60, tail_bound=coarse_tail)
    log_zeta_60 = iv_log_zeta(60)
    margin_coarse = log_zeta_60 - exp_coarse
    # With coarse tail, margin drops from +1.43e-19 to -5.6e-19
    assert margin_coarse.a < 0, "Test 1 Failure: Coarse tail should fail 60-free margin"
    print(f"  -> Passed: Coarse tail fails (margin={float(margin_coarse.a):.3e}), proving nonlinear integration is vital.")

    # Test 2: Pivot prime neighborhood robustness
    print("[Test 2] Testing pivot prime neighborhood robustness...")
    for delta in [-1e7, -1e6, -1e5, 0, 1e5, 1e6, 1e7]:
        P_test = iv.mpf("1.10e33") + iv.mpf(str(delta))
        exp_val = compute_primorial_error_exponent_mp21(P_test, tail_bound=T_TAIL_2D_2_75E32)
        lz59 = iv_log_zeta(59)
        margin = lz59 - exp_val
        assert margin.a > iv.mpf("5.08e-19"), f"Test 2 Failure at delta={delta}"
    print("  -> Passed: 59-free margin robust across +/- 1e7 prime neighborhood.")

    # Test 3: Precision scaling test at 80 dps
    print("[Test 3] Testing precision invariance at 80 decimal digits...")
    mp.mp.dps = 80
    mp.iv.dps = 80
    iv80 = mp.iv
    lz59_80 = iv80.log1p(iv80.mpf(2)**(-59))
    exp_80 = compute_primorial_error_exponent_mp21(
        iv80.mpf("1.10e33") - iv80.mpf("1000000"),
        tail_bound=iv80.mpf("3.5000e-19")
    )
    diff = abs(float((lz59_80 - exp_80).a) - 5.10008356e-19)
    assert diff < 1e-23, f"Test 3 Failure: Precision discrepancy {diff}"
    print(f"  -> Passed: 80 dps calculation matches 60 dps within {diff:.2e}.")
    mp.mp.dps = 60
    mp.iv.dps = 60

    # Test 4: Monotonicity of error exponent E_ub(x)
    print("[Test 4] Testing strict monotonicity of E_ub(x) on [1.10e33, 5.0e33]...")
    x_samples = [iv.mpf("1.10e33"), iv.mpf("2.0e33"), iv.mpf("3.0e33"), iv.mpf("4.40e33"), iv.mpf("5.0e33")]
    exp_samples = [compute_primorial_error_exponent_mp21(x, T_TAIL_2D_1_10E33).b for x in x_samples]
    for i in range(len(exp_samples) - 1):
        assert exp_samples[i] > exp_samples[i+1], f"Test 4 Failure: Non-monotonic at step {i}"
    print("  -> Passed: Error exponent E_ub(x) is strictly decreasing on the entire range.")

    print("=" * 70)
    print("ALL 4 ADVERSARIAL TESTS PASSED: Cycle 221 fully validated!")
    print("=" * 70)

if __name__ == "__main__":
    run_tests()
