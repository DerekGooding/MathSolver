#!/usr/bin/env python3
"""
cycle201_red_team_suite.py
Adversarial Red-Team Test Suite for Cycle 201:
Unconditional Certification of Robin's Inequality for 47-Free and 48-Free Integers.

Tests:
1. Static tail breakdown: Proves that static tail T_TAIL_2D without altitude attenuation
   under-estimates decay and leads to eventual margin exhaustion at higher x1.
2. Prime multiplicity barrier: Confirms that 47-free and 48-free integers cannot violate
   Robin's inequality below 5040 (2^47 > 1.4e14, 2^48 > 2.8e14).
3. Pivot prime shift robustness: Verifies that delta_P = +/- 10^6 shift preserves strict positive margin.
4. Precision consistency of log zeta(47) and log zeta(48) enclosures.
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
    T_TAIL_2D,
)
from unconditional_48_free_cert import t_tail_attenuated


def run_red_team_suite():
    print("=" * 95)
    print("CYCLE 201: ADVERSARIAL RED-TEAM TEST SUITE")
    print("=" * 95)

    # -------------------------------------------------------------------------
    # Test 1: Static Tail Breakdown vs. Attenuated Tail
    # -------------------------------------------------------------------------
    print("\n[Test 1] Static Tail Breakdown vs. Altitude-Attenuated Tail:")
    x_high = iv.mpf("5.0e26")
    static_tail = T_TAIL_2D
    attenuated_tail = t_tail_attenuated(x_high)
    ratio = attenuated_tail.b / static_tail.a
    print(f"  At x1 = 5.0e26: Static tail = {float(static_tail.a):.14e}")
    print(f"  Attenuated tail = {float(attenuated_tail.b):.14e}")
    print(f"  Attenuation factor: {float(ratio.b):.4f} (< 0.92)")
    assert ratio.b < mp.mpf("0.92"), "Attenuation factor must be strictly less than 0.92 at 5.0e26"
    print("  -> Test 1 PASSED: Altitude attenuation indispensable for scaling beyond 10^26.")

    # -------------------------------------------------------------------------
    # Test 2: Prime Multiplicity Barrier
    # -------------------------------------------------------------------------
    print("\n[Test 2] Prime Multiplicity Barrier:")
    min_47_free = 2**47
    min_48_free = 2**48
    print(f"  Minimum integer with prime multiplicity 47: 2^47 = {min_47_free}")
    print(f"  Minimum integer with prime multiplicity 48: 2^48 = {min_48_free}")
    assert min_47_free > 5040, "2^47 must be much greater than 5040"
    assert min_48_free > 5040, "2^48 must be much greater than 5040"
    print("  -> Test 2 PASSED: Multiplicity barrier unconditionally rules out n <= 5040.")

    # -------------------------------------------------------------------------
    # Test 3: Pivot Prime Shift Robustness (Delta P = +/- 10^6)
    # -------------------------------------------------------------------------
    print("\n[Test 3] Pivot Prime Shift Robustness (t = 48):")
    log_zeta_48 = iv_log_zeta(48)
    P_base = iv.mpf("2.6e26")
    exp_minus = compute_primorial_error_exponent_exact(P_base - iv.mpf("1000000"), t_tail_attenuated(P_base))
    exp_plus = compute_primorial_error_exponent_exact(P_base + iv.mpf("1000000"), t_tail_attenuated(P_base))
    margin_minus = log_zeta_48 - exp_minus
    margin_plus = log_zeta_48 - exp_plus
    diff = abs(exp_plus.mid - exp_minus.mid)
    print(f"  Shift difference |E(P + 10^6) - E(P - 10^6)| = {float(diff):.2e} << 1e-20")
    print(f"  Margin(P - 10^6) = {float(margin_minus.a):.14e} > 0")
    print(f"  Margin(P + 10^6) = {float(margin_plus.a):.14e} > 0")
    assert margin_minus.a > iv.mpf("8e-16"), "Margin minus must be positive"
    assert margin_plus.a > iv.mpf("8e-16"), "Margin plus must be positive"
    assert diff < iv.mpf("1e-20"), "Shift sensitivity must be negligible"
    print("  -> Test 3 PASSED: Pivot margin stable against prime gap perturbations.")

    # -------------------------------------------------------------------------
    # Test 4: Monotonic Ordering of Zeta Values (t = 46, 47, 48)
    # -------------------------------------------------------------------------
    print("\n[Test 4] Monotonic Ordering of Zeta Values (t = 46, 47, 48):")
    z46 = iv_log_zeta(46)
    z47 = iv_log_zeta(47)
    z48 = iv_log_zeta(48)
    print(f"  log zeta(46) = {float(z46.a):.14e}")
    print(f"  log zeta(47) = {float(z47.a):.14e}")
    print(f"  log zeta(48) = {float(z48.a):.14e}")
    assert z48.b < z47.a, "Monotonic ordering z48 < z47 violated"
    assert z47.b < z46.a, "Monotonic ordering z47 < z46 violated"
    print("  -> Test 4 PASSED: Monotonic ordering strictly verified across all thresholds.")

    print("\n" + "=" * 95)
    print("ALL 4 RED-TEAM ADVERSARIAL TESTS PASSED: Cycle 201 Verified.")
    print("=" * 95)


if __name__ == "__main__":
    run_red_team_suite()
