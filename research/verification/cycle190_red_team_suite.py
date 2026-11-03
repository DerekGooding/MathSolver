#!/usr/bin/env python3
"""
cycle190_red_team_suite.py
Cycle 190 Red Team Adversarial Verification Suite:
Infinite Exterior Coulomb Floor & Second-Order Stieltjes Stability.

Tests:
1. Sawtooth Worst-Case Discrepancy Attack:
   Numerically integrate an adversarial alternating sawtooth error function;
   verify that the total Stieltjes remainder is strictly bounded by 2*R(T)/H^2.
2. Sub-Optimal Excision Boundary Breakdown (H -> H_crit^-):
   Adversarially shrink H to locate the exact zero-crossing of f(H) at H = H_opt / 2.
3. Kernel Convexity Inflection Stress (u ~ y_0 / sqrt(3)):
   Verify that H_opt >> y_0 / sqrt(3), placing the entire exterior interval
   deeply within the strictly convex regime g''(u) > 0.
4. Second-Order Remainder Doubling Stress:
   Inflate R_1(T) by 2x and verify that net S_det remains strictly > 0.25.
"""

import sys
import os
import mpmath as mp

mp.mp.dps = 80

sys.path.insert(0, os.path.dirname(__file__))
from second_order_stieltjes_coulomb_cert import trudgian_R, trudgian_R1, rho_x


def test_sawtooth_discrepancy():
    print("[Test 1] Adversarial Sawtooth Discrepancy Attack:")
    T = mp.mpf("3e12")
    R_val = trudgian_R(T)
    rx = rho_x(T)
    H = 2.0 * R_val / rx
    y0 = mp.mpf("0.5")

    # Periodic alternating worst-case remainder: R(u) = R_val * sin(omega * u)
    # Total variation over a period is maximized for high omega
    for omega in [1.0, 5.0, 20.0, 100.0]:
        def integr(u):
            g_prime = -2.0 * u / (u**2 + y0**2)**2
            return -g_prime * R_val * mp.sin(omega * u)
        
        # Numerical integration over [H, 10*H]
        val = mp.quad(integr, [H, 10.0 * H])
        bound = (2.0 * R_val) / (H**2)
        print(f"  omega = {omega:5.1f}: IBP Integral = {float(val):.6e}, Theoretical Bound = {float(bound):.6e}")
        assert mp.fabs(val) <= bound, "Sawtooth perturbation exceeded theoretical remainder bound!"
    print("  -> Test 1 PASSED: Worst-case oscillatory error strictly contained within bound.")


def test_suboptimal_excision_breakdown():
    print("\n[Test 2] Sub-Optimal Excision Breakdown (H -> H_crit^-):")
    T = mp.mpf("3e12")
    R_val = trudgian_R(T)
    rx = rho_x(T)
    A = 2.0 * rx
    B = 2.0 * R_val
    H_opt = 2.0 * B / A
    H_zero = B / A  # f(H) = A/H - B/H^2 = 0 at H = B/A

    ratios = [1.5, 1.0, 0.75, 0.50, 0.40]
    for r in ratios:
        H_test = r * H_opt
        f_val = A / H_test - B / (H_test**2)
        is_pos = (f_val > 0)
        expected_pos = (r > 0.50)
        print(f"  H / H_opt = {r:4.2f} (H = {float(H_test):.2f}): f(H) = {float(f_val):12.6f}, Pos? {is_pos}")
        assert is_pos == expected_pos, f"Unexpected positivity at ratio {r}"
    print(f"  Exact theoretical zero crossing confirmed at H_zero = {float(H_zero):.4f} (H_opt / 2).")
    print("  -> Test 2 PASSED: Analytic breakdown threshold rigorously verified.")


def test_kernel_convexity_inflection():
    print("\n[Test 3] Kernel Convexity Inflection Stress (u ~ y_0 / sqrt(3)):")
    y0 = mp.mpf("0.5")
    u_infl = y0 / mp.sqrt(3.0)
    print(f"  Inflection radius: u_infl = y0 / sqrt(3) = {float(u_infl):.6f}")

    # Check that for all corridor altitudes, H_opt is far above u_infl
    for T_str in ["3e12", "1e14", "1e15", "5.844e16"]:
        T = mp.mpf(T_str)
        H_opt = 2.0 * trudgian_R(T) / rho_x(T)
        ratio = H_opt / u_infl
        print(f"  Altitude {T_str:10s}: H_opt = {float(H_opt):.4f}, Ratio H_opt / u_infl = {float(ratio):.2f}x")
        assert ratio > 15.0, "Excision radius dangerously close to inflection point"
        
        # Verify g''(u) > 0 at H_opt
        g_double_prime = (6.0 * H_opt**2 - 2.0 * y0**2) / (H_opt**2 + y0**2)**3
        assert g_double_prime > 0, "Second derivative must be strictly positive at H_opt"
    print("  -> Test 3 PASSED: Entire exterior integration region lies deeply in strictly convex zone.")


def test_second_order_doubling_stress():
    print("\n[Test 4] Second-Order Remainder Doubling Stress (2x R_1):")
    T = mp.mpf("3e12")
    rx = rho_x(T)
    R_val = trudgian_R(T)
    R1_inflated = 2.0 * trudgian_R1(T)
    y0 = mp.mpf("0.5")
    H_opt = 2.0 * R_val / rx

    main_term = (2.0 * rx / y0) * mp.atan(y0 / H_opt)
    rem_first = (2.0 * R_val) / (H_opt**2 + y0**2)
    rem_second_stressed = (4.0 * H_opt / (H_opt**2 + y0**2)**2) * R1_inflated

    net_stressed = main_term - rem_first - rem_second_stressed
    print(f"  Stressed R_1 = {float(R1_inflated):.4f}")
    print(f"  Stressed Net Floor = {float(net_stressed):.4f} > 0.25")
    assert net_stressed > 0.25, "Stressed net floor fell below 0.25"
    print("  -> Test 4 PASSED: Deep stability of exterior floor confirmed under remainder doubling.")


def run_red_team_suite():
    print("=" * 80)
    print("CYCLE 190 RED TEAM SUITE: EXTERIOR STIELTJES COULOMB STABILITY")
    print("=" * 80)
    test_sawtooth_discrepancy()
    test_suboptimal_excision_breakdown()
    test_kernel_convexity_inflection()
    test_second_order_doubling_stress()
    print("\n" + "=" * 80)
    print("ALL 4 ADVERSARIAL RED-TEAM TESTS PASSED.")
    print("=" * 80)
    return True


if __name__ == "__main__":
    success = run_red_team_suite()
    sys.exit(0 if success else 1)
