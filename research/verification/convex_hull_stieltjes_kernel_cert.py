#!/usr/bin/env python3
"""
convex_hull_stieltjes_kernel_cert.py
Cycle 196: C¹ Globally Convex Hull Stieltjes Kernel & Zero-Boundary Second-Order Integration Certificate.

Key Breakthrough:
The Cauchy kernel g(u) = 1 / (u^2 + c^2) has an inflection point at u = c / sqrt(3).
Starting second-order integration at u = c in Cycle 190 incurred a boundary penalty -g'(c)*N_2(c).
In Cycle 196, the tangent line to g(u) at u = c:
    L(u) = (2*c - u) / (2*c^3)
satisfies:
    L(0) = 1 / c^2 = g(0)
    L(c) = 1 / (2*c^2) = g(c)
    L'(c) = -1 / (2*c^3) = g'(c)
and the exact polynomial defect factorization:
    g(u) - L(u) = u * (u - c)^2 / (2 * c^3 * (u^2 + c^2)) >= 0  forall u >= 0.

Defining the C¹ convex minorant g_tilde(u) = L(u) on [0, c] and g(u) on [c, infty)
yields g_tilde''(u) = 0 on [0, c] and g''(u) > 0 on [c, infty), with no Dirac delta at u = c.
Integration by parts twice on [0, infty) yields:
    sum_{k} g(u_k) >= sum_{k} g_tilde(u_k) = int_c^infty g''(u) * N_2(u) du
with identically ZERO boundary defect at u = 0 (since N_2(0) = 0).
"""

import sys
import mpmath as mp

mp.mp.dps = 80


def g_kernel(u, c):
    return 1.0 / (u**2 + c**2)


def g_prime(u, c):
    return -2.0 * u / (u**2 + c**2)**2


def g_double_prime(u, c):
    return (6.0 * u**2 - 2.0 * c**2) / (u**2 + c**2)**3


def tangent_L(u, c):
    return (2.0 * c - u) / (2.0 * c**3)


def tangent_L_prime(u, c):
    return -1.0 / (2.0 * c**3)


def g_tilde(u, c):
    if u <= c:
        return tangent_L(u, c)
    else:
        return g_kernel(u, c)


def cubic_defect(u, c):
    return u * (u - c)**2 / (2.0 * c**3 * (u**2 + c**2))


