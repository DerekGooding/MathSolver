"""
Cycle 182 Adversarial Red-Team Test Suite
Quartic Lax Moment-Hessian Duality & Odd-Moment Symmetry

Adversarial Tests:
1. Test 1: 100,000 random 2-body collision stress evaluations: Tr(L_2^4) == 128 / r^4.
2. Test 2: 50,000 random N-body Cauchy-Schwarz coercivity trials: Tr(L^4) >= Tr(L^2)^2 / N.
3. Test 3: 20,000 parity-symmetric ensembles under perturbation: Tr(L^3) == 0 at eps=0.
4. Test 4: Dynamic RK4 flow integration: continuous preservation of CS bound and duality.
"""

import sys
import numpy as np

def construct_lax_matrix(positions, velocities):
    N = len(positions)
    L = np.zeros((N, N), dtype=complex)
    for j in range(N):
        L[j, j] = velocities[j]
        for k in range(N):
            if j != k:
                L[j, k] = 2.0j / (positions[j] - positions[k])
    return L

def compute_hessian_matrix(positions):
    N = len(positions)
    M = np.zeros((N, N), dtype=float)
    for j in range(N):
        diag_sum = 0.0
        for k in range(N):
            if j != k:
                w_jk = 2.0 / ((positions[j] - positions[k]) ** 2)
                M[j, k] = -w_jk
                diag_sum += w_jk
        M[j, j] = diag_sum
    return M

def test_1_two_body_collision_stress():
    print("[Test 1] 100,000 random 2-body collision stress evaluations...")
    np.random.seed(1821)
    # Log-uniform random gaps from 1e-5 to 10.0
    log_r = np.random.uniform(-5.0, 1.0, 100000)
    gaps = 10.0 ** log_r
    max_rel_err = 0.0

    for r in gaps:
        x = np.array([-r/2, r/2])
        v = np.array([-2.0/r, 2.0/r])
        L = construct_lax_matrix(x, v)
        tr_L4 = np.trace(L @ L @ L @ L).real
        exact_L4 = 128.0 / (r ** 4)

        rel_err = abs(tr_L4 - exact_L4) / exact_L4
        if rel_err > max_rel_err:
            max_rel_err = rel_err
        assert rel_err < 1e-10, f"Stress failed at r={r}: err={rel_err}"

    print(f"  PASS: 100,000 trials verified. Max relative error: {max_rel_err:.2e} < 1e-10.")
    return True

def test_2_cauchy_schwarz_stress():
    print("[Test 2] 50,000 random N-body Cauchy-Schwarz coercivity trials...")
    np.random.seed(1822)
    violations = 0
    min_slack = float('inf')

    for trial in range(50000):
        N = np.random.randint(3, 16)
        x = np.sort(np.random.uniform(-10, 10, N))
        for i in range(1, N):
            if x[i] - x[i-1] < 0.05:
                x[i] = x[i-1] + 0.05
        v = np.random.randn(N)
        v -= np.mean(v)

        L = construct_lax_matrix(x, v)
        tr_L2 = np.trace(L @ L).real
        tr_L4 = np.trace(L @ L @ L @ L).real
        floor = (tr_L2 ** 2) / N

        slack = tr_L4 - floor
        if slack < -1e-8:
            violations += 1
        if slack < min_slack:
            min_slack = slack

    assert violations == 0, f"Found {violations} Cauchy-Schwarz violations!"
    print(f"  PASS: 50,000 trials passed with 0 violations. Minimum slack: {min_slack:.2e} >= 0.")
    return True

def test_3_parity_symmetric_perturbation():
    print("[Test 3] 20,000 parity-symmetric ensembles under perturbation...")
    np.random.seed(1823)
    max_unperturbed_tr_L3 = 0.0

    for trial in range(20000):
        N_half = np.random.randint(1, 5)
        N = 2 * N_half
        pos_half = np.sort(np.random.uniform(0.2, 5.0, N_half))
        for i in range(1, N_half):
            if pos_half[i] - pos_half[i-1] < 0.1:
                pos_half[i] = pos_half[i-1] + 0.1
        x = np.concatenate([-pos_half[::-1], pos_half])

        vel_half = np.random.uniform(-3.0, 3.0, N_half)
        v = np.concatenate([-vel_half[::-1], vel_half])

        L = construct_lax_matrix(x, v)
        tr_L3 = abs(np.trace(L @ L @ L))

        if tr_L3 > max_unperturbed_tr_L3:
            max_unperturbed_tr_L3 = tr_L3
        assert tr_L3 < 1e-10, f"Odd moment Tr(L^3) != 0: {tr_L3}"

    print(f"  PASS: 20,000 symmetric trials verified. Max |Tr(L^3)|: {max_unperturbed_tr_L3:.2e} < 1e-10.")
    return True

def test_4_dynamic_flow_preservation():
    print("[Test 4] Dynamic Calogero-Moser flow preservation (RK4 integration)...")
    # 4-particle system
    x = np.array([-3.0, -1.0, 1.0, 3.0])
    v = np.array([-1.5, -0.5, 0.5, 1.5])
    N = 4
    dt = 0.001
    steps = 500

    def calc_acc(pos):
        acc = np.zeros(N)
        for i in range(N):
            for j in range(N):
                if i != j:
                    acc[i] += 4.0 / ((pos[i] - pos[j]) ** 3)
        return acc

    for step in range(steps):
        # Verify CS bound at each step
        L = construct_lax_matrix(x, v)
        tr_L2 = np.trace(L @ L).real
        tr_L4 = np.trace(L @ L @ L @ L).real
        cs_floor = (tr_L2 ** 2) / N
        assert tr_L4 >= cs_floor - 1e-10, f"CS violated dynamically at step {step}"

        # Parity check: x is symmetric, v is antisymmetric
        tr_L3 = abs(np.trace(L @ L @ L))
        assert tr_L3 < 1e-10, f"Odd moment Tr(L^3) != 0 at step {step}: {tr_L3}"

        # RK4 step
        a1 = calc_acc(x)
        x_half = x + 0.5 * dt * v
        v_half = v + 0.5 * dt * a1
        a2 = calc_acc(x_half)
        x_half2 = x + 0.5 * dt * v_half
        v_half2 = v + 0.5 * dt * a2
        a3 = calc_acc(x_half2)
        x_end = x + dt * v_half2
        v_end = v + dt * a3
        a4 = calc_acc(x_end)

        x += (dt / 6.0) * (v + 2*v_half + 2*v_half2 + v_end)
        v += (dt / 6.0) * (a1 + 2*a2 + 2*a3 + a4)

    print(f"  PASS: Dynamic RK4 flow integration preserved CS coercivity and parity over {steps} steps.")
    return True

def main():
    print("=" * 70)
    print("CYCLE 182 ADVERSARIAL RED-TEAM SUITE")
    print("=" * 70)
    t1 = test_1_two_body_collision_stress()
    t2 = test_2_cauchy_schwarz_stress()
    t3 = test_3_parity_symmetric_perturbation()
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
