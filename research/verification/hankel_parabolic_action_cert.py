"""
Hankel Parabolic Action & Higher Sobolev Kelly Bound Certificate
Cycle 169 Verification Suite

Verifies:
1. Trilinear parabolic action cancellation: (∂_t + ∂_x^2)(Ha Hb Hc) = 2(Ha+1 Hb+1 Hc + Ha+1 Hb Hc+1 + Ha Hb+1 Hc+1).
2. Hankel determinant parabolic action: (∂_t + ∂_x^2) J = 2 * J^* identically.
3. Dynamical heat flow verification on evolving polynomials: (∂_t + ∂_x^2) J = 2 J^*.
4. Critical point Laguerre decomposition: J^*(x_crit) = - H_0 * L_1(H_3) - H_2 * L_1(H_2).
5. Heat dissipation lower bound: ∂_t W >= 3 * |J|^(2/3) - S.
"""

import sys
import numpy as np

def cert1_trilinear_parabolic_cancellation():
    """Verify trilinear parabolic cancellation across 100,000 random derivative tuples."""
    np.random.seed(16901)
    N = 100_000
    Ha = np.random.uniform(-20, 20, N)
    Ha1 = np.random.uniform(-20, 20, N)
    Ha2 = np.random.uniform(-20, 20, N)
    Hb = np.random.uniform(-20, 20, N)
    Hb1 = np.random.uniform(-20, 20, N)
    Hb2 = np.random.uniform(-20, 20, N)
    Hc = np.random.uniform(-20, 20, N)
    Hc1 = np.random.uniform(-20, 20, N)
    Hc2 = np.random.uniform(-20, 20, N)

    # ∂_t (Ha Hb Hc) under ∂_t H = - H_2
    dt = - Ha2 * Hb * Hc - Ha * Hb2 * Hc - Ha * Hb * Hc2
    # ∂_x^2 (Ha Hb Hc)
    dx2 = (Ha2 * Hb * Hc + Ha * Hb2 * Hc + Ha * Hb * Hc2) + \
          2 * (Ha1 * Hb1 * Hc + Ha1 * Hb * Hc1 + Ha * Hb1 * Hc1)

    sum_parabolic = dt + dx2
    expected = 2 * (Ha1 * Hb1 * Hc + Ha1 * Hb * Hc1 + Ha * Hb1 * Hc1)

    max_err = np.max(np.abs(sum_parabolic - expected))
    assert max_err < 1e-11, f"Trilinear parabolic action failed with max error {max_err}"
    print(f"[PASS] Cert 1: Trilinear parabolic action cancellation verified (N={N}, error={max_err:.2e})")
    return True

def cert2_hankel_parabolic_action_identity():
    """Verify (∂_t + ∂_x^2) J = 2 J^* across 100,000 random jet tuples."""
    np.random.seed(16902)
    N = 100_000
    H0 = np.random.uniform(-30, 30, N)
    H1 = np.random.uniform(-30, 30, N)
    H2 = np.random.uniform(-30, 30, N)
    H3 = np.random.uniform(-30, 30, N)
    H4 = np.random.uniform(-30, 30, N)
    H5 = np.random.uniform(-30, 30, N)

    # J^*(H) = H0(H3 H5 - H4^2) - H1(H2 H5 - H3 H4) + H2(H2 H4 - H3^2)
    J_star = H0 * (H3 * H5 - H4**2) - H1 * (H2 * H5 - H3 * H4) + H2 * (H2 * H4 - H3**2)

    # Action on each term of J = H0 H2 H4 - H0 H3^2 - H1^2 H4 + 2 H1 H2 H3 - H2^3
    def act(a_val, a1_val, b_val, b1_val, c_val, c1_val):
        return 2 * (a1_val * b1_val * c_val + a1_val * b_val * c1_val + a_val * b1_val * c1_val)

    term1 = act(H0, H1, H2, H3, H4, H5)
    term2 = act(H0, H1, H3, H4, H3, H4)
    term3 = act(H1, H2, H1, H2, H4, H5)
    term4 = 2 * act(H1, H2, H2, H3, H3, H4)
    term5 = act(H2, H3, H2, H3, H2, H3)

    action_J = term1 - term2 - term3 + term4 - term5
    expected = 2 * J_star

    max_err = np.max(np.abs(action_J - expected))
    assert max_err < 1e-10, f"Hankel action identity failed with max error {max_err}"
    print(f"[PASS] Cert 2: Hankel determinant action (dt + dxx) J = 2 J^* verified (N={N}, error={max_err:.2e})")
    return True

