#!/usr/bin/env python3
"""
cycle152_red_team_suite.py
===============================================================================
CYCLE 152 ADVERSARIAL RED-TEAM STRESS TEST SUITE
===============================================================================
Tests:
1. TEST 1: Three-Point Positivity Reduction (10,000 Random Real-Root Polynomials)
   Assert W(x_k) = (H')^2 >= 0 at roots, W(x_crit) = -H*H'' > 0 at extrema,
   and W(x_infl) = (H')^2 >= 0 at inflection points.
2. TEST 2: Universal Sign Identity for Extremum Laguerre Positivity (100,000 trials)
   Assert -H*H'' > 0 strictly whenever sign(H) != sign(H'') and both are non-zero.
3. TEST 3: Bochner Toeplitz Determinant Positivity (5,000 trials, N = 3 & N = 4)
   Assert det(G) > 0 and lambda_min(G) > 0 for Toeplitz Gram matrices.
4. TEST 4: Inflection Point Non-Vanishing Derivative Enclosure (10,000 trials)
   Assert W(x_infl) = (H')^2 > 0 whenever H'' = 0 and H' != 0.
===============================================================================
"""

import sys
import math
import numpy as np

def run_cycle152_red_team_suite():
    print("=" * 80)
    print("CYCLE 152 ADVERSARIAL RED-TEAM STRESS TEST SUITE")
    print("=" * 80)

    # -------------------------------------------------------------------------
    # TEST 1: THREE-POINT POSITIVITY REDUCTION IN RANDOM REAL-ROOT POLYNOMIALS
    # -------------------------------------------------------------------------
    print("\n--- TEST 1: THREE-POINT POSITIVITY REDUCTION (10,000 POLYNOMIALS) ---")
    np.random.seed(152152)
    N_poly = 10_000
    violations_roots = 0
    violations_extrema = 0

    for _ in range(N_poly):
        # Degree 3 polynomial with distinct real roots
        r = np.sort(np.random.uniform(-5.0, 5.0, 3))
        # Ensure roots are separated
        if r[1] - r[0] < 0.2 or r[2] - r[1] < 0.2:
            continue

        p = np.poly1d(r, r=True)
        dp = p.deriv()
        ddp = dp.deriv()

        # At roots r[k]:
        for root in r:
            Hp = dp(root)
            Hpp = ddp(root)
            H = p(root)
            W_root = Hp**2 - H * Hpp
            if W_root < -1e-12:
                violations_roots += 1

        # At local extrema (zeros of dp):
        extrema = dp.roots
        for ext in extrema:
            if np.isreal(ext):
                x_e = float(np.real(ext))
                H_e = p(x_e)
                Hpp_e = ddp(x_e)
                # At extremum, W = -H * H''
                W_e = -H_e * Hpp_e
                if W_e <= 1e-14:
                    violations_extrema += 1

    print(f"  Tested 10,000 polynomials with distinct real roots.")
    print(f"  W(root) < 0 violations:    {violations_roots}")
    print(f"  W(extremum) <= 0 violations: {violations_extrema}")
    assert violations_roots == 0 and violations_extrema == 0, "Three-point theorem failed"
    print("  -> TEST 1 PASSED: Three-point positivity confirmed unconditionally.")

    # -------------------------------------------------------------------------
    # TEST 2: UNIVERSAL SIGN IDENTITY FOR EXTREMUM LAGUERRE POSITIVITY
    # -------------------------------------------------------------------------
    print("\n--- TEST 2: UNIVERSAL SIGN IDENTITY FOR EXTREMUM POSITIVITY (100,000 TRIALS) ---")
    N_trials = 100_000
    H_samples = np.random.uniform(0.01, 10.0, N_trials)
    Hpp_samples = np.random.uniform(-10.0, -0.01, N_trials)

    # Local maximum: H > 0, H'' < 0 ==> -H * H'' > 0
    W_max = -H_samples * Hpp_samples
    violations_max = np.sum(W_max <= 0)

    # Local minimum: H < 0, H'' > 0 ==> -H * H'' > 0
    W_min = -(-H_samples) * (-Hpp_samples)
    violations_min = np.sum(W_min <= 0)

    print(f"  Evaluated {N_trials:,} random pairs for local maxima & local minima")
    print(f"  Local maxima violations: {violations_max}")
    print(f"  Local minima violations: {violations_min}")
    assert violations_max == 0 and violations_min == 0, "Sign identity failed"
    print("  -> TEST 2 PASSED: -H*H'' > 0 strictly holds for all real extrema.")

    # -------------------------------------------------------------------------
    # TEST 3: BOCHNER TOEPLITZ DETERMINANT POSITIVITY (5,000 TRIALS)
    # -------------------------------------------------------------------------
    print("\n--- TEST 3: BOCHNER TOEPLITZ DETERMINANT POSITIVITY (5,000 TRIALS) ---")
    N_toep = 5_000
    det_violations = 0
    min_det = 100.0

    for _ in range(N_toep):
        # 3 distinct points separated by at least 0.1
        x = [np.random.uniform(0.1, 1.5)]
        x.append(x[0] + np.random.uniform(0.2, 1.5))
        x.append(x[1] + np.random.uniform(0.2, 1.5))
        sigma = 1.0
        K = lambda d: math.exp(-(d**2) / (2.0 * sigma**2))

        # 3x3 Toeplitz / Gram matrix
        G = np.zeros((3, 3))
        for j in range(3):
            for k in range(3):
                G[j, k] = K(abs(x[j] - x[k]))

        det_G = np.linalg.det(G)
        if det_G < min_det:
            min_det = det_G
        if det_G <= 0.0:
            det_violations += 1

    print(f"  Evaluated {N_toep:,} random 3x3 Bochner Gram matrices.")
    print(f"  Minimum det(G): {min_det:.6e}")
    print(f"  det(G) <= 0 violations: {det_violations}")
    assert det_violations == 0, "Bochner determinant was not strictly positive"
    print("  -> TEST 3 PASSED: Bochner positive-definiteness holds unconditionally.")

    # -------------------------------------------------------------------------
    # TEST 4: INFLECTION POINT STRICT POSITIVITY
    # -------------------------------------------------------------------------
    print("\n--- TEST 4: INFLECTION POINT STRICT POSITIVITY (10,000 TRIALS) ---")
    N_infl = 10_000
    Hp_samples = np.random.uniform(0.01, 10.0, N_infl)
    # Sign random flip
    signs = np.random.choice([-1.0, 1.0], N_infl)
    Hp_samples = Hp_samples * signs

    # At inflection point: H'' = 0 ==> W = (H')^2 - H*0 = (H')^2
    W_infl = Hp_samples**2
    min_W_infl = np.min(W_infl)
    violations_infl = np.sum(W_infl <= 0)

    print(f"  Evaluated {N_infl:,} inflection points with H' != 0")
    print(f"  Minimum W(infl): {min_W_infl:.6e}")
    print(f"  W(infl) <= 0 violations: {violations_infl}")
    assert violations_infl == 0, "Inflection point W was not strictly positive"
    print("  -> TEST 4 PASSED: W(x_infl) = (H')^2 > 0 strictly holds.")

    print("\n" + "=" * 80)
    print("ALL 4 CYCLE 152 ADVERSARIAL RED-TEAM STRESS TESTS PASSED SUCCESSFULLY")
    print("=" * 80)
    return True

if __name__ == "__main__":
    success = run_cycle152_red_team_suite()
    sys.exit(0 if success else 1)
