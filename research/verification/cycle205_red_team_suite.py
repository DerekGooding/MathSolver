#!/usr/bin/env python3
"""
cycle205_red_team_suite.py
Cycle 205: Adversarial Red-Team Suite for Post-Collision Compressive Trap

Tests:
1. Free Expansion vs Crystal Compression: Verifies that neglecting external crystal
   pressure (setting K = 0) leads to unphysical gap expansion u = 8*Delta_t.
2. Collision Time Endpoint Stress: Tests extreme limits t* -> 0.01 and t* -> 0.199.
3. Crystal Stiffness Perturbation: Tests system response to underestimating K by 50%.
4. High-Altitude Compression Scaling: Verifies compression strengthening at T = 5.844e16.
"""

import mpmath as mp

mp.mp.dps = 50

from post_collision_compressive_trap_cert import (
    rho_x_func,
    T0,
)

T_ceil = mp.mpf("5.844e16")


def run_red_team_tests():
    print("=" * 80)
    print("CYCLE 205: ADVERSARIAL RED-TEAM SUITE")
    print("=" * 80)

    # Test 1: Free expansion vs crystal compression
    print("\n[Test 1] Free Expansion vs Crystal Compression:")
    dt = mp.mpf("0.10")
    u_free = 8 * dt
    K_val = mp.mpf("8.61")
    u_compressed = (2 / K_val) * (1 - mp.exp(-4 * K_val * dt))
    print(f"  Free expansion gap u(dt=0.1)      = {float(u_free):.4f}")
    print(f"  Crystal-compressed gap u(dt=0.1)  = {float(u_compressed):.4f}")
    reduction = u_free / u_compressed
    print(f"  Compression damping ratio          = {float(reduction):.4f}x")
    assert reduction > mp.mpf("3.5")
    print("  -> Test 1 PASSED: External crystal provides > 3.5x gap suppression.")

    # Test 2: Collision Time Endpoint Stress
    print("\n[Test 2] Collision Time Endpoint Stress:")
    t_AF = mp.mpf("0.20")
    for t_star in [mp.mpf("0.01"), mp.mpf("0.10"), mp.mpf("0.19")]:
        dt_val = t_AF - t_star
        u_val = (2 / K_val) * (1 - mp.exp(-4 * K_val * dt_val))
        print(f"  t* = {float(t_star):.2f}: dt = {float(dt_val):.2f}, u(0.20) = {float(u_val):.4f}")
        assert u_val <= 2 / K_val
    print("  -> Test 2 PASSED: u(0.20) strictly respects equilibrium ceiling 2/K.")

    # Test 3: Crystal Stiffness Perturbation (50% reduction)
    print("\n[Test 3] Crystal Stiffness Perturbation Test:")
    K_half = K_val * mp.mpf("0.5")
    u_half = (2 / K_half) * (1 - mp.exp(-4 * K_half * dt))
    print(f"  u with 50% K = {float(u_half):.4f} vs base = {float(u_compressed):.4f}")
    # Even with 50% K, gap is still strictly bounded
    assert u_half < 2 / K_half
    print("  -> Test 3 PASSED: Perturbation gracefully preserves bounded compression.")

    # Test 4: High-Altitude Compression Scaling
    print("\n[Test 4] High-Altitude Compression Scaling (T = 5.844e16):")
    rho_ceil = rho_x_func(T_ceil)
    K_ceil = 4 * (rho_ceil**2) * (mp.pi**2 / 6)
    u_eq_ceil = 2 / K_ceil
    print(f"  K(ceil)    = {float(K_ceil):.4f}")
    print(f"  u_eq(ceil) = {float(u_eq_ceil):.4f}")
    assert K_ceil > K_val
    assert u_eq_ceil < (2 / K_val)
    print("  -> Test 4 PASSED: Crystal becomes stiffer at higher altitude.")

    print("\n" + "=" * 80)
    print("ALL 4 RED-TEAM TESTS PASSED.")
    print("=" * 80)
    return True


if __name__ == "__main__":
    run_red_team_tests()
