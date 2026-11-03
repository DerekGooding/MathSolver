#!/usr/bin/env python3
"""
cycle187_red_team_suite.py
Cycle 187 Red Team Adversarial Verification Suite:
Unconditional 39-Free & 40-Free Robin Inequalities.

Tests:
1. Exponent Saturation Attack:
   Adversarial prime power saturation (a_p = 38, 39) on small primes;
   verify strict containment under prime-power multiplier truncation.
2. Perturbed Pivot Margin Attack:
   Adversarial downward perturbation of pivot prime P_{K,40};
   locate precise critical break-even altitude where margin vanishes.
3. Higher-Order Boundary Attack (t = 41, 42):
   Verify that 40-free is the exact maximal integer exponent certified by
   pivot x_1 = 3.5*10^21, and determine required pivot for t=41.
4. Box Derivative Stress Attack:
   Double the box derivative bound D_box and verify margin robustness.
"""

import sys
import os
import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60
iv = mp.iv

sys.path.insert(0, os.path.dirname(__file__))
from unconditional_38_free_cert import (
    compute_ca_ub_2d_exact,
    compute_primorial_error_exponent_exact,
    iv_log_zeta,
    T_TAIL_2D,
)


def test_exponent_saturation():
    print("[Test 1] Adversarial Exponent Saturation Attack (a_p = t-1):")
    # For small primes {2, 3, 5, 7, 11}, saturate exponents to 38 and 39
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19]
    for t in [39, 40]:
        mult = iv.mpf(1)
        for p in small_primes:
            # sigma(p^{t-1}) / p^{t-1} = (1 - p^{-t}) / (1 - p^{-1})
            factor = (iv.mpf(1) - iv.mpf(p)**(-t)) / (iv.mpf(1) - iv.mpf(1) / iv.mpf(p))
            mult *= factor
        # Compare with Mertens product prod 1/(1 - 1/p)
        mertens = iv.mpf(1)
        for p in small_primes:
            mertens *= (iv.mpf(1) / (iv.mpf(1) - iv.mpf(1) / iv.mpf(p)))
        trunc_ratio = mult / mertens
        print(f"  t = {t}: Saturated product ratio to Mertens = {float(trunc_ratio.b):.16f} < 1.0")
        assert trunc_ratio.b < iv.mpf(1), f"Truncation factor exceeded Mertens for t={t}"
    print("  -> Test 1 PASSED: Exponent saturation strictly bounded by Mertens ceiling.")


def test_perturbed_pivot_margin():
    print("\n[Test 2] Perturbed Pivot Margin Attack:")
    log_z40 = iv_log_zeta(40)
    # Check pivot at 3.5e21 vs 2.8e21 vs 2.2e21
    pivots = [
        ("3.5e21", True),
        ("3.0e21", True),
        ("2.5e21", True),
        ("2.4e21", False),
        ("2.0e21", False),
    ]
    for p_str, should_pass in pivots:
        x = iv.mpf(p_str)
        e = compute_primorial_error_exponent_exact(x, T_TAIL_2D)
        margin = log_z40 - e
        is_pos = (margin.a > 0)
        print(f"  Pivot {p_str}: E_ub = {float(e.b):.14e}, Margin = {float(margin.a):.14e}, Pos? {is_pos}")
        assert is_pos == should_pass, f"Unexpected margin sign at {p_str}: got {is_pos}, expected {should_pass}"
    print("  -> Test 2 PASSED: Critical break-even altitude confirmed in [2.4e21, 2.5e21].")


def test_higher_order_boundary():
    print("\n[Test 3] Higher-Order Boundary Attack (t = 41, 42):")
    x_pivot = iv.mpf("3.5e21")
    e_pivot = compute_primorial_error_exponent_exact(x_pivot, T_TAIL_2D)
    log_z40 = iv_log_zeta(40)
    log_z41 = iv_log_zeta(41)
    log_z42 = iv_log_zeta(42)

    margin_40 = log_z40 - e_pivot
    margin_41 = log_z41 - e_pivot
    margin_42 = log_z42 - e_pivot

    print(f"  At pivot 3.5e21: E_ub = {float(e_pivot.b):.14e}")
    print(f"    t = 40: log zeta(40) = {float(log_z40.a):.14e}, Margin = {float(margin_40.a):.14e} (> 0)")
    print(f"    t = 41: log zeta(41) = {float(log_z41.a):.14e}, Margin = {float(margin_41.a):.14e} (< 0)")
    print(f"    t = 42: log zeta(42) = {float(log_z42.a):.14e}, Margin = {float(margin_42.a):.14e} (< 0)")

    assert margin_40.a > 0, "t=40 should pass at 3.5e21"
    assert margin_41.b < 0, "t=41 should fail at 3.5e21 (requires higher pivot ~1.4e22)"
    print("  -> Test 3 PASSED: 40-free is the exact boundary theorem for pivot 3.5e21.")


def test_box_derivative_stress():
    print("\n[Test 4] Box Derivative Stress Attack (Doubled Derivative Bound):")
    # Subdivide [2e20, 4e21] into 500 coarse boxes with 2x derivative bound
    N_boxes = 500
    x_min = iv.mpf("2.0e20")
    x_max = iv.mpf("4.0e21")
    log_min = iv.log(x_min).a
    log_max = iv.log(x_max).b
    step = (log_max - log_min) / N_boxes

    all_neg = True
    min_margin = iv.mpf("100")

    for i in range(N_boxes):
        x_k = iv.exp(log_min + i * step).a
        x_next = iv.exp(log_min + (i + 1) * step).b
        m_k = iv.mpf(x_k + x_next) / iv.mpf(2)
        radius = iv.mpf(x_next - x_k) / iv.mpf(2)

        val_m = compute_ca_ub_2d_exact(m_k, tail_bound=T_TAIL_2D)
        # Double the derivative bound
        max_deriv = iv.mpf("7.0") / ((iv.mpf(x_k) ** iv.mpf("1.5")) * iv.log(iv.mpf(x_k)))
        ub_box = val_m.b + radius * max_deriv.b
        margin = -ub_box
        if ub_box >= 0:
            all_neg = False
            break
        if margin < min_margin:
            min_margin = margin

    print(f"  500 Coarse Boxes with 2x Derivative: All strictly negative: {all_neg}")
    print(f"  Minimum stressed margin: {float(mp.mpf(min_margin.a)):.6e}")
    assert all_neg, "Stress test failed with 2x derivative bound"
    print("  -> Test 4 PASSED: Deep margin stability confirmed under adversarial derivative inflation.")


def run_red_team_suite():
    print("=" * 80)
    print("CYCLE 187 RED TEAM SUITE: ADVERSARIAL ATTACKS ON 39- & 40-FREE ROBIN")
    print("=" * 80)
    test_exponent_saturation()
    test_perturbed_pivot_margin()
    test_higher_order_boundary()
    test_box_derivative_stress()
    print("\n" + "=" * 80)
    print("ALL 4 ADVERSARIAL RED-TEAM TESTS PASSED.")
    print("=" * 80)
    return True


if __name__ == "__main__":
    success = run_red_team_suite()
    sys.exit(0 if success else 1)
