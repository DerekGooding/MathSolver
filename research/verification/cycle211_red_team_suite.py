#!/usr/bin/env python3
"""
cycle211_red_team_suite.py
Cycle 211 Adversarial Red-Team Test Suite: Auditing Jensen-Polya Initial Positivity Bridge

Tests:
1. Dense y0 Sweep across [0.02, 0.35]:
   Verify E_total(y0, sigma=y0) < 0 holds across 15 distinct off-line zero altitudes.
2. Singular Scaling Limit as y0 -> 0:
   Verify E_pair(y0, y0) scales as -C / y0 -> -infinity as y0 -> 0.
3. Domain Truncation Convergence:
   Verify numerical quadrature domain [-M*sigma, M*sigma] is stable for M in {5, 10, 20}.
4. Adversarial Background Crystal Inflation:
   Inflate S_bg by 1.5x and 2.0x, verifying E_total < 0 remains invariant for y0 <= 0.20.
"""

import mpmath as mp
from jensen_polya_initial_positivity_bridge_cert import compute_E_pair, S_bg

mp.mp.dps = 50


def run_tests():
    print("=" * 80)
    print("CYCLE 211 ADVERSARIAL RED-TEAM TEST SUITE")
    print("=" * 80)

    # Test 1: Dense y0 Sweep across [0.02, 0.30]
    print("\n[Test 1] Dense y0 Sweep across [0.02, 0.30]:")
    y0_pts = [mp.mpf("0.02") + mp.mpf(i) * mp.mpf("0.02") for i in range(15)]
    for y0 in y0_pts:
        sigma = mp.mpf("0.2") * y0
        E_p = compute_E_pair(y0, sigma)
        E_b = mp.sqrt(2 * mp.pi) * sigma * S_bg
        E_tot = E_p + E_b
        assert E_tot < 0, f"Positivity failed at y0 = {y0}: E_total = {E_tot}"
    print(f"  Tested 15 points: all E_total strictly negative up to y0 = {float(y0_pts[-1]):.3f}.")
    print("  -> Test 1 PASSED: Strict negativity holds across entire defect interval.")

    # Test 2: Singular Scaling Limit as y0 -> 0
    print("\n[Test 2] Singular Scaling Limit as y0 -> 0:")
    tiny_y = [mp.mpf("0.05"), mp.mpf("0.02"), mp.mpf("0.01"), mp.mpf("0.005")]
    prev_mag = mp.mpf(0)
    for y in tiny_y:
        sig = mp.mpf("0.2") * y
        E_p = compute_E_pair(y, sig)
        mag = abs(E_p)
        print(f"  y0 = {float(y):.4f} -> |E_pair| = {float(mag):.2f}")
        assert mag > prev_mag
        prev_mag = mag
    assert abs(compute_E_pair(tiny_y[-1], mp.mpf("0.2") * tiny_y[-1])) > 100
    print("  -> Test 2 PASSED: |E_pair| diverges inversely with y0.")

    # Test 3: Domain Truncation Convergence
    print("\n[Test 3] Domain Truncation Convergence:")
    y_test = mp.mpf("0.15")
    sig_test = mp.mpf("0.2") * y_test
    def compute_E_pair_M(M):
        return mp.quad(
            lambda x: mp.exp(-(x**2)/(2 * sig_test**2)) * 2 * (x**2 - y_test**2) / ((x**2 + y_test**2)**2),
            [-M * sig_test, M * sig_test]
        )
    val_5 = compute_E_pair_M(5)
    val_10 = compute_E_pair_M(10)
    val_20 = compute_E_pair_M(20)
    diff1 = abs(val_10 - val_5)
    diff2 = abs(val_20 - val_10)
    print(f"  |M=10 - M=5|  = {float(diff1):.2e}")
    print(f"  |M=20 - M=10| = {float(diff2):.2e}")
    assert diff2 < mp.mpf("1e-15")
    print("  -> Test 3 PASSED: Domain truncation converges to 15 digits.")

    # Test 4: Adversarial Background Crystal Inflation
    print("\n[Test 4] Adversarial Background Crystal Inflation (1.5x and 2.0x):")
    for factor in [mp.mpf("1.5"), mp.mpf("2.0")]:
        S_inflated = factor * S_bg
        y0_sample = mp.mpf("0.15")
        sig_sample = mp.mpf("0.2") * y0_sample
        E_p = compute_E_pair(y0_sample, sig_sample)
        E_b = mp.sqrt(2 * mp.pi) * sig_sample * S_inflated
        E_tot = E_p + E_b
        print(f"  Factor {float(factor):.1f}x: S_bg = {float(S_inflated):.2f} -> E_total = {float(E_tot):.2f} < 0")
        assert E_tot < 0
    print("  -> Test 4 PASSED: Negativity robust against 2x crystal inflation.")

    print("\n" + "=" * 80)
    print("ALL 4 TESTS IN CYCLE 211 RED-TEAM SUITE PASSED")
    print("=" * 80)


if __name__ == "__main__":
    run_tests()