def cert3_dynamical_heat_flow():
    """Verify (∂_t + ∂_x^2) J = 2 J^* dynamically on heat-evolving polynomials."""
    # Test on exact heat polynomial solution: H(t, x) = x^6 - 30 t x^4 + 180 t^2 x^2 - 120 t^3
    import sympy as sp
    t, x = sp.symbols('t x')
    H = x**6 - 30*t*x**4 + 180*t**2*x**2 - 120*t**3
    # Check Dt H = - Dxx H
    assert sp.simplify(sp.diff(H, t) + sp.diff(H, x, x)) == 0

    H_der = [H]
    for _ in range(5):
        H_der.append(sp.diff(H_der[-1], x))

    J = (H_der[0] * (H_der[2]*H_der[4] - H_der[3]**2)
         - H_der[1] * (H_der[1]*H_der[4] - H_der[2]*H_der[3])
         + H_der[2] * (H_der[1]*H_der[3] - H_der[2]**2))

    Dt_J = sp.diff(J, t)
    Dxx_J = sp.diff(J, x, x)
    lhs = Dt_J + Dxx_J

    H0, H1, H2, H3, H4, H5 = H_der[:6]
    J_star = (H0 * (H3*H5 - H4**2)
              - H1 * (H2*H5 - H3*H4)
              + H2 * (H2*H4 - H3**2))
    rhs = 2 * J_star

    diff = sp.simplify(lhs - rhs)
    assert diff == 0, f"Symbolic heat flow action failed: diff = {diff}"
    print("[PASS] Cert 3: Symbolic heat flow on degree-6 solution satisfies (dt + dxx) J == 2 J^* identically")
    return True

def cert4_critical_point_laguerre_decomposition():
    """Verify J^*(x_crit) = - H_0 * L_1(H_3) - H_2 * L_1(H_2) across 500 polynomials."""
    np.random.seed(16904)
    for trial in range(500):
        deg = np.random.randint(4, 8)
        roots = np.sort(np.random.uniform(-10, 10, deg))
        for i in range(len(roots) - 1):
            if roots[i+1] - roots[i] < 0.2:
                roots[i+1] = roots[i] + 0.2

        p = np.poly1d(roots, r=True)
        p1 = np.polyder(p, 1)
        p2 = np.polyder(p, 2)
        p3 = np.polyder(p, 3)
        p4 = np.polyder(p, 4)
        p5 = np.polyder(p, 5)

        crit_pts = [r.real for r in p1.roots if np.isreal(r)]
        for cp in crit_pts:
            H0 = p(cp)
            H1 = p1(cp) # ~ 0
            H2 = p2(cp)
            H3 = p3(cp)
            H4 = p4(cp)
            H5 = p5(cp)

            J_star_val = H0 * (H3*H5 - H4**2) - H1 * (H2*H5 - H3*H4) + H2 * (H2*H4 - H3**2)
            L1_H3 = H4**2 - H3 * H5
            L1_H2 = H3**2 - H2 * H4
            decomp = - H0 * L1_H3 - H2 * L1_H2

            rel_err = abs(J_star_val - decomp) / max(abs(J_star_val), 1.0)
            assert rel_err < 1e-8, f"Decomposition error {rel_err} at cp {cp}"
    print("[PASS] Cert 4: Critical point Laguerre decomposition J^*(x_crit) = - H0*L1(H3) - H2*L1(H2) verified across 500 polynomials")
    return True

def cert5_heat_dissipation_hankel_lower_bound():
    """Verify ∂_t W >= 3 * |J|^(2/3) - S across 500 polynomials."""
    np.random.seed(16905)
    for trial in range(500):
        deg = np.random.randint(4, 7)
        roots = np.sort(np.random.uniform(-8, 8, deg))
        for i in range(len(roots) - 1):
            if roots[i+1] - roots[i] < 0.2:
                roots[i+1] = roots[i] + 0.2

        p = np.poly1d(roots, r=True)
        p1 = np.polyder(p, 1)
        p2 = np.polyder(p, 2)
        p3 = np.polyder(p, 3)
        p4 = np.polyder(p, 4)

        test_x = np.random.uniform(-6, 6, 20)
        for x in test_x:
            H0 = p(x)
            H1 = p1(x)
            H2 = p2(x)
            H3 = p3(x)
            H4 = p4(x)

            W_t = - 2 * H1 * H3 + H2**2 + H0 * H4
            S = 2 * (H2**2 - H1 * H3)
            L2 = H2**2 - (4.0/3.0)*H1*H3 + (1.0/3.0)*H0*H4
            J = H0*(H2*H4 - H3**2) - H1*(H1*H4 - H2*H3) + H2*(H1*H3 - H2**2)

            bound = 3.0 * (abs(J)**(2.0/3.0)) - S
            assert W_t >= bound - 1e-8, f"Dissipation bound breached at x={x}: {W_t} < {bound}"
    print("[PASS] Cert 5: Heat dissipation lower bound dt(W) >= 3*|J|^(2/3) - S verified across 500 polynomials")
    return True

if __name__ == "__main__":
    c1 = cert1_trilinear_parabolic_cancellation()
    c2 = cert2_hankel_parabolic_action_identity()
    c3 = cert3_dynamical_heat_flow()
    c4 = cert4_critical_point_laguerre_decomposition()
    c5 = cert5_heat_dissipation_hankel_lower_bound()
    if all([c1, c2, c3, c4, c5]):
        print("\nALL 5/5 CYCLE 169 CERTIFICATES PASSED.")
        sys.exit(0)
    else:
        sys.exit(1)
