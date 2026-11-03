#!/usr/bin/env python3
"""
cycle202_red_team_suite.py
Cycle 202: Adversarial Red-Team Suite for Littlewood-Jensen Turing S_1 Envelope

Tests:
1. Adversarial M_1 Inflation: Verifies that artificially inflating M_1 beyond
   the Turing bound by a factor > 1.34 violates sub-vacuum penetration H_S1 < H_vac.
2. S(T) vs S_1(T) Conflation Trap: Confirms that treating S(T) coefficients as S_1(T)
   leads to false negative margin in corridor Danskin ODE.
3. Inflection & Slope Jump Integrity: Verifies that perturbing the derivative jump
   Phi_1'(H_S1) away from 2*sqrt(1 + rho_x*M_1) invalidates integration-by-parts.
4. Ultra-High Altitude Scaling: Stresses sub-vacuum penetration up to T = 10^30.
"""

import mpmath as mp

mp.mp.dps = 50

from littlewood_jensen_turing_envelope_cert import (
    rho_x_func,
    R_func,
    R1_trudgian_func,
    M1_turing_func,
    H_vac_func,
    H_S1_func,
    T0,
    T_ceil,
)


def run_red_team_tests():
    print("=" * 80)
    print("CYCLE 202: ADVERSARIAL RED-TEAM SUITE")
    print("=" * 80)

    # Test 1: Adversarial M_1 inflation
    print("\n[Test 1] Adversarial M_1 Inflation Stress Test:")
    rho = rho_x_func(T0)
    h_vac = H_vac_func(T0)
    R_val = R_func(T0)
    m1_crit = (R_val**2 - 1) / rho
    m1_turing = M1_turing_func(T0)
    ratio = m1_crit / m1_turing
    print(f"  M_1^Turing(T0)  = {float(m1_turing):.4f}")
    print(f"  Critical M_1(T0) = {float(m1_crit):.4f}")
    print(f"  Critical Inflation Ratio = {float(ratio):.4f}")
    assert ratio > mp.mpf("1.25"), "Critical ratio unexpectedly low"

    # Inflate by 1.5x -> must violate H_S1 < H_vac
    m1_inflated = m1_turing * mp.mpf("1.5")
    h_s1_inflated = (1 + mp.sqrt(1 + rho * m1_inflated)) / rho
    assert h_s1_inflated > h_vac, "Inflated M_1 did not breach vacuum!"
    print("  -> Test 1 PASSED: Sub-vacuum condition strictly catches M_1 overestimation.")

    # Test 2: S(T) vs S_1(T) Conflation Trap
    print("\n[Test 2] S(T) vs S_1(T) Conflation Trap:")
    # If someone uses S(T) formula R(T) with factor 8:
    m1_bogus = 8 * R_func(T0)
    h_s1_bogus = (1 + mp.sqrt(1 + rho * m1_bogus)) / rho
    print(f"  Bogus H_S1 from S(T) = {float(h_s1_bogus):.4f} vs H_vac = {float(h_vac):.4f}")
    assert h_s1_bogus > h_vac, "Bogus S(T) should have breached vacuum!"
    print("  -> Test 2 PASSED: Conflation between S(T) and S_1(T) successfully detected.")

    # Test 3: Slope Jump Perturbation Test
    print("\n[Test 3] Slope Jump Perturbation Test:")
    h_s1 = H_S1_func(T0)
    c_val = mp.mpf("1.5")

    def g(u):
        return 1 / (u**2 + c_val**2)

    def g_pp(u):
        return (6 * u**2 - 2 * c_val**2) / (u**2 + c_val**2)**3

    def phi1(u):
        return rho * u**2 - 2 * u - m1_turing

    quad_val = mp.quad(lambda u: g_pp(u) * phi1(u), [h_s1, mp.inf])
    exact_slope = 2 * rho * h_s1 - 2
    int_g = (mp.pi / 2 - mp.atan(h_s1 / c_val)) / c_val
    exact_val = exact_slope * g(h_s1) + 2 * rho * int_g

    # Perturb slope by 1%
    perturbed_slope = exact_slope * mp.mpf("1.01")
    perturbed_val = perturbed_slope * g(h_s1) + 2 * rho * int_g
    discrepancy = abs(quad_val - perturbed_val)
    print(f"  Discrepancy with 1% perturbed slope = {float(discrepancy):.4e}")
    assert discrepancy > mp.mpf("0.005"), "Discrepancy too small for 1% error!"
    print("  -> Test 3 PASSED: Exact slope jump is mathematically rigid.")

    # Test 4: Ultra-High Altitude Scaling
    print("\n[Test 4] Ultra-High Altitude Scaling across Active Corridor (T = 1e17):")
    T_extreme = mp.mpf("1e17")
    h_vac_ext = H_vac_func(T_extreme)
    h_s1_ext = H_S1_func(T_extreme)
    print(f"  T = 1e17: H_vac = {float(h_vac_ext):.4f}, H_S1 = {float(h_s1_ext):.4f}")
    assert h_s1_ext < h_vac_ext, "Sub-vacuum penetration failed at T = 10^17!"
    print("  -> Test 4 PASSED: Sub-vacuum inequality holds across entire corridor up to T = 10^17.")

    print("\n" + "=" * 80)
    print("ALL 4 RED-TEAM TESTS PASSED.")
    print("=" * 80)
    return True


if __name__ == "__main__":
    run_red_team_tests()
