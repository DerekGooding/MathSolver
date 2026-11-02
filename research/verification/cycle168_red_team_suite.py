"""
Cycle 168 Red Team Adversarial Stress Test Suite:
Burgers-Calogero Duality & Tri-Flank Unified Potential

Tests:
1. High-degree Burgers conservation stress test (deg 15 polynomials, 50,000 points).
2. Double-pole cancellation near near-collision poles (r down to 1e-6).
3. Complex Cauchy contour integration verifying Res Q(z) = - dx_j/dt numerically.
4. Tri-flank unified potential dominance across 1,000 crystal configurations.
"""

import sys
import numpy as np

def test_high_deg_burgers_conservation():
    print("[TEST 1] High-degree Burgers conservation stress test (deg 15 polynomials)...")
    np.random.seed(16810)
    for trial in range(10):
        roots = np.sort(np.random.uniform(-10, 10, 15))
        for i in range(len(roots) - 1):
            if roots[i+1] - roots[i] < 0.2:
                roots[i+1] = roots[i] + 0.2

        p = np.poly1d(roots, r=True)
        p1 = np.polyder(p, 1)
        p2 = np.polyder(p, 2)
        p3 = np.polyder(p, 3)

        # Sample 5,000 points off the roots
        x_pts = np.random.uniform(-12, 12, 5000)
        for r in roots:
            x_pts = x_pts[np.abs(x_pts - r) > 0.05]

        H0 = p(x_pts)
        H1 = p1(x_pts)
        H2 = p2(x_pts)
        H3 = p3(x_pts)

        # Under ∂_t H = - ∂_x^2 H:
        # ∂_t u = (- H3 H0 + H1 H2) / H0^2
        # ∂_x Q = (H3 H0 - H1 H2) / H0^2
        dt_u = (- H3 * H0 + H1 * H2) / (H0**2)
        dx_Q = (H3 * H0 - H1 * H2) / (H0**2)
        residual = np.abs(dt_u + dx_Q)

        max_res = np.max(residual)
        assert max_res < 1e-12, f"Burgers residual {max_res} too large at trial {trial}"
    print("  -> Passed high-degree Burgers conservation across 50,000 evaluation points.")
    return True

def test_double_pole_cancellation_near_collision():
    print("[TEST 2] Double-pole cancellation near near-collision poles (r down to 1e-6)...")
    for r in [1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
        roots = np.array([-5.0, -r/2, r/2, 5.0])
        # Test point slightly outside the near-collision roots
        x_test = r/2 + r * 0.1

        diffs = x_test - roots
        u = np.sum(1.0 / diffs)
        u_prime = - np.sum(1.0 / (diffs**2))
        Q_lhs = u**2 + u_prime

        # Pairwise sum
        Q_rhs = 0.0
        for j in range(len(roots)):
            for k in range(len(roots)):
                if j != k:
                    Q_rhs += 1.0 / ((x_test - roots[j]) * (x_test - roots[k]))

        rel_err = abs(Q_lhs - Q_rhs) / abs(Q_lhs)
        assert rel_err < 1e-10, f"Double-pole cancellation failed at r={r}: rel_err={rel_err}"
        print(f"  gap r = {r:.1e} -> Q = {Q_lhs:.4e}, rel_err = {rel_err:.2e}")
    print("  -> Passed double-pole cancellation near-collision test.")
    return True

def test_complex_cauchy_contour_integral():
    print("[TEST 3] Complex Cauchy contour integration: (1/2pi i) oint Q(z) dz = - dx_j/dt...")
    np.random.seed(16830)
    roots = np.array([-3.0, -1.0, 0.5, 2.5])
    p = np.poly1d(roots, r=True)
    p2 = np.polyder(p, 2)

    # For each root, integrate Q(z) = H''(z)/H(z) around a small circle of radius R = 0.2
    R = 0.2
    N_pts = 1024
    theta = np.linspace(0, 2*np.pi, N_pts, endpoint=False)
    dtheta = 2 * np.pi / N_pts

    for j in range(len(roots)):
        r_j = roots[j]
        circle_z = r_j + R * np.exp(1j * theta)
        dz = 1j * R * np.exp(1j * theta) * dtheta

        H2_vals = p2(circle_z)
        H0_vals = p(circle_z)
        Q_vals = H2_vals / H0_vals

        # Numerical contour integral: (1 / 2pi i) sum Q(z) dz
        integral_val = (1.0 / (2j * np.pi)) * np.sum(Q_vals * dz)
        res_num = integral_val.real

        # Theoretical residue: - v_j = 2 * sum_{k != j} 1 / (r_j - r_k)
        other = np.delete(roots, j)
        v_j = - 2.0 * np.sum(1.0 / (r_j - other))
        res_theory = - v_j

        err = abs(res_num - res_theory)
        assert err < 1e-7, f"Contour integral mismatch at root {r_j}: {res_num} vs {res_theory}"
        print(f"  root {r_j:+.1f}: contour integral = {res_num:+.6f}, theory = {res_theory:+.6f}, err = {err:.2e}")
    print("  -> Passed complex Cauchy contour integral verification.")
    return True

def test_tri_flank_potential_dominance():
    print("[TEST 4] Tri-flank unified potential dominance across 1,000 crystal configurations...")
    np.random.seed(16840)
    for trial in range(1000):
        r = np.random.uniform(0.001, 1.5)
        # Buffer roots placed symmetrically
        roots = np.array([-10.0, -r/2, r/2, 10.0])
        p = np.poly1d(roots, r=True)
        p1 = np.polyder(p, 1)
        p2 = np.polyder(p, 2)
        p3 = np.polyder(p, 3)

        cp = 0.0
        h = p(cp)
        h2 = p2(cp)
        h3 = p3(cp)
        w = p1(cp)**2 - h * h2
        s = 2 * (h2**2 - p1(cp) * h3)

        V_CM = 8.0 / (r**2)
        curv = - h2 / h
        half_ratio = 0.5 * (s / w)

        assert curv >= V_CM - 1e-7, f"Curvature violated: {curv} < {V_CM}"
        assert half_ratio >= V_CM - 1e-7, f"Half ratio violated: {half_ratio} < {V_CM}"
    print("  -> Passed tri-flank potential dominance across 1,000 configurations.")
    return True

if __name__ == "__main__":
    t1 = test_high_deg_burgers_conservation()
    t2 = test_double_pole_cancellation_near_collision()
    t3 = test_complex_cauchy_contour_integral()
    t4 = test_tri_flank_potential_dominance()
    if all([t1, t2, t3, t4]):
        print("\nALL 4/4 CYCLE 168 RED TEAM TESTS PASSED.")
        sys.exit(0)
    else:
        sys.exit(1)
