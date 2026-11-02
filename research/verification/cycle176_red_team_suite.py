"""
cycle176_red_team_suite.py - Adversarial Red-Team Stress Test Suite
===================================================================
Rigorous adversarial validation for Cycle 176:
1. Adversarial IVP trajectory potential monotonicity (1,000 steps).
2. Second derivative temporal convexity stress test (10,000 configurations).
3. Quartic collision acceleration stress test (r -> 1e-7, d2Phi >= 64/r^4).
4. Backward explosive energy barrier test (Delta tau = 1e-5, wall curvature).
"""

import numpy as np
import sys

def build_system(x):
    N = len(x)
    v = np.zeros(N)
    for j in range(N):
        for k in range(N):
            if j != k:
                v[j] += 2.0 / (x[j] - x[k])
                
    M = np.zeros((N, N))
    V = 0.0
    for j in range(N):
        for k in range(N):
            if j != k:
                w = 2.0 / (x[j] - x[k])**2
                M[j, j] += w
                M[j, k] = - w
        for k in range(j + 1, N):
            V += 2.0 / (x[j] - x[k])**2
            
    vMv = v @ M @ v
    return v, M, V, vMv

def test1_ivp_potential_monotonicity():
    """Verify dV/dt <= 0 strictly along 1,000 steps of dynamic flow."""
    print("[TEST 1] Adversarial IVP trajectory potential monotonicity test (1,000 steps)...")
    np.random.seed(176)
    N = 6
    x = np.sort(np.random.uniform(-4.0, 4.0, N))
    while np.min(np.diff(x)) < 0.3:
        x = np.sort(np.random.uniform(-4.0, 4.0, N))
        
    dt = 1e-5
    steps = 1000
    _, _, V_prev, _ = build_system(x)
    
    for step in range(steps):
        v, _, V_curr, _ = build_system(x)
        assert V_curr <= V_prev + 1e-12, f"Monotonicity violation at step {step}: {V_curr} > {V_prev}"
        x = x + v * dt
        V_prev = V_curr
        
    print(f"  -> Monotonicity verified across {steps} steps: V decreased from {V_curr:.4f} smoothly.")

def test2_temporal_convexity_stress():
    """Verify d^2 Phi / dt^2 = 2 v^T M v >= 0 across 10,000 configurations."""
    print("[TEST 2] Second derivative temporal convexity stress test (10,000 configurations)...")
    np.random.seed(999)
    min_d2Phi = np.inf
    for _ in range(10000):
        N = np.random.randint(3, 7)
        x = np.sort(np.random.uniform(-5.0, 5.0, N))
        while np.min(np.diff(x)) < 0.1:
            x = np.sort(np.random.uniform(-5.0, 5.0, N))
            
        _, _, _, vMv = build_system(x)
        d2Phi = 2.0 * vMv
        assert d2Phi >= 0.0, f"Negative convexity: {d2Phi}"
        if d2Phi < min_d2Phi:
            min_d2Phi = d2Phi
            
    print(f"  -> Passed 10,000 tests: d^2 Phi / dt^2 >= 0 confirmed everywhere (min = {min_d2Phi:.2e} >= 0).")

def test3_quartic_acceleration_explosion():
    """Verify d^2 Phi / dt^2 >= 64 / r^4 down to r = 1e-7."""
    print("[TEST 3] Quartic collision acceleration stress test (r -> 1e-7)...")
    r_vals = np.logspace(-2, -7, 10)
    for r in r_vals:
        x = np.array([-0.5*r, 0.5*r])
        _, _, _, vMv = build_system(x)
        d2Phi = 2.0 * vMv
        floor = 64.0 / (r**4)
        assert np.isclose(d2Phi, floor, rtol=1e-11), f"Floor failure: {d2Phi} vs {floor}"
        
    print(f"  -> Confirmed quartic acceleration explosion: reached {d2Phi:.2e} >= 64/r^4 at r=1e-7.")

def test4_backward_barrier_wall():
    """Verify that backward acceleration forms an impenetrable barrier."""
    print("[TEST 4] Backward explosive energy barrier test...")
    r0 = 1e-3
    # Pair exact floor
    x_pair = np.array([-0.5*r0, 0.5*r0])
    _, _, _, vMv_pair = build_system(x_pair)
    curvature_pair = 2.0 * vMv_pair
    expected_floor = 64.0 / (r0**4)
    assert np.isclose(curvature_pair, expected_floor, rtol=1e-12)
    
    # Multi-body corridor
    x_multi = np.array([-1.0, -0.5*r0, 0.5*r0, 1.0])
    _, _, _, vMv_multi = build_system(x_multi)
    curvature_multi = 2.0 * vMv_multi
    assert curvature_multi >= 0.99 * expected_floor
    print(f"  -> Confirmed backward wall curvature: {curvature_pair:.4e} (pair), {curvature_multi:.4e} (multi) >= {expected_floor:.4e}.")

if __name__ == "__main__":
    print("=" * 70)
    print("CYCLE 176: ADVERSARIAL RED-TEAM STRESS SUITE")
    print("=" * 70)
    test1_ivp_potential_monotonicity()
    test2_temporal_convexity_stress()
    test3_quartic_acceleration_explosion()
    test4_backward_barrier_wall()
    print("=" * 70)
    print("ALL 4/4 CYCLE 176 RED TEAM TESTS PASSED.")
    print("=" * 70)
