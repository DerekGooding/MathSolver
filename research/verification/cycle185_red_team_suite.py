"""
Cycle 185 Adversarial Red-Team Test Suite
Rolle-Laguerre Quartic Gap Floor & Hermite Root-Separation Inequality

Adversarial Tests:
1. Test 1: 50,000 extreme asymmetric clustering trials (gap ratios up to 1000).
2. Test 2: Near-degenerate collision limit scaling: r in [1e-5, 1.0].
3. Test 3: High-degree polynomial stress test (degrees 10, 15, 20).
4. Test 4: Dynamic heat flow preservation of the gap floor across time steps.
"""

import sys
import numpy as np
from scipy.optimize import brentq

def eval_poly_and_derivs(roots, x):
    p = np.poly1d(roots, r=True)
    p1 = np.polyder(p, 1)
    p2 = np.polyder(p, 2)
    p3 = np.polyder(p, 3)
    return float(p(x)), float(p1(x)), float(p2(x)), float(p3(x))

def find_critical_point(roots, r_idx=0):
    p = np.poly1d(roots, r=True)
    p1 = np.polyder(p, 1)
    a = roots[r_idx] + 1e-7
    b = roots[r_idx + 1] - 1e-7
    return brentq(p1, a, b)

def test_1_asymmetric_clustering():
    print("[Test 1] 50,000 extreme asymmetric clustering trials (r_left / r_right up to 1000)...")
    np.random.seed(18511)
    violations = 0

    for _ in range(50000):
        # 3 roots: x0 = 0, x1 = r, x2 = r + R_large
        r = 10.0 ** np.random.uniform(-4, 0)
        ratio = 10.0 ** np.random.uniform(0, 3)
        R_large = r * ratio
        roots = np.array([0.0, r, r + R_large])

        xc = find_critical_point(roots, r_idx=0)
        H, H1, H2, H3 = eval_poly_and_derivs(roots, xc)
        W = H1**2 - H * H2
        S = 2.0 * (H2**2 - H1 * H3)

        floor = 16.0 * W / S
        if r**2 < floor - 1e-7:
            violations += 1

    assert violations == 0, f"Found {violations} violations in asymmetric clustering!"
    print(f"  PASS: 50,000 asymmetric trials passed with 0 violations.")
    return True

def test_2_collision_limit_scaling():
    print("[Test 2] Near-degenerate collision limit scaling: r in [1e-5, 1.0]...")
    # As r -> 0 for symmetric 2-body with background, floor / r^2 -> 1
    gaps = np.logspace(-5, 0, 50)
    for r in gaps:
        roots = np.array([-r/2, r/2, 10.0, -10.0])
        xc = find_critical_point(roots, r_idx=0)
        H, H1, H2, H3 = eval_poly_and_derivs(roots, xc)
        W = H1**2 - H * H2
        S = 2.0 * (H2**2 - H1 * H3)

        floor = 16.0 * W / S
        ratio = floor / (r ** 2)
        # Floor must be <= r^2, and ratio must be in (0, 1]
        assert ratio <= 1.000001, f"Floor exceeded gap at r={r}: ratio={ratio}"
        assert ratio > 0.90, f"Floor too loose at r={r}: ratio={ratio}"

    print("  PASS: Collision scaling verified; floor / r^2 in [0.90, 1.00] as r -> 0.")
    return True

def test_3_high_degree_polynomials():
    print("[Test 3] High-degree polynomial stress test (degrees 10, 15, 20)...")
    np.random.seed(18513)
    violations = 0

    for deg in [10, 15, 20]:
        for _ in range(500):
            roots = np.sort(np.random.uniform(-10, 10, deg))
            for i in range(1, deg):
                if roots[i] - roots[i-1] < 0.2:
                    roots[i] = roots[i-1] + 0.2

            # Pick a middle gap
            idx = deg // 2
            r = roots[idx + 1] - roots[idx]
            xc = find_critical_point(roots, r_idx=idx)
            H, H1, H2, H3 = eval_poly_and_derivs(roots, xc)
            W = H1**2 - H * H2
            S = 2.0 * (H2**2 - H1 * H3)

            floor = 16.0 * W / S
            if r**2 < floor - 1e-7:
                violations += 1

    assert violations == 0, f"Found {violations} violations in high-degree test!"
    print(f"  PASS: 1,500 high-degree trials (deg 10-20) passed with 0 violations.")
    return True

def test_4_dynamic_flow_preservation():
    print("[Test 4] Dynamic heat flow preservation of the gap floor...")
    # For a cubic polynomial under heat flow dt H = - H''
    # H(t, x) = x (x^2 - a(t)^2) where a(t)^2 = a_0^2 - 6t
    # Roots: -a(t), 0, +a(t)
    a0 = 2.0
    t_vals = np.linspace(0, 0.4, 40)
    for t in t_vals:
        a = np.sqrt(a0**2 - 6*t)
        roots = np.array([-a, 0.0, a])
        r = a
        xc = find_critical_point(roots, r_idx=1)
        H, H1, H2, H3 = eval_poly_and_derivs(roots, xc)
        W = H1**2 - H * H2
        S = 2.0 * (H2**2 - H1 * H3)

        floor = 16.0 * W / S
        assert r**2 >= floor - 1e-8, f"Dynamic floor violated at t={t}: r^2={r**2} < floor={floor}"

    print("  PASS: Dynamic heat flow preserves r^2 >= 16 W / S at all time steps.")
    return True

def main():
    print("=" * 70)
    print("CYCLE 185 ADVERSARIAL RED-TEAM SUITE")
    print("=" * 70)
    t1 = test_1_asymmetric_clustering()
    t2 = test_2_collision_limit_scaling()
    t3 = test_3_high_degree_polynomials()
    t4 = test_4_dynamic_flow_preservation()
    if all([t1, t2, t3, t4]):
        print("=" * 70)
        print("ALL 4 RED-TEAM ADVERSARIAL TESTS PASSED.")
        print("=" * 70)
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
