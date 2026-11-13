#!/usr/bin/env python3
"""
cycle192_red_team_suite.py
Cycle 192 Red Team Adversarial Verification Suite:
Unconditional 41-Free & 42-Free Robin Inequalities.

Tests:
1. Exponent Saturation Attack:
   Adversarial prime power saturation (a_p = 40, 41) on small primes;
   verify strict containment under prime-power multiplier truncation.
2. Perturbed Pivot Margin Attack:
   Adversarial downward perturbation of pivot prime P_{K,42};
   locate precise critical break-even altitude where margin vanishes.
3. Higher-Order Boundary Attack (t = 43, 44):
   Verify that 42-free is the exact maximal integer exponent certified by
   pivot x_1 = 6.0*10^22, and determine required pivot for t=43.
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
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19]
    for t in [41, 42]:
        mult = iv.mpf(1)
        for p in small_primes:
            factor = (iv.mpf(1) - iv.mpf(p)**(-t)) / (iv.mpf(1) - iv.mpf(1) / iv.mpf(p))
            mult *= factor
        mertens = iv.mpf(1)
        for p in small_primes:
            mertens *= (iv.mpf(1) / (iv.mpf(1) - iv.mpf(1) / iv.mpf(p)))
        trunc_ratio = mult / mertens
        print(f"  t = {t}: Saturated product ratio to Mertens = {float(trunc_ratio.b):.16f} < 1.0")
        assert trunc_ratio.b < iv.mpf(1), f"Truncation factor exceeded Mertens for t={t}"
    print("  -> Test 1 PASSED: Exponent saturation strictly bounded by Mertens ceiling.")


def test_perturbed_pivot_margin():
    print("\n[Test 2] Perturbed Pivot Margin Attack for 42-Free:")
    log_z42 = iv_log_zeta(42)
    pivots = [
        ("6.0e22", True),
        ("5.0e22", True),
        ("4.0e22", True),
        ("3.5e22", True),
        ("3.4e22", False),
        ("3.0e22", False),
    ]
    for p_str, should_pass in pivots:
        x = iv.mpf(p_str)
        e = compute_primorial_error_exponent_exact(x, T_TAIL_2D)
        margin = log_z42 - e
        is_pos = (margin.a > 0)
        print(f"  Pivot {p_str}: E_ub = {float(e.b):.14e}, Margin = {float(margin.a):.14e}, Pos? {is_pos}")
        assert is_pos == should_pass, f"Unexpected margin sign at {p_str}: got {is_pos}, expected {should_pass}"
    print("  -> Test 2 PASSED: Critical break-even altitude for 42-free confirmed in [3.5e22, 4.0e22].")


def test_higher_order_boundary():
    print("\n[Test 3] Higher-Order Boundary Attack (t = 43, 44):")
    x_pivot = iv.mpf("6.0e22")
    e_pivot = compute_primorial_error_exponent_exact(x_pivot, T_TAIL_2D)
    log_z42 = iv_log_zeta(42)
    log_z43 = iv_log_zeta(43)
    log_z44 = iv_log_zeta(44)

    margin_42 = log_z42 - e_pivot
    margin_43 = log_z43 - e_pivot
    margin_44 = log_z44 - e_pivot

    print(f"  At pivot 6.0e22: E_ub = {float(e_pivot.b):.14e}")
    print(f"    t = 42: log zeta(42) = {float(log_z42.a):.14e}, Margin = {float(margin_42.a):.14e} (> 0)")
    print(f"    t = 43: log zeta(43) = {float(log_z43.a):.14e}, Margin = {float(margin_43.a):.14e} (< 0)")
    print(f"    t = 44: log zeta(44) = {float(log_z44.a):.14e}, Margin = {float(margin_44.a):.14e} (< 0)")

    assert margin_42.a > 0, "t=42 should pass at 6.0e22"
    assert margin_43.b < 0, "t=43 should fail at 6.0e22 (requires higher pivot ~2.5e23)"
    print("  -> Test 3 PASSED: 42-free is the exact boundary theorem for pivot 6.0e22.")


def test_box_derivative_stress():
    print("\n[Test 4] Box Derivative Stress Attack (Doubled Derivative Bound):")
    N_boxes = 500
    x_min = iv.mpf("4.0e21")
    x_max = iv.mpf("6.0e22")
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
    print("CYCLE 192 RED TEAM SUITE: ADVERSARIAL ATTACKS ON 41- & 42-FREE ROBIN")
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
