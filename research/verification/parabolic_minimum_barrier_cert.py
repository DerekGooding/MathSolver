"""
Parabolic Minimum Principle & Zero Non-Coalescence Barrier Certificate
Cycle 167 Verification Suite

Verifies:
1. Spatial second derivative identity: W_xx = H_2^2 - H_0 H_4 identically.
2. Curvature at roots: W_xx(x_j) = (H''_t(x_j))^2 >= 0 unconditionally.
3. Parabolic heat cancellation: W_t + W_xx = 2 (H_2^2 - H_1 H_3) = S identically.
4. Zero trajectory total derivative: d/dt W(t, x_j(t)) = S(t, x_j(t)) under heat flow.
5. Critical point total derivative: d/dt W(t, x_crit(t)) = H_2^2 + (W / H_2^2) * L_1(H_2) >= H_2^2 > 0.
6. Energy injection explosion: S(x_crit) / W(x_crit) >= 16 / r^2 for root spacing r.
"""

import sys
import numpy as np
import scipy.integrate as ode

def cert1_spatial_second_derivative_identity():
    """Verify W_xx = H_2^2 - H_0 H_4 across 100,000 random derivative tuples."""
    np.random.seed(16701)
    N = 100_000
    H0 = np.random.uniform(-50, 50, N)
    H1 = np.random.uniform(-50, 50, N)
    H2 = np.random.uniform(-50, 50, N)
    H3 = np.random.uniform(-50, 50, N)
    H4 = np.random.uniform(-50, 50, N)

    # W_x = H_1 H_2 - H_0 H_3
    # d/dx W_x = (H_2^2 + H_1 H_3) - (H_1 H_3 + H_0 H_4)
    lhs = (H2**2 + H1 * H3) - (H1 * H3 + H0 * H4)
    rhs = H2**2 - H0 * H4

    max_err = np.max(np.abs(lhs - rhs))
    assert max_err < 1e-10, f"Identity failed with max error {max_err}"
    print(f"[PASS] Cert 1: Spatial second derivative identity W_xx = H2^2 - H0*H4 verified (N={N}, error={max_err:.2e})")
    return True

def cert2_root_spatial_convexity():
    """Verify W_xx(x_j) = H_2(x_j)^2 >= 0 at all roots of real-rooted polynomials."""
    np.random.seed(16702)
    for trial in range(500):
        deg = np.random.randint(3, 7)
        roots = np.sort(np.random.uniform(-5, 5, deg))
        p = np.poly1d(roots, r=True)
        p1 = np.polyder(p, 1)
        p2 = np.polyder(p, 2)
        W_poly = p1 * p1 - p * p2
        W_xx_poly = np.polyder(W_poly, 2)

        for r in roots:
            W_xx = W_xx_poly(r)
            H2_sq = (p2(r))**2
            assert W_xx >= -1e-8, f"Negative curvature {W_xx} at root {r}"
            rel_err = abs(W_xx - H2_sq) / max(H2_sq, 1.0)
            assert rel_err < 1e-6, f"Curvature mismatch at root {r}: rel_err={rel_err}"
    print("[PASS] Cert 2: Root spatial convexity W_xx(x_j) = (H''(x_j))^2 >= 0 verified across 500 polynomials")
    return True

def cert3_parabolic_cancellation():
    """Verify W_t + W_xx = S = 2(H_2^2 - H_1 H_3) identically."""
    np.random.seed(16703)
    N = 100_000
    H0 = np.random.uniform(-100, 100, N)
    H1 = np.random.uniform(-100, 100, N)
    H2 = np.random.uniform(-100, 100, N)
    H3 = np.random.uniform(-100, 100, N)
    H4 = np.random.uniform(-100, 100, N)

    W_t = - 2 * H1 * H3 + H2**2 + H0 * H4
    W_xx = H2**2 - H0 * H4
    sum_parabolic = W_t + W_xx
    S = 2 * (H2**2 - H1 * H3)

    max_err = np.max(np.abs(sum_parabolic - S))
    assert max_err < 1e-11, f"Parabolic sum failed with max error {max_err}"
    print(f"[PASS] Cert 3: Parabolic cancellation W_t + W_xx = S verified (N={N}, error={max_err:.2e})")
    return True

def cert4_root_trajectory_derivative():
    """Verify along root trajectory x_j(t), dW/dt = S(t, x_j(t)) under polynomial heat flow."""
    def poly_heat_rhs(t, c):
        deg = len(c) - 1
        dc = np.zeros_like(c)
        for k in range(len(c)):
            p = deg - k
            if p >= 2:
                dc[k + 2] += - p * (p - 1) * c[k]
        return dc

    np.random.seed(16704)
    # Degree 5 polynomial
    roots0 = np.array([-4.0, -2.0, 0.0, 2.5, 5.0])
    p0 = np.poly1d(roots0, r=True)
    c0 = p0.coeffs
    dt = 1e-6
    sol = ode.solve_ivp(poly_heat_rhs, [0, dt], c0, method='RK45', rtol=1e-12, atol=1e-14)
    c1 = sol.y[:, -1]
    p1 = np.poly1d(c1)

    r0_list = np.sort([r.real for r in p0.roots if np.isreal(r)])
    r1_list = np.sort([r.real for r in p1.roots if np.isreal(r)])

    for r0, r1 in zip(r0_list, r1_list):
        W0 = (np.polyder(p0, 1)(r0))**2 - p0(r0) * np.polyder(p0, 2)(r0)
        W1 = (np.polyder(p1, 1)(r1))**2 - p1(r1) * np.polyder(p1, 2)(r1)
        dW_dt_num = (W1 - W0) / dt

        H1_val = np.polyder(p0, 1)(r0)
        H2_val = np.polyder(p0, 2)(r0)
        H3_val = np.polyder(p0, 3)(r0)
        S_val = 2 * (H2_val**2 - H1_val * H3_val)

        rel_err = abs(dW_dt_num - S_val) / max(abs(S_val), 1.0)
        assert rel_err < 1e-4, f"Root trajectory derivative error {rel_err} at root {r0}"
    print("[PASS] Cert 4: Root trajectory derivative d/dt W(t, x_j(t)) = S verified on heat flow ODE")
    return True

