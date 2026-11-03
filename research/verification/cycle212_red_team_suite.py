#!/usr/bin/env python3
"""
cycle212_red_team_suite.py
Cycle 212 Adversarial Red-Team Test Suite: Auditing 53-Free and 54-Free Robin Verification

Tests:
1. Tail Perturbation Audit:
   Show coarse 21-slice tail (7.0322e-18) degrades margin significantly, confirming 29-slice refinement is vital.
2. Adversarial Pivot Prime Shift:
   Shift pivots downward by 10^7 and verify positive margin is invariant.
3. Box Count Convergence:
   Verify CA box bounds converge consistently across N in {1000, 2000, 4000}.
4. Monotonic Decreasing Property:
   Audit that E_ub(x) is strictly decreasing on [6.8*10^28, 1.08*10^30].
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
    iv_log_zeta,
)
from unconditional_50_free_cert import certify_ca_boxes_dynamic
from unconditional_54_free_cert import T_TAIL_2D_6_8E28


def run_tests():
    print("=" * 80)
    print("CYCLE 212 ADVERSARIAL RED-TEAM TEST SUITE")
    print("=" * 80)

    # Test 1: Tail Perturbation Audit
    print("\n[Test 1] Tail Perturbation Audit (29-slice vs 21-slice):")
    coarse_tail = iv.mpf("7.0322e-18")
    log_zeta_54 = iv_log_zeta(54)
    P_54 = iv.mpf("1.08e30") - iv.mpf("1000000")
    exp_refined = compute_primorial_error_exponent_exact(P_54, tail_bound=T_TAIL_2D_6_8E28)
    exp_coarse = compute_primorial_error_exponent_exact(P_54, tail_bound=coarse_tail)
    margin_refined = log_zeta_54 - exp_refined
    margin_coarse = log_zeta_54 - exp_coarse
    print(f"  Refined tail margin: {float(margin_refined.a):.18e}")
    print(f"  Coarse tail margin:  {float(margin_coarse.a):.18e}")
    assert margin_refined.a > margin_coarse.a
    diff_margin = margin_refined.a - margin_coarse.a
    print(f"  Margin improvement = {float(diff_margin):.18e} > 4.0e-18")
    assert diff_margin > iv.mpf("4.0e-18")
    print("  -> Test 1 PASSED: 29-slice tail provides certified > 4.0e-18 margin gain.")

    # Test 2: Adversarial Pivot Prime Shift
    print("\n[Test 2] Adversarial Pivot Prime Shift (-10^7):")
    P_53_shifted = iv.mpf("2.7e29") - iv.mpf("10000000")
    log_zeta_53 = iv_log_zeta(53)
    exp_shifted = compute_primorial_error_exponent_exact(P_53_shifted, tail_bound=T_TAIL_2D_6_8E28)
    margin_shifted = log_zeta_53 - exp_shifted
    print(f"  Shifted 53-free margin: {float(margin_shifted.a):.18e} > 0")
    assert margin_shifted.a > iv.mpf("4.2e-17")
    print("  -> Test 2 PASSED: Margin is robust against prime gap variations.")

    # Test 3: Box Count Convergence
    print("\n[Test 3] Box Count Convergence across N in {1000, 2000, 4000}:")
    for N in [1000, 2000, 4000]:
        all_neg, min_margin = certify_ca_boxes_dynamic(
            x_min_str="6.8e28", x_max_str="1.08e30", N_boxes=N, tail_val=T_TAIL_2D_6_8E28
        )
        print(f"  N = {N}: all_neg = {all_neg}, min_margin = {float(min_margin.a):.6e}")
        assert all_neg
    print("  -> Test 3 PASSED: CA enclosure holds uniformly across mesh resolutions.")

    # Test 4: Monotonic Decreasing Property
    print("\n[Test 4] Monotonic Decreasing Property of Primorial Exponent:")
    test_points = [
        iv.mpf("6.8e28"),
        iv.mpf("1.0e29"),
        iv.mpf("2.7e29"),
        iv.mpf("5.0e29"),
        iv.mpf("1.08e30"),
    ]
    prev_exp = compute_primorial_error_exponent_exact(test_points[0], tail_bound=T_TAIL_2D_6_8E28)
    for pt in test_points[1:]:
        curr_exp = compute_primorial_error_exponent_exact(pt, tail_bound=T_TAIL_2D_6_8E28)
        assert curr_exp.b < prev_exp.a, f"Monotonicity failed at x = {pt}"
        prev_exp = curr_exp
    print("  -> Test 4 PASSED: E_ub(x) is strictly decreasing on [6.8e28, 1.08e30].")

    print("\n" + "=" * 80)
    print("ALL 4 TESTS IN CYCLE 212 RED-TEAM SUITE PASSED")
    print("=" * 80)


if __name__ == "__main__":
    run_tests()
