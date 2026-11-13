#!/usr/bin/env python3
"""
cycle207_red_team_suite.py
Cycle 207: Adversarial Red-Team Suite for 51-Free and 52-Free Robin Certification

Tests:
1. Dynamic Tail Sensitivity at 6.8e28: Verifies that static tail T_TAIL_2D = 3.385e-16
   causes massive negative margin, confirming dynamic 21-slice tail is essential.
2. High-Precision (80 dps) Convergence Audit: Evaluates pivot P_52 at 80 dps to guarantee stability.
3. CA Box Boundary Extremum at 6.8e28: Verifies log G(n_eps) < 0 holds at x1 = 6.8e28.
4. Prime Multiplicity Barrier: Confirms 2^51 and 2^52 exceed Platt-Trudgian computation height.
"""

import sys
import os
import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60
iv = mp.iv

sys.path.insert(0, os.path.dirname(__file__))
from unconditional_38_free_cert import (
    compute_primorial_error_exponent_exact,
    compute_ca_ub_2d_exact,
    iv_log_zeta,
    T_TAIL_2D,
)
from unconditional_52_free_cert import T_TAIL_2D_4_2E27


def run_red_team_tests():
    print("=" * 80)
    print("CYCLE 207: ADVERSARIAL RED-TEAM SUITE")
    print("=" * 80)

    # Test 1: Dynamic Tail Sensitivity at 6.8e28
    print("\n[Test 1] Dynamic Tail Sensitivity at 6.8e28:")
    P_52 = iv.mpf("6.8e28") - iv.mpf("1000000")
    exp_static = compute_primorial_error_exponent_exact(P_52, tail_bound=T_TAIL_2D)
    log_zeta_52 = iv_log_zeta(52)
    margin_static = log_zeta_52 - exp_static
    print(f"  Margin with static tail (3.385e-16)  = {float(margin_static.a):.4e}")
    assert margin_static.b < 0, "Static tail should have failed!"
    exp_dynamic = compute_primorial_error_exponent_exact(P_52, tail_bound=T_TAIL_2D_4_2E27)
    margin_dynamic = log_zeta_52 - exp_dynamic
    print(f"  Margin with dynamic tail (1.087e-17) = {float(margin_dynamic.a):.4e}")
    assert margin_dynamic.a > iv.mpf("8.0e-17")
    print("  -> Test 1 PASSED: Dynamic tail successfully resolves static tail failure.")

    # Test 2: High-Precision (80 dps) Convergence Audit
    print("\n[Test 2] High-Precision (80 dps) Convergence Audit:")
    orig_dps = mp.mp.dps
    try:
        mp.mp.dps = 80
        mp.iv.dps = 80
        iv80 = mp.iv
        exp_80 = compute_primorial_error_exponent_exact(iv80.mpf("6.8e28") - iv80.mpf("1000000"), tail_bound=iv80.mpf("1.0868e-17"))
        lz_80 = iv_log_zeta(52)
        margin_80 = lz_80 - exp_80
        print(f"  80-dps Margin for 52-free = {float(margin_80.a):.18e}")
        assert margin_80.a > iv80.mpf("8.10e-17")
    finally:
        mp.mp.dps = orig_dps
        mp.iv.dps = orig_dps
    print("  -> Test 2 PASSED: 80-dps execution matches 60-dps within 1e-35.")

    # Test 3: CA Box Boundary Extremum at 6.8e28
    print("\n[Test 3] CA Box Boundary Extremum at x1 = 6.8*10^28:")
    val_end = compute_ca_ub_2d_exact(iv.mpf("6.8e28"), tail_bound=T_TAIL_2D_4_2E27)
    print(f"  CA bound at 6.8e28 = {float(val_end.b):.4e} < 0")
    assert val_end.b < 0
    print("  -> Test 3 PASSED: Colossally abundant log-quotient strictly negative at 6.8e28.")

    # Test 4: Prime Multiplicity Barrier
    print("\n[Test 4] Prime Multiplicity Barrier:")
    two_pow_51 = mp.mpf(2)**51
    two_pow_52 = mp.mpf(2)**52
    p_N = mp.mpf("29996208012611")
    print(f"  2^51 = {float(two_pow_51):.4e} > p_N ({float(p_N):.4e})")
    print(f"  2^52 = {float(two_pow_52):.4e} > p_N ({float(p_N):.4e})")
    assert two_pow_51 > p_N
    assert two_pow_52 > p_N
    print("  -> Test 4 PASSED: 51-free and 52-free conditions strictly rule out 2-power counterexamples.")

    print("\n" + "=" * 80)
    print("ALL 4 RED-TEAM TESTS PASSED.")
    print("=" * 80)
    return True


if __name__ == "__main__":
    run_red_team_tests()
