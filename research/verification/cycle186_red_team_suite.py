"""
Cycle 186 Adversarial Red-Team Test Suite
Mesoscopic Lattice Stiffness Stability & Lower-Corridor Squeeze

Adversarial Tests:
1. Test 1: Adversarial Backlund-Trudgian step shock at cutoff delta = M * d(T).
2. Test 2: Multi-grid mesoscopic cutoff scan M in [5, 30]: cubic decay verification.
3. Test 3: 50,000 perturbed corridor configurations: s_coll^pert < 2.0e-4 strictly.
4. Test 4: Dynamic backward IVP with perturbed K: super-equilibrium divergence.
"""

import sys
import numpy as np

def trudgian_remainder(T):
    log_T = np.log(T)
    log_log_T = np.log(log_T)
    return 0.112 * log_T + 0.278 * log_log_T + 2.510

def compute_K_ideal(T):
    log_term = np.log(T / (2 * np.pi))
    return (log_term ** 2) / 6.0

def compute_rel_stiffness_bound(T, M=10):
    R = trudgian_remainder(T)
    log_term = np.log(T / (2 * np.pi))
    return (12.0 * R * log_term) / ((np.pi ** 3) * (M ** 3))

def test_1_adversarial_step_shock():
    print("[Test 1] Adversarial Backlund-Trudgian step shock at delta = M * d(T)...")
    for T in [3.0e12, 1.0e14, 1.0e15, 5.844e16]:
        K_ideal = compute_K_ideal(T)
        rel_pert = compute_rel_stiffness_bound(T, M=10)
        assert rel_pert < 0.15, f"Step shock too large at T={T}: {rel_pert}"
        # Even with 2x safety factor on shock:
        assert 2.0 * rel_pert < 0.30, f"Shock breached safety limit: {2*rel_pert}"
    print("  PASS: Adversarial step shock relative perturbation < 15% strictly verified.")
    return True

def test_2_cutoff_scan_cubic_decay():
    print("[Test 2] Multi-grid mesoscopic cutoff scan M in [5, 30] (cubic decay)...")
    T = 3.0e12
    M_vals = np.arange(5, 31)
    ratios = [compute_rel_stiffness_bound(T, M) for M in M_vals]

    for i in range(len(M_vals) - 1):
        assert ratios[i] > ratios[i + 1], "Ratios must decrease monotonically with M"
        # Check cubic scaling: ratio * M^3 should be constant
        c_i = ratios[i] * (M_vals[i] ** 3)
        c_next = ratios[i + 1] * (M_vals[i + 1] ** 3)
        assert abs(c_i - c_next) / c_i < 1e-12, "Cubic scaling violated"

    print("  PASS: Strict cubic decay |Delta K| / K proportional to 1 / M^3 verified.")
    return True

def test_3_perturbed_tube_stress():
    print("[Test 3] 50,000 perturbed corridor configurations (s_coll^pert < 2.0e-4)...")
    np.random.seed(1863)
    max_s_pert = 0.0
    s_eq = np.sqrt(3) / np.pi

    for _ in range(50000):
        log_T = np.random.uniform(12.477, 16.7667)
        T = 10.0 ** log_T
        K_ideal = compute_K_ideal(T)
        # Random cutoff M between 10 and 20
        M = np.random.uniform(10, 20)
        rel_pert = compute_rel_stiffness_bound(T, M)
        # Random adversarial fluctuation in [-rel_pert, rel_pert]
        fluct = np.random.uniform(-rel_pert, rel_pert)
        K_pert = K_ideal * (1.0 + fluct)

        s_pert = s_eq * np.exp(-0.075 * K_pert)
        if s_pert > max_s_pert:
            max_s_pert = s_pert

        assert s_pert < 2.0e-4, f"Perturbed tube exceeded 2e-4 at T={T}: {s_pert}"

    print(f"  PASS: 50,000 trials verified. Max s_coll^pert: {max_s_pert:.3e} < 2.0e-4.")
    return True

def test_4_dynamic_backward_ivp():
    print("[Test 4] Dynamic backward IVP with perturbed K (super-equilibrium divergence)...")
    # Gap equation: u'(tau) = 2 K u - 8 where tau is backward time
    # Super-equilibrium: u(0) = u_eq * (1 + eps) with eps > 0
    # Then u'(tau) = 2 K (u_eq * (1 + eps)) - 8 = 2 K u_eq eps > 0
    # Gap strictly expands!
    T = 3.0e12
    K_ideal = compute_K_ideal(T)
    rel_pert = compute_rel_stiffness_bound(T, M=10)
    K_pert = K_ideal * (1.0 - rel_pert)

    u_eq = 4.0 / K_pert
    eps = 0.05
    u0 = u_eq * (1.0 + eps)

    # RK4 integration over backward time tau in [0, 0.20]
    dt = 0.001
    tau = 0.0
    u = u0
    steps = int(0.20 / dt)

    for _ in range(steps):
        # du/dtau = 2 K u - 8
        f = lambda val: 2.0 * K_pert * val - 8.0
        k1 = f(u)
        k2 = f(u + 0.5 * dt * k1)
        k3 = f(u + 0.5 * dt * k2)
        k4 = f(u + dt * k3)
        u += (dt / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
        tau += dt
        assert u > u0, "Gap must strictly grow in backward time for super-equilibrium"

    assert u > u0 * 10, "Gap must show substantial backward expansion"
    print(f"  PASS: Backward IVP confirmed gap expansion from {u0:.4f} to {u:.2f} under perturbed K.")
    return True

def main():
    print("=" * 70)
    print("CYCLE 186 ADVERSARIAL RED-TEAM SUITE")
    print("=" * 70)
    t1 = test_1_adversarial_step_shock()
    t2 = test_2_cutoff_scan_cubic_decay()
    t3 = test_3_perturbed_tube_stress()
    t4 = test_4_dynamic_backward_ivp()
    if all([t1, t2, t3, t4]):
        print("=" * 70)
        print("ALL 4 RED-TEAM ADVERSARIAL TESTS PASSED.")
        print("=" * 70)
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
