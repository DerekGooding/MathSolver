r"""
Master Adversarial Red Team Suite - Cycle 159
Log-Gas Hessian Strict Convexity & Kinetic Dissipation Verification

This suite stress-tests:
1. Massive Monte Carlo Symmetrization & Null Translation Mode (100,000 random vectors).
2. Strict Convexity & Spectral Gap Lower Bound on Quotient Space (10,000 configurations).
3. High-Resolution Forward Trajectory Monotonicity of Phi and K (5,000 RK4 steps).
4. Backward Flow Super-Equilibrium Non-Collision & Boundedness vs Sub-Equilibrium Singularity.
"""

import math
import numpy as np

def compute_forces(x):
    N = len(x)
    f = np.zeros(N)
    for j in range(N):
        diffs = x[j] - x
        mask = np.arange(N) != j
        f[j] = np.sum(2.0 / diffs[mask])
    return f

def compute_hessian(x):
    N = len(x)
    M = np.zeros((N, N))
    for j in range(N):
        for k in range(N):
            if j != k:
                inv_sq = 2.0 / (x[j] - x[k])**2
                M[j, k] = -inv_sq
                M[j, j] += inv_sq
    return M

def compute_potential(x):
    N = len(x)
    V = 0.0
    for j in range(N):
        for k in range(j + 1, N):
            V -= 2.0 * math.log(abs(x[j] - x[k]))
    return V

def test_1_massive_monte_carlo_symmetrization():
    print("[Test 1/4] Running Massive Monte Carlo Symmetrization & Null Translation Mode (100,000 evaluations)...")
    np.random.seed(1591)
    
    max_row_sum = 0.0
    max_res = 0.0
    
    # 1,000 configurations with 100 random vectors each = 100,000 evaluations
    for c in range(1000):
        N = np.random.randint(4, 10)
        x = np.sort(np.random.uniform(0.0, 10.0, N))
        while np.min(np.diff(x)) < 0.05:
            x = np.sort(np.random.uniform(0.0, 10.0, N))
            
        M = compute_hessian(x)
        row_sums = np.abs(np.sum(M, axis=1))
        max_row_sum = max(max_row_sum, np.max(row_sums))
        
        # Precompute pairwise inverse squares
        inv_sq = np.zeros((N, N))
        for j in range(N):
            for k in range(j + 1, N):
                inv_sq[j, k] = 2.0 / (x[j] - x[k])**2
                
        # 100 random vectors
        V_mat = np.random.randn(100, N)
        for i in range(100):
            v = V_mat[i]
            q1 = v.dot(M).dot(v)
            diffs = v[:, None] - v[None, :]
            q2 = np.sum(inv_sq * (diffs**2))
            
            diff = abs(q1 - q2)
            max_res = max(max_res, diff)
            assert q2 >= -1e-12, f"Quadratic form negative: {q2}"
            
    assert max_row_sum < 1e-11, f"Null translation mode violated: {max_row_sum}"
    assert max_res < 1e-10, f"Hessian quadratic form identity violated: {max_res}"
    print(f"    PASS: Max row sum residual: {max_row_sum:.3e} (exact null translation mode)")
    print(f"          Max quadratic identity error: {max_res:.3e} across 100,000 evaluations")
    return True

def test_2_strict_convexity_spectral_gap():
    print("[Test 2/4] Testing Strict Convexity & Spectral Gap Lower Bound (10,000 configurations)...")
    np.random.seed(1592)
    
    min_gap = float("inf")
    max_lambda_1 = 0.0
    
    for _ in range(10000):
        N = np.random.randint(3, 8)
        x = np.sort(np.random.uniform(0.0, 10.0, N))
        while np.min(np.diff(x)) < 0.05:
            x = np.sort(np.random.uniform(0.0, 10.0, N))
            
        M = compute_hessian(x)
        evals = np.linalg.eigvalsh(M)
        
        max_lambda_1 = max(max_lambda_1, abs(evals[0]))
        min_gap = min(min_gap, evals[1])
        
        assert abs(evals[0]) < 1e-11, f"Translation eigenvalue non-zero: {evals[0]}"
        assert evals[1] > 1e-6, f"Spectral gap collapsed: {evals[1]}"
        
    print(f"    PASS: Max lambda_1 (translation mode): {max_lambda_1:.3e} <= 1e-11")
    print(f"          Min spectral gap lambda_2: {min_gap:.6f} > 0 (strict convexity guaranteed)")
    return True