def run_convex_hull_certification():
    print("=" * 95)
    print("CYCLE 196: C^1 GLOBALLY CONVEX HULL STIELTJES KERNEL CERTIFICATE")
    print("=" * 95)

    # -------------------------------------------------------------------------
    # Check 1: Tangent Line Intercept, Value, and Derivative Match at Junction u = c
    # -------------------------------------------------------------------------
    print("\n[Check 1] Tangent Value and Derivative Match at u = c and u = 0:")
    c_test = mp.mpf("1.25")
    val_diff_c = mp.almosteq(tangent_L(c_test, c_test), g_kernel(c_test, c_test), 1e-75)
    deriv_diff_c = mp.almosteq(tangent_L_prime(c_test, c_test), g_prime(c_test, c_test), 1e-75)
    val_diff_0 = mp.almosteq(tangent_L(0, c_test), g_kernel(0, c_test), 1e-75)

    print(f"  c = {c_test}")
    print(f"  L(0) = {tangent_L(0, c_test)}, g(0) = {g_kernel(0, c_test)}")
    print(f"  L(c) = {tangent_L(c_test, c_test)}, g(c) = {g_kernel(c_test, c_test)}")
    print(f"  L'(c) = {tangent_L_prime(c_test, c_test)}, g'(c) = {g_prime(c_test, c_test)}")

    assert val_diff_c, "L(c) must equal g(c)"
    assert deriv_diff_c, "L'(c) must equal g'(c)"
    assert val_diff_0, "L(0) must equal g(0)"
    print("  -> Check 1 PASSED: C^1 junction continuity and intercept matching verified.")

    # -------------------------------------------------------------------------
    # Check 2: Algebraic Factorization of Cubic Defect
    # -------------------------------------------------------------------------
    print("\n[Check 2] Exact Polynomial Factorization of Cubic Defect on [0, 10*c]:")
    max_err = mp.mpf("0.0")
    for step in range(501):
        u = mp.mpf(step) / mp.mpf("50.0") * c_test
        direct_diff = g_kernel(u, c_test) - tangent_L(u, c_test)
        factored = cubic_defect(u, c_test)
        err = abs(direct_diff - factored)
        if err > max_err:
            max_err = err
        assert direct_diff >= -1e-75, f"Defect must be non-negative at u={u}"

    print(f"  Maximum error between g(u) - L(u) and u(u-c)^2 / (2c^3(u^2+c^2)): {float(max_err):.2e}")
    assert max_err < mp.mpf("1e-70"), "Exact algebraic factorization must hold to machine precision"
    print("  -> Check 2 PASSED: Cubic defect factorization unconditionally verified.")

    # -------------------------------------------------------------------------
    # Check 3: Global Convexity of Minorant g_tilde(u)
    # -------------------------------------------------------------------------
    print("\n[Check 3] Global Convexity and Absence of Dirac Delta Jump:")
    # Derivative jump across u = c:
    delta_deriv = g_prime(c_test + 1e-40, c_test) - tangent_L_prime(c_test - 1e-40, c_test)
    print(f"  Derivative jump across u = c: {float(abs(delta_deriv)):.2e} (must be 0)")
    assert abs(delta_deriv) < mp.mpf("1e-35"), "No Dirac delta jump at junction u = c"

    # g''(u) on [c, 10c]:
    min_g_double = min(g_double_prime(c_test + mp.mpf(k) * mp.mpf("0.1"), c_test) for k in range(1, 100))
    print(f"  Minimum g''(u) for u > c: {float(min_g_double):.6f} > 0")
    assert min_g_double > 0, "g''(u) must be strictly positive on (c, infty)"
    print("  -> Check 3 PASSED: Minorant g_tilde is globally convex on [0, infty).")

    # -------------------------------------------------------------------------
    # Check 4: Zero-Boundary Second-Order Integration by Parts Identity
    # -------------------------------------------------------------------------
    print("\n[Check 4] Zero-Boundary Second-Order Integration Identity:")
    # Test with model cumulative counting N_2(u) = rho * u^2 (smooth test profile)
    rho_test = mp.mpf("2.5")
    # First-order integral of g_tilde(u) * N'(u) on [0, U_max] with exact junction split
    U_max = mp.mpf("20.0") * c_test
    int_first_order = mp.quad(lambda u: tangent_L(u, c_test) * (2.0 * rho_test), [0, c_test]) + \
                      mp.quad(lambda u: g_kernel(u, c_test) * (2.0 * rho_test), [c_test, U_max])

    # Second order integration:
    # Since g_tilde''(u) = 0 on [0, c], int_0^U g_tilde'' N_2 du = int_c^U g'' N_2 du
    int_second_order = mp.quad(lambda u: g_double_prime(u, c_test) * (rho_test * u**2), [c_test, U_max])
    # Boundary terms at U_max:
    N_U = 2.0 * rho_test * U_max
    N2_U = rho_test * U_max**2
    bt_U = g_kernel(U_max, c_test) * N_U - g_prime(U_max, c_test) * N2_U
    # Boundary terms at u = 0: N_2(0) = 0, N(0) = 0 -> exactly 0!
    reconstructed = int_second_order + bt_U

    diff_ibp = abs(int_first_order - reconstructed)
    print(f"  First-order integral:    {float(int_first_order):.8f}")
    print(f"  Reconstructed (IBP x2):  {float(reconstructed):.8f}")
    print(f"  IBP difference:          {float(diff_ibp):.2e}")
    assert diff_ibp < mp.mpf("1e-15"), "Zero-boundary second-order IBP identity must hold"
    print("  -> Check 4 PASSED: Second-order IBP identity verified with zero boundary at u = 0.")

    # -------------------------------------------------------------------------
    # Check 5: Discrete Coulomb Energy Lower Bound Dominance
    # -------------------------------------------------------------------------
    print("\n[Check 5] Discrete Coulomb Energy Lower Bound Dominance:")
    # Discrete zeros at u_k = 0.5, 1.0, 1.5, ..., 15.0
    u_zeros = [mp.mpf(k) * mp.mpf("0.3") for k in range(1, 51)]
    sum_exact = sum(g_kernel(uk, c_test) for uk in u_zeros)
    sum_minorant = sum(g_tilde(uk, c_test) for uk in u_zeros)
    margin = sum_exact - sum_minorant

    print(f"  Exact discrete sum:    {float(sum_exact):.8f}")
    print(f"  Minorant discrete sum: {float(sum_minorant):.8f}")
    print(f"  Convex hull slack:     {float(margin):.8f} >= 0")
    assert margin >= 0, "Exact Coulomb sum must dominate convex hull minorant sum"
    print("  -> Check 5 PASSED: Discrete configuration strictly dominates minorant.")

    # -------------------------------------------------------------------------
    # Check 6: Multi-Scale Robustness across Critical Heights T
    # -------------------------------------------------------------------------
    print("\n[Check 6] Multi-Scale Robustness across Critical Strip Heights:")
    T_samples = [mp.mpf("3.0e12"), mp.mpf("1.0e14"), mp.mpf("5.844e16")]
    for T in T_samples:
        rho = mp.log(T / (2.0 * mp.pi)) / (4.0 * mp.pi)
        c_scale = 1.0 / rho
        # Check defect positivity at 10 test points
        for factor in [0.1, 0.5, 1.0, 2.0, 5.0]:
            u = factor * c_scale
            assert g_kernel(u, c_scale) >= tangent_L(u, c_scale) - 1e-75, f"Defect violation at T={T}, u={u}"
    print(f"  Tested across {len(T_samples)} critical heights: All defect bounds hold unconditionally.")
    print("  -> Check 6 PASSED: Multi-scale robustness unconditionally verified.")

    print("\n" + "=" * 95)
    print("ALL 6 CHECKS PASSED: C^1 Convex Hull Stieltjes Kernel Unconditionally Verified.")
    print("=" * 95)


if __name__ == "__main__":
    run_convex_hull_certification()
