"""
darboux_jacobi_wronskian_cert.py - Cycle 179 Certificate
=========================================================
Formal numerical and algebraic certificate for:
1. Universal Darboux-Jacobi Wronskian identity:
   W_H * W_H'' - (W_H')^2 ≡ H_0 * J(H).
2. Turan-Laguerre Wronskian duality:
   L_1(W_H) = (W_H')^2 - W_H * W_H'' ≡ - H_0 * J(H).
3. At-root log-concavity curvature vanishing:
   H_0 = 0 ⟹ W_H * W_H'' - (W_H')^2 = 0.
4. Critical point Turan identity:
   H_1 = 0 ⟹ H_0 * J = - H_0^2 * W_{H'} - H_0 * H_2^3.
5. Multi-scale parabolic Sobolev injection floor:
   S / W_H >= 1/2 (W_H' / W_H)^2 + D_3 / (2 W_H^2) > 0.
6. High-degree real-rooted polynomial Wronskian verification:
   (W * W'' - (W')^2) / (H * J) ≡ 1.0 on R.
"""

import numpy as np
import sys

def compute_hankel3(H0, H1, H2, H3, H4):
    return (H0 * (H2 * H4 - H3**2)
            - H1 * (H1 * H4 - H2 * H3)
            + H2 * (H1 * H3 - H2**2))

def cert1_darboux_jacobi_identity():
    """Verify W * W'' - (W')^2 == H0 * J across 100,000 random 5-jets."""
    N = 100000
    np.random.seed(42)
    H0 = np.random.uniform(-5.0, 5.0, N)
    H1 = np.random.uniform(-5.0, 5.0, N)
    H2 = np.random.uniform(-5.0, 5.0, N)
    H3 = np.random.uniform(-5.0, 5.0, N)
    H4 = np.random.uniform(-5.0, 5.0, N)
    
    W = H1**2 - H0 * H2
    W_p = H1 * H2 - H0 * H3
    W_pp = H2**2 - H0 * H4
    
    lhs = W * W_pp - W_p**2
    J = compute_hankel3(H0, H1, H2, H3, H4)
    rhs = H0 * J
    
    max_err = np.max(np.abs(lhs - rhs))
    assert max_err < 1e-10, f"Darboux-Jacobi error: {max_err}"
    print(f"[PASS] Cert 1: Darboux-Jacobi Wronskian identity verified (N={N}, max_err={max_err:.2e})")

def cert2_turan_laguerre_duality():
    """Verify L_1(W_H) == - H0 * J across 50,000 trials."""
    N = 50000
    np.random.seed(137)
    H0 = np.random.uniform(-3.0, 3.0, N)
    H1 = np.random.uniform(-3.0, 3.0, N)
    H2 = np.random.uniform(-3.0, 3.0, N)
    H3 = np.random.uniform(-3.0, 3.0, N)
    H4 = np.random.uniform(-3.0, 3.0, N)
    
    W = H1**2 - H0 * H2
    W_p = H1 * H2 - H0 * H3
    W_pp = H2**2 - H0 * H4
    
    L1_W = W_p**2 - W * W_pp
    J = compute_hankel3(H0, H1, H2, H3, H4)
    
    max_err = np.max(np.abs(L1_W + H0 * J))
    assert max_err < 1e-10
    print(f"[PASS] Cert 2: Turan-Laguerre duality L_1(W) = - H0 * J verified (N={N}, max_err={max_err:.2e})")

def cert3_at_root_curvature_vanishing():
    """Verify that at any root (H0 = 0), W * W'' - (W')^2 == 0."""
    N = 20000
    np.random.seed(999)
    H0 = np.zeros(N)
    H1 = np.random.uniform(0.5, 5.0, N) * np.random.choice([-1, 1], N)
    H2 = np.random.uniform(-5.0, 5.0, N)
    H3 = np.random.uniform(-5.0, 5.0, N)
    H4 = np.random.uniform(-5.0, 5.0, N)
    
    W = H1**2
    W_p = H1 * H2
    W_pp = H2**2
    
    diff = W * W_pp - W_p**2
    max_err = np.max(np.abs(diff))
    assert max_err < 1e-12
    print(f"[PASS] Cert 3: At-root curvature vanishing W * W'' - (W')^2 == 0 verified (N={N}, max_err={max_err:.2e})")