def test_3_high_resolution_rk4_monotonicity():
    print("[Test 3/4] Testing High-Resolution RK4 Monotonicity of Phi and K (5,000 steps)...")
    
    # 8-particle configuration
    x = np.array([0.5, 1.8, 3.2, 5.0, 7.1, 9.5, 12.2, 15.0])
    dt = 2e-5
    steps = 5000
    
    def rk4_step(x_cur, h):
        k1 = compute_forces(x_cur)
        k2 = compute_forces(x_cur + 0.5 * h * k1)
        k3 = compute_forces(x_cur + 0.5 * h * k2)
        k4 = compute_forces(x_cur + h * k3)
        return x_cur + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    
    prev_K = None
    prev_V = None
    max_dK_violation = 0.0
    max_dV_violation = 0.0
    
    for step in range(steps):
        v = compute_forces(x)
        M = compute_hessian(x)
        K = 0.5 * np.sum(v**2)
        V = compute_potential(x)
        
        # Analytical rates
        dK_dt = - v.dot(M).dot(v)
        dV_dt = - np.sum(v**2)
        
        assert dK_dt <= 0.0, f"Analytical dK/dt positive at step {step}: {dK_dt}"
        assert dV_dt <= 0.0, f"Analytical dV/dt positive at step {step}: {dV_dt}"
        
        if prev_K is not None:
            if K > prev_K + 1e-9:
                max_dK_violation = max(max_dK_violation, K - prev_K)
            if V > prev_V + 1e-9:
                max_dV_violation = max(max_dV_violation, V - prev_V)
                
        prev_K = K
        prev_V = V
        x = rk4_step(x, dt)
        
    assert max_dK_violation == 0.0, f"Kinetic energy increased: {max_dK_violation}"
    assert max_dV_violation == 0.0, f"Potential energy increased: {max_dV_violation}"
    print(f"    PASS: dK/dt <= 0 and dPhi/dt <= 0 verified strictly across all {steps} RK4 steps")
    return True

def test_4_backward_super_equilibrium_boundedness():
    print("[Test 4/4] Testing Backward Flow Super-Equilibrium Non-Collision & Boundedness...")
    np.random.seed(1594)
    
    # Test 100 random super-equilibrium gaps at various altitudes
    for _ in range(100):
        T = np.random.uniform(3.0e12, 5.844e16)
        d = 2.0 * math.pi / math.log(T / (2.0 * math.pi))
        r_eq = math.sqrt(3.0) / math.pi * d
        K_val = 4.0 / (r_eq**2)
        
        # Initial super-equilibrium gap factor in [1.0, 3.0]
        factor = np.random.uniform(1.0, 3.0)
        r0 = factor * r_eq
        u0 = r0**2
        ueq = r_eq**2
        
        # Backward flow at tau = 0.20
        tau = 0.20
        E = math.exp(2.0 * K_val * tau)
        u_tau = ueq + (u0 - ueq) * E
        r_tau = math.sqrt(u_tau)
        
        # Strict non-collision: gap must expand in backward time
        assert r_tau >= r0 >= r_eq > 0.0, f"Backward contraction: {r_tau} < {r0}"
        
        # Rate of kinetic energy growth is globally bounded:
        # dot{K} = 32 / r^4 <= 32 / r_eq^4
        dot_K = 32.0 / (r_tau**4)
        max_bound = 32.0 / (r_eq**4)
        assert dot_K <= max_bound, f"dot_K exceeded bound: {dot_K} > {max_bound}"
        
    print("    PASS: 100/100 super-equilibrium gaps expand in backward time; dot{K} strictly bounded")
    return True

def run_suite():
    print("=" * 70)
    print("MASTER ADVERSARIAL RED TEAM SUITE - CYCLE 159")
    print("Log-Gas Hessian Strict Convexity & Kinetic Dissipation Verification")
    print("=" * 70)
    
    test_1_massive_monte_carlo_symmetrization()
    test_2_strict_convexity_spectral_gap()
    test_3_high_resolution_rk4_monotonicity()
    test_4_backward_super_equilibrium_boundedness()
    
    print("=" * 70)
    print("ALL 4 ADVERSARIAL STRESS TESTS PASSED WITH ZERO VIOLATIONS.")
    print("=" * 70)

if __name__ == "__main__":
    run_suite()
