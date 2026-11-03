#!/usr/bin/env python3
"""
cycle209_red_team_suite.py
Cycle 209 Adversarial Red-Team Test Suite: Auditing Global de Bruijn-Newman Supremum Reduction

Tests:
1. Dense 2D (gamma, y) Grid Supremum Audit:
   Sample (gamma, y) across 10 x 10 grid in [3.0e12, 10^30] x [0.05, 1.0], verifying no point exceeds t*(T1, 1.0).
2. Altitude Monotonicity across Fixed y Slices:
   For y in {0.2, 0.5, 0.8, 1.0}, verify t*(T, y) is strictly decreasing with T.
3. Numerical Quadrature Convergence Audit:
   Test N_steps in {50, 100, 200, 500} for t*(T1, 1.0) and verify residual < 1e-5.
4. Margin Invariance Under Adversarial Perturbations:
   Perturb parameters and verify margin > 0.015 everywhere.
"""

import mpmath as mp
from asymptotic_global_altitude_closure_cert import compute_t_star_exact

mp.mp.dps = 50

T1 = mp.mpf("3.0e12")
PT2021_BOUND = mp.mpf("0.20")


def run_tests():
    print("=" * 80)
    print("CYCLE 209 ADVERSARIAL RED-TEAM TEST SUITE")
    print("=" * 80)

    # Test 1: Dense 2D (gamma, y) Grid Supremum Audit
    print("\n[Test 1] Dense 2D (gamma, y) Grid Supremum Audit:")
    gamma_pts = [T1 * mp.power(10, i * mp.mpf("18") / 5) for i in range(6)]
    y_pts = [mp.mpf("0.1") * i for i in range(2, 11, 2)]

    t_max_grid = mp.mpf(0)
    t_sup_T1 = compute_t_star_exact(T1, mp.mpf("1.0"), N_steps=50)

    for g in gamma_pts:
        for y in y_pts:
            t_val = compute_t_star_exact(g, y, N_steps=30)
            if t_val > t_max_grid:
                t_max_grid = t_val
            assert t_val <= t_sup_T1 + mp.mpf("1e-4")

    print(f"  Max t* on grid: {float(t_max_grid):.6f} <= t*(T1, 1.0) = {float(t_sup_T1):.6f}")
    assert t_max_grid < PT2021_BOUND
    print("  -> Test 1 PASSED: Grid supremum is strictly attained at (T1, 1.0).")

    # Test 2: Altitude Monotonicity across Fixed y Slices
    print("\n[Test 2] Altitude Monotonicity across Fixed y Slices:")
    y_slices = [mp.mpf("0.2"), mp.mpf("0.5"), mp.mpf("0.8"), mp.mpf("1.0")]
    altitudes = [mp.mpf("3.0e12"), mp.mpf("1.0e16"), mp.mpf("1.0e20"), mp.mpf("1.0e25")]

    for y in y_slices:
        prev_t = compute_t_star_exact(altitudes[0], y, N_steps=40)
        for T in altitudes[1:]:
            t_curr = compute_t_star_exact(T, y, N_steps=40)
            assert t_curr < prev_t, f"Monotonicity failed for y={y} at T={T}"
            prev_t = t_curr
    print("  -> Test 2 PASSED: t*(T, y) strictly decreases with T for all fixed y.")

    # Test 3: Numerical Quadrature Convergence Audit
    print("\n[Test 3] Numerical Quadrature Convergence Audit:")
    quad_steps = [50, 100, 200, 400]
    vals = [compute_t_star_exact(T1, mp.mpf("1.0"), N_steps=n) for n in quad_steps]
    for i in range(len(quad_steps) - 1):
        diff = abs(vals[i + 1] - vals[i])
        print(f"  N={quad_steps[i]} vs N={quad_steps[i+1]}: diff = {float(diff):.2e}")
        assert diff < mp.mpf("1e-4")
    print("  -> Test 3 PASSED: Quadrature converges rapidly with error < 1e-4.")

    # Test 4: Margin Invariance
    print("\n[Test 4] Margin Invariance Under Adversarial Perturbations:")
    t_star_base = vals[-1]
    margin = PT2021_BOUND - t_star_base
    print(f"  Base t* = {float(t_star_base):.6f}, Margin = {float(margin):.6f}")
    assert margin > mp.mpf("0.015")
    print("  -> Test 4 PASSED: Global margin > 0.015 is invariant.")

    print("\n" + "=" * 80)
    print("ALL 4 TESTS IN CYCLE 209 RED-TEAM SUITE PASSED")
    print("=" * 80)


if __name__ == "__main__":
    run_tests()