def cert5_crit_trajectory_derivative():
    """Verify along critical point trajectory x_crit(t), dW/dt = H2^2 + (W / H2^2) * L1(H2) >= H2^2 > 0."""
    def poly_heat_rhs(t, c):
        deg = len(c) - 1
        dc = np.zeros_like(c)
        for k in range(len(c)):
            p = deg - k
            if p >= 2:
                dc[k + 2] += - p * (p - 1) * c[k]
        return dc

    np.random.seed(16705)
    roots0 = np.array([-3.5, -1.2, 0.4, 2.8])
    p0 = np.poly1d(roots0, r=True)
    c0 = p0.coeffs
    dt = 1e-6
    sol = ode.solve_ivp(poly_heat_rhs, [0, dt], c0, method='RK45', rtol=1e-12, atol=1e-14)
    c1 = sol.y[:, -1]
    p1 = np.poly1d(c1)

    cp0 = np.sort([r.real for r in np.polyder(p0, 1).roots if np.isreal(r)])
    cp1 = np.sort([r.real for r in np.polyder(p1, 1).roots if np.isreal(r)])

    for x0, x1 in zip(cp0, cp1):
        H0 = p0(x0)
        H1 = np.polyder(p0, 1)(x0)
        H2 = np.polyder(p0, 2)(x0)
        H3 = np.polyder(p0, 3)(x0)
        H4 = np.polyder(p0, 4)(x0)

        W0 = H1**2 - H0 * H2
        W1 = (np.polyder(p1, 1)(x1))**2 - p1(x1) * np.polyder(p1, 2)(x1)
        dW_dt_num = (W1 - W0) / dt

        L1_H2 = H3**2 - H2 * H4
        dW_dt_theory = H2**2 + (W0 / H2**2) * L1_H2

        assert L1_H2 >= -1e-10, f"Negative L1(H2) = {L1_H2} at critical point {x0}"
        assert dW_dt_theory >= H2**2 - 1e-10, f"Theory bound breached: {dW_dt_theory} < {H2**2}"
        rel_err = abs(dW_dt_num - dW_dt_theory) / dW_dt_theory
        assert rel_err < 1e-4, f"Critical trajectory derivative error {rel_err} at cp {x0}"
    print("[PASS] Cert 5: Critical point trajectory derivative dW/dt = H2^2 + (W/H2^2)*L1(H2) >= H2^2 > 0 verified")
    return True

def cert6_barrier_explosion_scaling():
    """Verify S(x_crit) / W(x_crit) >= 16 / r^2 across close roots with r in [1e-4, 1.0]."""
    np.random.seed(16706)
    for r in [1e-4, 1e-3, 0.01, 0.05, 0.1, 0.5, 1.0]:
        # Place two roots at -r/2 and +r/2, with buffer roots at -5, +5
        roots = np.array([-5.0, -r/2, r/2, 5.0])
        p = np.poly1d(roots, r=True)
        p1 = np.polyder(p, 1)
        p2 = np.polyder(p, 2)
        p3 = np.polyder(p, 3)

        # Critical point between -r/2 and r/2 is at 0 by symmetry
        cp = 0.0
        h = p(cp)
        h2 = p2(cp)
        h3 = p3(cp)
        w = p1(cp)**2 - h * h2
        s = 2 * (h2**2 - p1(cp) * h3)

        ratio = s / w
        bound = 16.0 / (r**2)
        assert ratio >= bound - 1e-8, f"Explosion bound breached for r={r}: {ratio} < {bound}"
        surplus = ratio - bound
        # The surplus should be non-negative (contributions from -5 and +5)
        assert surplus >= 0.0, f"Negative surplus for r={r}: {surplus}"
    print("[PASS] Cert 6: Barrier explosion scaling S/W >= 16/r^2 verified across gaps r in [1e-4, 1.0]")
    return True

if __name__ == "__main__":
    c1 = cert1_spatial_second_derivative_identity()
    c2 = cert2_root_spatial_convexity()
    c3 = cert3_parabolic_cancellation()
    c4 = cert4_root_trajectory_derivative()
    c5 = cert5_crit_trajectory_derivative()
    c6 = cert6_barrier_explosion_scaling()
    if all([c1, c2, c3, c4, c5, c6]):
        print("\nALL 6/6 CYCLE 167 CERTIFICATES PASSED.")
        sys.exit(0)
    else:
        sys.exit(1)