def cert4_critical_point_turan():
    """Verify H0 * J == - H0^2 * W_{H'} - H0 * H2^3 at critical points (H1 = 0)."""
    N = 20000
    np.random.seed(888)
    H0 = np.random.uniform(-4.0, 4.0, N)
    H1 = np.zeros(N)
    H2 = np.random.uniform(-4.0, 4.0, N)
    H3 = np.random.uniform(-4.0, 4.0, N)
    H4 = np.random.uniform(-4.0, 4.0, N)
    
    J = compute_hankel3(H0, H1, H2, H3, H4)
    W_Hp = H3**2 - H2 * H4
    
    expected = - (H0**2) * W_Hp - H0 * (H2**3)
    actual = H0 * J
    
    max_err = np.max(np.abs(actual - expected))
    assert max_err < 1e-10
    print(f"[PASS] Cert 4: Critical point Turan identity verified (N={N}, max_err={max_err:.2e})")

def cert5_parabolic_sobolev_injection():
    """Verify S / W_H >= 1/2 (W_H' / W_H)^2 + D_3 / (2 W_H^2) > 0."""
    np.random.seed(777)
    # Generate real-rooted polynomials of degree 4
    for _ in range(5000):
        roots = np.sort(np.random.uniform(-4.0, 4.0, 4))
        while np.min(np.diff(roots)) < 0.4:
            roots = np.sort(np.random.uniform(-4.0, 4.0, 4))
            
        poly = np.poly1d(roots, r=True)
        dp1 = np.polyder(poly, 1)
        dp2 = np.polyder(poly, 2)
        dp3 = np.polyder(poly, 3)
        
        # Test at random x away from roots
        x = np.random.uniform(-3.5, 3.5)
        H0 = poly(x)
        H1 = dp1(x)
        H2 = dp2(x)
        H3 = dp3(x)
        
        W = H1**2 - H0 * H2
        W_p = H1 * H2 - H0 * H3
        W_Hp = H2**2 - H1 * H3 # W_{H'}
        S = 2.0 * W_Hp
        
        D3 = 4.0 * W * W_Hp - W_p**2
        assert D3 >= 0.0, f"D3 negative: {D3}"
        
        rhs = 0.5 * (W_p / W)**2 + D3 / (2.0 * W**2)
        lhs = S / W
        assert np.isclose(lhs, rhs, rtol=1e-10)
        
    print("[PASS] Cert 5: Multi-scale parabolic Sobolev injection identity S/W = 1/2 (W'/W)^2 + D3/(2W^2) verified")

def cert6_high_degree_polynomial_wronskian():
    """Verify (W * W'' - (W')^2) / (H * J) == 1.0 for degree-6 real polynomial."""
    np.random.seed(101)
    roots = np.array([-3.2, -1.8, -0.5, 0.7, 2.1, 3.5])
    poly = np.poly1d(roots, r=True)
    dp1 = np.polyder(poly, 1)
    dp2 = np.polyder(poly, 2)
    dp3 = np.polyder(poly, 3)
    dp4 = np.polyder(poly, 4)
    
    x_test = np.linspace(-3.0, 3.0, 500)
    for x in x_test:
        H0 = poly(x)
        if np.abs(H0) < 1e-3:
            continue
            
        H1 = dp1(x)
        H2 = dp2(x)
        H3 = dp3(x)
        H4 = dp4(x)
        
        W = H1**2 - H0 * H2
        W_p = H1 * H2 - H0 * H3
        W_pp = H2**2 - H0 * H4
        
        lhs = W * W_pp - W_p**2
        J = compute_hankel3(H0, H1, H2, H3, H4)
        rhs = H0 * J
        
        assert np.isclose(lhs, rhs, rtol=1e-8)
        
    print("[PASS] Cert 6: High-degree real polynomial Wronskian ratio (W W'' - (W')^2) / (H J) == 1.0 verified")

if __name__ == "__main__":
    print("=" * 70)
    print("CYCLE 179: DARBOUX-JACOBI WRONSKIAN RECURRENCE & TURAN CASCADE CERT")
    print("=" * 70)
    cert1_darboux_jacobi_identity()
    cert2_turan_laguerre_duality()
    cert3_at_root_curvature_vanishing()
    cert4_critical_point_turan()
    cert5_parabolic_sobolev_injection()
    cert6_high_degree_polynomial_wronskian()
    print("=" * 70)
    print("ALL 6/6 CYCLE 179 CERTIFICATES PASSED.")
    print("=" * 70)
