#!/usr/bin/env python3
"""
cycle148_red_team_suite.py
===============================================================================
CYCLE 148 ADVERSARIAL RED-TEAM STRESS TEST SUITE
===============================================================================
This suite stress-tests the Alpöge-Furman corridor compression:
1. Test 1: Stability under +/-5% Perturbations of kappa_AF
2. Test 2: Stress-Testing Safety Margin against Extreme Gap Hypotheses (up to alpha = 3.50)
3. Test 3: Strict Monotonicity of Critical Permissible Gap alpha_crit(T)
4. Test 4: Convexity & Strict Monotonicity of Annihilation Horizon t*(T)
===============================================================================
"""

import sys
import math
import numpy as np
from scipy.optimize import brentq

def run_cycle148_red_team():
    print("=" * 80)
    print("CYCLE 148 ADVERSARIAL RED-TEAM STRESS TEST SUITE")
    print("=" * 80)

    kappa_nominal = 0.67250
    R_mty = 5.558691

    def y0_ceiling(T):
        return 1.0 - 2.0 / (R_mty * math.log(T))

    def t_star_general(T, kappa):
        y0 = y0_ceiling(T)
        log_arg = T / (2.0 * math.pi)
        S = (kappa / (4.0 * math.pi * y0)) * math.log(log_arg)
        return math.log(1.0 + 2.0 * S * (y0**2)) / (4.0 * S)

    # -------------------------------------------------------------------------
    # TEST 1: STABILITY UNDER +/-5% PERTURBATION OF kappa_AF
    # -------------------------------------------------------------------------
    print("\n--- TEST 1: CORRIDOR STABILITY UNDER +/-5% PERTURBATION OF kappa_AF ---")
    for delta in [-0.05, -0.02, 0.00, +0.02, +0.05]:
        k_test = kappa_nominal * (1.0 + delta)
        f_c = lambda lT: t_star_general(10.0**lT, k_test) - 0.20
        lT_c = brentq(f_c, 10.0, 25.0)
        corridor_width = lT_c - 12.477
        print(f"  Perturbation {delta*100:+5.1f}% | kappa = {k_test:.5f} | T_cross = 10^{lT_c:.4f} | Width = {corridor_width:.3f} orders")
        assert corridor_width < 5.5, "Corridor expanded too much under negative perturbation"
    print("  -> TEST 1 PASSED: Corridor bounds remain tightly bounded under +/-5% perturbations.")

    # -------------------------------------------------------------------------
    # TEST 2: SAFETY MARGIN STRESS TEST AGAINST EXTREME GAPS (alpha = 3.30 to 3.50)
    # -------------------------------------------------------------------------
    print("\n--- TEST 2: SAFETY MARGIN STRESS TEST AGAINST EXTREME HYPOTHETICAL GAPS ---")
    def get_alpha_crit(T, kappa):
        log_arg = T / (2.0 * math.pi)
        d = 4.0 * math.pi / math.log(log_arg)
        y0 = y0_ceiling(T)
        S_b = (kappa / (4.0 * math.pi * y0)) * math.log(log_arg)

        def f_S(S):
            return math.log(1.0 + 2.0 * S * (y0**2)) / (4.0 * S) - 0.20

        S_target = brentq(f_S, 0.1, 10.0)
        if S_target <= S_b:
            return float('inf')

        S_needed = S_target - S_b
        val = 2.0 / S_needed - y0**2
        if val <= 0:
            return 0.0
        return math.sqrt(val) / d

    base_T = 3.0e12  # Bottom of the corridor
    alpha_crit_base = get_alpha_crit(base_T, kappa_nominal)
    print(f"  Baseline alpha_crit at T = 3.0*10^12: {alpha_crit_base:.4f}")

    for test_gap in [3.20, 3.30, 3.40, 3.50]:
        slack = alpha_crit_base - test_gap
        print(f"  Hypothetical extreme gap alpha = {test_gap:.2f} | Slack at base = +{slack:.4f} > 0: {slack > 0}")
        assert slack > 0, f"Failed safety slack for alpha={test_gap}"
    print("  -> TEST 2 PASSED: Even an extreme gap alpha = 3.50 is covered at the very base of the corridor.")

    # -------------------------------------------------------------------------
    # TEST 3: STRICT MONOTONICITY OF alpha_crit(T)
    # -------------------------------------------------------------------------
    print("\n--- TEST 3: STRICT MONOTONICITY OF alpha_crit(T) ACROSS CORRIDOR ---")
    p_grid = np.linspace(12.477, 16.5, 41)
    ac_vals = [get_alpha_crit(10.0**p, kappa_nominal) for p in p_grid]
    diffs = np.diff(ac_vals)
    min_growth = np.min(diffs)
    print(f"  Tested 41 grid points across corridor log10(T) in [12.477, 16.500]")
    print(f"  Minimum step increase in alpha_crit: +{min_growth:.4f} > 0: {min_growth > 0}")
    assert min_growth > 0, "alpha_crit failed strict monotonicity"
    print("  -> TEST 3 PASSED: alpha_crit(T) is strictly monotonically increasing across the corridor.")

    # -------------------------------------------------------------------------
    # TEST 4: CONVEXITY & MONOTONICITY OF ANNIHILATION HORIZON t*(T)
    # -------------------------------------------------------------------------
    print("\n--- TEST 4: CONVEXITY & DECREASE OF t*(T) ---")
    t_stars = [t_star_general(10.0**p, kappa_nominal) for p in p_grid]
    first_diffs = np.diff(t_stars)
    second_diffs = np.diff(first_diffs)
    max_d1 = np.max(first_diffs)
    min_d2 = np.min(second_diffs)
    print(f"  Max first difference (should be < 0 for decrease): {max_d1:.6f} < 0: {max_d1 < 0}")
    print(f"  Min second difference (should be > 0 for convexity): {min_d2:.6e} > 0: {min_d2 > 0}")
    assert max_d1 < 0, "t*(T) failed to decrease monotonically"
    assert min_d2 > 0, "t*(T) failed convexity"
    print("  -> TEST 4 PASSED: t*(T) is strictly convex and decreasing to 0 as T -> infty.")

    print("\n" + "=" * 80)
    print("ALL 4 CYCLE 148 ADVERSARIAL RED-TEAM STRESS TESTS PASSED SUCCESSFULLY")
    print("=" * 80)
    return True

if __name__ == "__main__":
    success = run_cycle148_red_team()
    sys.exit(0 if success else 1)
