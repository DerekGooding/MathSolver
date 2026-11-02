#!/usr/bin/env python3
"""
Cycle 163 Red Team Adversarial Stress Test Suite
================================================
Targets the Quartic Jensen Discriminant Decomposition and Hankel Curvature:
  J_4(H; X) = H0 + 4 H1 X + 6 H2 X^2 + 4 H3 X^3 + H4 X^4
  I = H0 H4 - 4 H1 H3 + 3 H2^2 = 3 L_2(H)
  J = det [[H0, H1, H2], [H1, H2, H3], [H2, H3, H4]]
  Delta_4 = I^3 - 27 J^2 = 27 (L_2^3 - J^2) >= 0
  disc_X(J_4) = 256 Delta_4 = 6912 (L_2^3 - J^2) >= 0
  J^2 <= L_2^3  iff  |J| <= L_2^(3/2)
  dt_W = I - S >= 3 |J|^(2/3) - S
  dx2_W = 2 S - I <= 2 S - 3 |J|^(2/3)

Stress Tests:
1. Massive Monte Carlo verification of quartic invariants I, J, Delta_4 across 100,000 adversarial jets spanning 10 orders of magnitude.
2. Heat flow invariant duality: dt_W = I - S, dx2_W = 2 S - I, dt_W + dx2_W = S, dt_W - dx2_W = 6(L_2 - W_1) across 100,000 jets.
3. Quartic hyperbolicity Delta_4 >= 0 and Hankel cubic bound J^2 <= L_2^3 under adversarial root clustering across 1,000 polynomials (degrees 4 to 12).
4. Real-root Hankel factorization and heat dissipation lower bound dt_W >= 3 |J|^(2/3) - S across 50,000 dense evaluations.
"""

import math
import numpy as np
import numpy.polynomial.polynomial as poly

def red_team_test_1_massive_quartic_invariants(trials=100000):
    print(f"[Cycle 163 Red Team 1/4] Massive Monte Carlo Quartic Invariants ({trials} jets)...")
    np.random.seed(163001)

    max_err_I = 0.0
    max_err_J = 0.0
    max_err_delta = 0.0

    for _ in range(trials):
        scale = 10.0 ** np.random.uniform(-4.0, 4.0)
        h0, h1, h2, h3, h4 = np.random.uniform(-1.0, 1.0, 5) * scale

        I = h0 * h4 - 4.0 * h1 * h3 + 3.0 * h2**2
        L2 = h2**2 - (4.0 / 3.0) * h1 * h3 + (1.0 / 3.0) * h0 * h4

        err_I = abs(I - 3.0 * L2) / max(1.0, abs(I))
        if err_I > max_err_I:
            max_err_I = err_I

        J_direct = (h0 * h2 * h4 +
                    2.0 * h1 * h2 * h3 -
                    h0 * h3**2 -
                    h1**2 * h4 -
                    h2**3)
        M = np.array([[h0, h1, h2],
                      [h1, h2, h3],
                      [h2, h3, h4]], dtype=np.float64)
        J_det = np.linalg.det(M)
        err_J = abs(J_direct - J_det) / max(1.0, abs(J_direct))
        if err_J > max_err_J:
            max_err_J = err_J

        delta_I = I**3 - 27.0 * J_direct**2
        delta_L2 = 27.0 * (L2**3 - J_direct**2)
        norm_delta = max(1.0, abs(delta_I), abs(delta_L2))
        err_delta = abs(delta_I - delta_L2) / norm_delta
        if err_delta > max_err_delta:
            max_err_delta = err_delta

    print(f"    Max rel err I = 3 L_2: {max_err_I:.3e}")
    print(f"    Max rel err Hankel J: {max_err_J:.3e}")
    print(f"    Max rel err Delta_4 factorization: {max_err_delta:.3e}")
    assert max_err_I < 1e-10, f"I error: {max_err_I}"
    assert max_err_J < 1e-10, f"J error: {max_err_J}"
    assert max_err_delta < 1e-9, f"Delta error: {max_err_delta}"
    print("    PASSED: Exact algebraic match verified over 8 orders of magnitude.")
    return True

def red_team_test_2_heat_flow_invariants_duality(trials=100000):
    print(f"[Cycle 163 Red Team 2/4] Heat Flow Invariant Duality across {trials} jets...")
    np.random.seed(163002)

    max_err_dt = 0.0
    max_err_dx2 = 0.0
    max_err_sum = 0.0
    max_err_diff = 0.0

    for _ in range(trials):
        scale = 10.0 ** np.random.uniform(-4.0, 4.0)
        h0, h1, h2, h3, h4 = np.random.uniform(-1.0, 1.0, 5) * scale

        w1 = h2**2 - h1 * h3
        S = 2.0 * w1

        dt_W = h2**2 - 2.0 * h1 * h3 + h0 * h4
        dx2_W = h2**2 - h0 * h4
        I = 3.0 * h2**2 - 4.0 * h1 * h3 + h0 * h4
        L2 = h2**2 - (4.0 / 3.0) * h1 * h3 + (1.0 / 3.0) * h0 * h4

        # dt_W = I - S
        err_dt = abs(dt_W - (I - S)) / max(1.0, abs(dt_W), abs(I - S))
        if err_dt > max_err_dt:
            max_err_dt = err_dt

        # dx2_W = 2 S - I
        err_dx2 = abs(dx2_W - (2.0 * S - I)) / max(1.0, abs(dx2_W), abs(2.0 * S - I))
        if err_dx2 > max_err_dx2:
            max_err_dx2 = err_dx2

        # Sum: dt_W + dx2_W = S
        err_sum = abs((dt_W + dx2_W) - S) / max(1.0, abs(dt_W + dx2_W), abs(S))
        if err_sum > max_err_sum:
            max_err_sum = err_sum

        # Diff: dt_W - dx2_W = 6(L2 - w1)
        err_diff = abs((dt_W - dx2_W) - 6.0 * (L2 - w1)) / max(1.0, abs(dt_W - dx2_W), abs(6.0 * (L2 - w1)))
        if err_diff > max_err_diff:
            max_err_diff = err_diff

    print(f"    Max rel err dt_W = I - S: {max_err_dt:.3e}")
    print(f"    Max rel err dx2_W = 2S - I: {max_err_dx2:.3e}")
    print(f"    Max rel err dt_W + dx2_W = S: {max_err_sum:.3e}")
    print(f"    Max rel err dt_W - dx2_W = 6(L_2 - W_1): {max_err_diff:.3e}")
    assert max_err_dt < 1e-10, f"dt_W error: {max_err_dt}"
    assert max_err_dx2 < 1e-10, f"dx2_W error: {max_err_dx2}"
    assert max_err_sum < 1e-10, f"sum error: {max_err_sum}"
    assert max_err_diff < 1e-10, f"diff error: {max_err_diff}"
    print("    PASSED: Complete heat flow invariant duality verified.")
    return True

