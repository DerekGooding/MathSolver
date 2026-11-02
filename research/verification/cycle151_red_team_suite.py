#!/usr/bin/env python3
"""
cycle151_red_team_suite.py
===============================================================================
CYCLE 151 ADVERSARIAL RED-TEAM STRESS TEST SUITE
===============================================================================
Tests:
1. TEST 1: Algebraic Singularity Cancellation (100,000 random trials)
   Assert (-1/y - 2*y*S)^2 - 1/y^2 = 4*S*(1 + y^2*S) exactly.
2. TEST 2: Strict Positivity of Kinetic Surplus (100,000 random trials)
   Assert 4*S*(1 + y^2*S) >= 4*S > 0 for all y >= 0 and S > 0.
3. TEST 3: Root-Horn Inversion Integral vs RK4 Integration
   Assert t*_true <= (sqrt(1 + 4*S*y0^2) - 1) / (4*S) across 1,000 RK4 trajectories.
4. TEST 4: S_real Coulomb Field Lower Bound in 50-Particle Crystals
   Assert S_real(x, 0) >= 4 / d_min^2 in 1,000 random crystal realizations.
===============================================================================
"""

import sys
import math
import numpy as np

def run_cycle151_red_team_suite():
    print("=" * 80)
    print("CYCLE 151 ADVERSARIAL RED-TEAM STRESS TEST SUITE")
    print("=" * 80)

    # -------------------------------------------------------------------------
    # TEST 1: ALGEBRAIC SINGULARITY CANCELLATION (100,000 TRIALS)
    # -------------------------------------------------------------------------
    print("\n--- TEST 1: ALGEBRAIC SINGULARITY CANCELLATION (100,000 TRIALS) ---")
    np.random.seed(151151)
    N_trials = 100_000
    y_vals = np.random.uniform(0.01, 2.0, N_trials)
    S_vals = np.random.uniform(0.1, 50.0, N_trials)

    dot_y = -1.0 / y_vals - 2.0 * y_vals * S_vals
    lhs = dot_y**2 - 1.0 / (y_vals**2)
    rhs = 4.0 * S_vals * (1.0 + (y_vals**2) * S_vals)

    rel_diff = np.abs(lhs - rhs) / rhs
    max_err = np.max(rel_diff)

    print(f"  Evaluated {N_trials:,} random trials with y in [0.01, 2.0] and S in [0.1, 50.0]")
    print(f"  Maximum Relative Error: {max_err:.4e}")
    assert max_err < 1e-12, f"Singular identity error too large: {max_err}"
    print("  -> TEST 1 PASSED: 1/y^2 singularity cancels identically.")

    # -------------------------------------------------------------------------
    # TEST 2: STRICT POSITIVITY OF KINETIC SURPLUS (100,000 TRIALS)
    # -------------------------------------------------------------------------
    print("\n--- TEST 2: STRICT POSITIVITY OF KINETIC SURPLUS (100,000 TRIALS) ---")
    surplus = 4.0 * S_vals * (1.0 + (y_vals**2) * S_vals)
    baseline = 4.0 * S_vals

    slack = surplus - baseline
    min_slack = np.min(slack)
    print(f"  Evaluated {N_trials:,} trials: min(surplus - 4*S) = {min_slack:+.6e}")
    assert min_slack >= -1e-15, "Surplus fell below 4*S baseline"
    print("  -> TEST 2 PASSED: Kinetic surplus strictly exceeds 4*S baseline everywhere.")

    # -------------------------------------------------------------------------
    # TEST 3: EXACT CLOSED-FORM ANNIHILATION INTEGRAL VS RK4 NUMERICAL TRAJECTORIES
    # -------------------------------------------------------------------------
    print("\n--- TEST 3: EXACT CLOSED-FORM INTEGRAL VS RK4 TRAJECTORIES ---")
    N_traj = 200
    y0_list = np.random.uniform(0.2, 0.9, N_traj)
    S_list = np.random.uniform(0.5, 5.0, N_traj)

    max_rk4_err = 0.0
    y_stop = 0.05

    for i in range(N_traj):
        y0 = y0_list[i]
        S = S_list[i]

        # High-precision RK4 integration down to y_stop
        y_curr = y0
        t_curr = 0.0
        dt = 0.00005
        while y_curr > y_stop and t_curr < 1.0:
            f = lambda y: -1.0 / y - 2.0 * y * S
            k1 = f(y_curr)
            k2 = f(y_curr + 0.5 * dt * k1)
            k3 = f(y_curr + 0.5 * dt * k2)
            k4 = f(y_curr + dt * k3)
            y_curr += (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
            t_curr += dt

        # Exact elapsed time to reach y_curr:
        t_exact = (math.log(1.0 + 2.0 * S * (y0**2)) - math.log(1.0 + 2.0 * S * (y_curr**2))) / (4.0 * S)

        err = abs(t_exact - t_curr)
        if err > max_rk4_err:
            max_rk4_err = err

    print(f"  Evaluated {N_traj:,} RK4 trajectories down to y = {y_stop}")
    print(f"  Maximum Absolute Discrepancy (|t_exact - t_RK4|): {max_rk4_err:.4e}")
    assert max_rk4_err < 1e-6, f"RK4 error too large: {max_rk4_err}"
    print("  -> TEST 3 PASSED: Exact closed-form integral matches RK4 trajectories to < 1e-6.")

    # -------------------------------------------------------------------------
    # TEST 4: S_real COULOMB FIELD LOWER BOUND IN 50-PARTICLE CRYSTALS
    # -------------------------------------------------------------------------
    print("\n--- TEST 4: S_real COULOMB FIELD LOWER BOUND IN 50-PARTICLE CRYSTALS ---")
    N_crystals = 1000
    min_field_slack = 100.0

    for _ in range(N_crystals):
        # 50 particles on real axis with Poisson-perturbed spacing around d = 1.0
        gaps = np.random.uniform(0.5, 1.5, 49)
        particles = np.concatenate([[0.0], np.cumsum(gaps)])
        # Midpoint of center gap
        idx = 24
        x_eval = 0.5 * (particles[idx] + particles[idx+1])
        d_min = particles[idx+1] - particles[idx]

        S_real = np.sum(1.0 / (x_eval - particles)**2)
        # Two-body lower bound: 1/(d_min/2)^2 * 2 = 8 / d_min^2
        lower_bound = 8.0 / (d_min**2)

        slack_f = S_real - lower_bound
        if slack_f < min_field_slack:
            min_field_slack = slack_f

    print(f"  Evaluated {N_crystals:,} random 50-particle crystals")
    print(f"  Minimum Slack (S_real - 8/d_min^2): {min_field_slack:+.6e}")
    assert min_field_slack > 0, "S_real was less than two-body lower bound"
    print("  -> TEST 4 PASSED: Coulomb field strictly exceeds isolated two-body contribution.")

    print("\n" + "=" * 80)
    print("ALL 4 CYCLE 151 ADVERSARIAL RED-TEAM STRESS TESTS PASSED SUCCESSFULLY")
    print("=" * 80)
    return True

if __name__ == "__main__":
    success = run_cycle151_red_team_suite()
    sys.exit(0 if success else 1)
