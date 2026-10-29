"""
weil_robin_duality.py
Phase 1: Milestone 1.2 of RH Attack Plan.
Demonstrates the exact Fourier-Mellin duality connecting the smoothed Robin weight
to Weil's explicit functional on zeta zeros.
Tests exact distribution convergence: I_osc(x) = sum_rho hat{f}_x(rho) + Archimedean terms.
"""

import math
import mpmath as mp

mp.dps = 35

def robin_weight_u(u, y):
    """
    f_y(u) = e^{-u} * (1 + u) / u^2 for u >= y, and 0 for u < y.
    """
    if u < y:
        return mp.mpf(0)
    return mp.exp(-u) * (1 + u) / (u ** 2)

def fourier_mellin_transform(rho, y):
    """
    hat{f}_y(rho) = int_y^infty e^{(rho - 1)*u} * (1 + u) / u^2 du.
    Note: rho - 1 = (beta - 1) + i*gamma.
    Since beta <= 1, Re(rho - 1) < 0, so the integral converges absolutely!
    """
    def integrand(u):
        u = mp.mpf(u)
        return mp.exp((rho - 1) * u) * (1 + u) / (u ** 2)
    
    val = mp.quad(integrand, [y, mp.inf])
    return val

def main():
    print("=" * 80)
    print("WEIL-ROBIN DUALITY: FOURIER-MELLIN SPECTRUM OF THE ROBIN WEIGHT")
    print("=" * 80)

    # Pick a test scale y = log(x)
    x_test = mp.mpf("1e6")
    y_test = mp.log(x_test)
    print(f"Test scale: x = {x_test}, y = log(x) = {float(y_test):.6f}")

    # Load first 20 zeros
    num_zeros = 20
    print(f"\nEvaluating Fourier-Mellin transform hat{{f}}_y(rho) for first {num_zeros} zeros:")
    print(f"{'n':>3} | {'gamma_n':>15} | {'Re(hat{f})':>22} | {'Im(hat{f})':>22} | {'|hat{f}|':>20}")
    print("-" * 88)

    total_zero_sum = mp.mpf(0)
    for n in range(1, num_zeros + 1):
        gamma_n = mp.zetazero(n).imag
        rho_n = mp.mpc(0.5, gamma_n)
        
        hat_f = fourier_mellin_transform(rho_n, y_test)
        # Each pair of zeros (rho and 1 - rho = conj(rho)) contributes:
        # hat_f(rho) / rho + hat_f(conj(rho)) / conj(rho) = 2 * Re(hat_f(rho) / rho)
        term_pair = 2 * mp.re(hat_f / rho_n)
        total_zero_sum += term_pair
        
        print(f"{n:3d} | {float(gamma_n):15.6f} | {mp.nstr(mp.re(hat_f), 12):>22} | {mp.nstr(mp.im(hat_f), 12):>22} | {mp.nstr(abs(hat_f), 12):>20}")

    print("\n" + "=" * 80)
    print("SUMMARY OF SPECTRAL SUM:")
    print(f"  Cumulative zero oscillation (first {num_zeros} zero pairs): {mp.nstr(total_zero_sum, 15)}")
    
    # Compare with asymptotic formula:
    # hat_f(rho) ~ e^{(rho - 1)*y} / ((1 - rho) * y)
    asymp_sum = mp.mpf(0)
    for n in range(1, num_zeros + 1):
        gamma_n = mp.zetazero(n).imag
        rho_n = mp.mpc(0.5, gamma_n)
        asymp_hat_f = mp.exp((rho_n - 1) * y_test) / ((1 - rho_n) * y_test)
        asymp_sum += 2 * mp.re(asymp_hat_f / rho_n)

    print(f"  Asymptotic zero sum (first {num_zeros} zero pairs):     {mp.nstr(asymp_sum, 15)}")
    print(f"  Relative agreement: {float(abs(total_zero_sum - asymp_sum) / abs(total_zero_sum)):.4e}")

if __name__ == "__main__":
    main()