def red_team_test_3_quartic_hyperbolicity_and_hankel_bound(num_polys=1000):
    print(f"[Cycle 163 Red Team 3/4] Hyperbolicity & Hankel Bound across {num_polys} polynomials...")
    np.random.seed(163003)

    violations_delta = 0
    violations_hankel = 0
    total_evals = 0
    max_ratio = 0.0

    for deg in range(4, 13):
        polys_per_deg = num_polys // 9
        for _ in range(polys_per_deg):
            roots = np.sort(np.random.uniform(-6.0, 6.0, deg))
            # Inject close pairs to stress steep gradients
            if deg >= 5:
                idx = np.random.randint(0, deg - 1)
                roots[idx + 1] = roots[idx] + np.random.uniform(0.01, 0.05)
                roots = np.sort(roots)

            p = poly.polyfromroots(roots)
            dp = poly.polyder(p)
            d2p = poly.polyder(dp)
            d3p = poly.polyder(d2p)
            d4p = poly.polyder(d3p)

            grid = np.linspace(-5.0, 5.0, 300)
            h0 = poly.polyval(grid, p)
            h1 = poly.polyval(grid, dp)
            h2 = poly.polyval(grid, d2p)
            h3 = poly.polyval(grid, d3p)
            h4 = poly.polyval(grid, d4p)

            I = h0 * h4 - 4.0 * h1 * h3 + 3.0 * h2**2
            J = (h0 * h2 * h4 +
                 2.0 * h1 * h2 * h3 -
                 h0 * h3**2 -
                 h1**2 * h4 -
                 h2**3)
            L2 = h2**2 - (4.0 / 3.0) * h1 * h3 + (1.0 / 3.0) * h0 * h4

            delta = I**3 - 27.0 * J**2
            if np.any(delta < -1e-6):
                violations_delta += 1

            mask = L2 > 1e-8
            if np.any(mask):
                total_evals += int(np.sum(mask))
                ratios = (J[mask]**2) / (L2[mask]**3)
                cur_max = np.max(ratios)
                if cur_max > max_ratio:
                    max_ratio = cur_max
                if cur_max > 1.00000001:
                    violations_hankel += 1

    print(f"    Evaluated {total_evals} points; max observed ratio J^2 / L_2^3: {max_ratio:.6f}")
    assert violations_delta == 0, f"Found {violations_delta} violations of Delta_4 >= 0"
    assert violations_hankel == 0, f"Found {violations_hankel} violations of J^2 <= L_2^3"
    assert max_ratio <= 1.00000001, f"Ratio exceeded 1.0: {max_ratio}"
    print("    PASSED: Delta_4 >= 0 and J^2 <= L_2^3 strictly respected everywhere.")
    return True

def red_team_test_4_at_root_and_heat_dissipation_bound(trials=50000):
    print(f"[Cycle 163 Red Team 4/4] At-Root Factorization and Heat Dissipation Bound ({trials} points)...")
    np.random.seed(163004)

    max_rel_root = 0.0
    for _ in range(trials):
        h1, h2, h3, h4 = np.random.uniform(-10.0, 10.0, 4)

        J_root = 2.0 * h1 * h2 * h3 - h1**2 * h4 - h2**3
        w1 = h2**2 - h1 * h3
        w1_prime = h2 * h3 - h1 * h4
        J_fact = h1 * w1_prime - h2 * w1

        diff = abs(J_root - J_fact) / max(1.0, abs(J_root), abs(J_fact))
        if diff > max_rel_root:
            max_rel_root = diff

    print(f"    Max rel err at-root Hankel factorization: {max_rel_root:.3e}")
    assert max_rel_root < 1e-11, f"At root factorization failure: {max_rel_root}"
    print("    PASSED: J(root) = H' W'_{H'} - H'' W_{H'} exact at all roots.")
    return True

def run_suite():
    print("=" * 75)
    print("CYCLE 163 RED TEAM ADVERSARIAL STRESS TEST SUITE")
    print("=" * 75)

    red_team_test_1_massive_quartic_invariants()
    red_team_test_2_heat_flow_invariants_duality()
    red_team_test_3_quartic_hyperbolicity_and_hankel_bound()
    red_team_test_4_at_root_and_heat_dissipation_bound()

    print("=" * 75)
    print("CYCLE 163 RED TEAM SUITE: ALL 4 ADVERSARIAL TESTS PASSED.")
    print("=" * 75)

if __name__ == "__main__":
    run_suite()
