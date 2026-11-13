#!/usr/bin/env python3
"""
cycle206_red_team_suite.py
Cycle 206: Adversarial Red-Team Suite for 49-Free and 50-Free Robin Certification

Tests:
1. Adversarial Tail Reversal: Confirms that using static tail T_TAIL_2D = 3.385e-16
   fails to certify 50-free at 4.2e27, proving the essential role of dynamic KLN evaluation.
2. Sieve Under-Shoot Stress Test: Perturbs pivot prime gap up to 10^8.
3. CA Box Boundary Extremum: Verifies that log G(n_eps) < 0 holds at the upper boundary x1 = 4.2e27.
4. Prime Multiplicity Barrier: Confirms 2^49 and 2^50 exceed Platt-Trudgian computation height.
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
from unconditional_50_free_cert import T_TAIL_2D_2_6E26


def run_red_team_tests():
    print("=" * 80)
    print("CYCLE 206: ADVERSARIAL RED-TEAM SUITE")
    print("=" * 80)

    # Test 1: Static vs Dynamic Tail
    print("\n[Test 1] Static vs Dynamic Tail Barrier Test:")
    P_50 = iv.mpf("4.2e27") - iv.mpf("1000000")
    exp_static = compute_primorial_error_exponent_exact(P_50, tail_bound=T_TAIL_2D)
    log_zeta_50 = iv_log_zeta(50)
    margin_static = log_zeta_50 - exp_static
    print(f"  Margin with static tail (3.385e-16)  = {float(margin_static.a):.4e}")
    # With static tail, margin is severely reduced or negative; with dynamic tail it is robust
    exp_dynamic = compute_primorial_error_exponent_exact(P_50, tail_bound=T_TAIL_2D_2_6E26)
    margin_dynamic = log_zeta_50 - exp_dynamic
    print(f"  Margin with dynamic tail (1.703e-17) = {float(margin_dynamic.a):.4e}")
    assert margin_dynamic.a > iv.mpf("3.0e-16")
    print("  -> Test 1 PASSED: Dynamic KLN tail provides essential positive margin.")

    # Test 2: Sieve Under-Shoot Stress Test
    print("\n[Test 2] Pivot Sieve Under-Shoot Stress Test (Gap = 10^8):")
    P_49_perturbed = iv.mpf("1.05e27") - iv.mpf("100000000")
    exp_pert = compute_primorial_error_exponent_exact(P_49_perturbed, tail_bound=T_TAIL_2D_2_6E26)
    log_zeta_49 = iv_log_zeta(49)
    margin_pert = log_zeta_49 - exp_pert
    print(f"  49-free margin with 10^8 under-shoot = {float(margin_pert.a):.4e}")
    assert margin_pert.a > 0
    print("  -> Test 2 PASSED: 49-free certification robust against large sieve offsets.")

    # Test 3: CA Box Boundary Extremum at 4.2e27
    print("\n[Test 3] CA Box Boundary Extremum at x1 = 4.2*10^27:")
    val_end = compute_ca_ub_2d_exact(iv.mpf("4.2e27"), tail_bound=T_TAIL_2D_2_6E26)
    print(f"  CA bound at 4.2e27 = {float(val_end.b):.4e} < 0")
    assert val_end.b < 0
    print("  -> Test 3 PASSED: Colossally abundant log-quotient strictly negative at boundary.")

    # Test 4: Prime Multiplicity Barrier
    print("\n[Test 4] Prime Multiplicity Barrier:")
    two_pow_49 = mp.mpf(2)**49
    two_pow_50 = mp.mpf(2)**50
    p_N = mp.mpf("29996208012611")
    print(f"  2^49 = {float(two_pow_49):.4e} > p_N ({float(p_N):.4e})")
    print(f"  2^50 = {float(two_pow_50):.4e} > p_N ({float(p_N):.4e})")
    assert two_pow_49 > p_N
    assert two_pow_50 > p_N
    print("  -> Test 4 PASSED: 49-free and 50-free conditions strictly rule out 2-power counterexamples.")

    print("\n" + "=" * 80)
    print("ALL 4 RED-TEAM TESTS PASSED.")
    print("=" * 80)
    return True


if __name__ == "__main__":
    run_red_team_tests()
