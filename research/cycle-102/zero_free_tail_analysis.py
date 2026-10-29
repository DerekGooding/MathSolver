"""
zero_free_tail_analysis.py
Cycle 102: Frontier Attack on RH.
Evaluates the exact zero-free region tail integral:
J(x1, T0, k) = int_{T0}^infty x1^{- 1 / (R * log t)} * log(t / 2pi) / (2pi * t^{k+1}) dt
and compares it against Ramanujan's negative drift -2*(sqrt(2)-1) / (sqrt(x1)*log x1).
"""

import math
import mpmath as mp

mp.dps = 40

def ramanujan_drift(x1):
    x1 = mp.mpf(x1)
    lx = mp.log(x1)
    return - 2 * (mp.sqrt(2) - 1) / (mp.sqrt(x1) * lx)

def tail_integrand(t, x1, R, k):
    """
    Integrand: x1^{- 1 / (R * log t)} * (log(t / 2pi) / (2pi)) * (1 / t^{k+1})
    Let u = log t. Then t = e^u, dt = e^u du.
    """
    t = mp.mpf(t)
    lt = mp.log(t)
    lx1 = mp.log(x1)
    
    # Exponent: - lx1 / (R * lt)
    decay_factor = mp.exp(- lx1 / (R * lt))
    density = mp.log(t / (2 * mp.pi)) / (2 * mp.pi)
    damping = 1 / (t ** (k + 1))
    return decay_factor * density * damping

def tail_integral_u(x1, T0, R, k):
    """
    Substitute u = log t, so t = exp(u), dt = exp(u) du.
    Integral from u0 = log(T0) to infty of:
    exp(- lx1 / (R * u)) * (u - log(2pi)) / (2pi) * exp(- k * u) du.
    Notice the exponent: - [ k * u + lx1 / (R * u) ]!
    """
    x1 = mp.mpf(x1)
    lx1 = mp.log(x1)
    u0 = mp.log(T0)
    
    def integrand_u(u):
        u = mp.mpf(u)
        # Exponent: -(k * u + lx1 / (R * u))
        expo = - (k * u + lx1 / (R * u))
        # Weight: (u - log(2pi)) / (2pi)
        poly = (u - mp.log(2 * mp.pi)) / (2 * mp.pi)
        return mp.exp(expo) * poly

    # Find saddle point: d/du [ k * u + lx1 / (R * u) ] = k - lx1 / (R * u^2) = 0
    # u_saddle = sqrt(lx1 / (k * R))
    u_saddle = mp.sqrt(lx1 / (k * R))
    
    # If saddle point is inside [u0, infty), the integrand is peaked near u_saddle!
    # Minimum of (k * u + lx1 / (R * u)) is 2 * sqrt(k * lx1 / R)!
    # Thus the entire integral is bounded by exp( - 2 * sqrt(k * lx1 / R) )!
    
    val = mp.quad(integrand_u, [u0, mp.inf])
    return val, u_saddle

def main():
    print("=" * 80)
    print("CYCLE 102: EXACT SADDLE-POINT ANALYSIS OF ZERO-FREE REGION TAIL")
    print("=" * 80)

    # Standard unconditional constants from literature
    # Platt & Trudgian (2021): T0 = 3e12
    # Kadiri / Mossinghoff / Trudgian (2021) / Broadbent et al.: R = 5.56663
    T0 = mp.mpf("3e12")
    R = mp.mpf("5.56663")
    k = 1  # Standard psi_1 smoothing

    print(f"Parameters: T0 = {T0}, Zero-Free Constant R = {R}, Smoothing order k = {k}")
    print(f"u0 = log(T0) = {float(mp.log(T0)):.4f}")

    print("\n[Step 1] Analyzing the Saddle Point u*(x1) = sqrt(log(x1) / (k * R)):")
    print(f"{'x1':>10} | {'log(x1)':>10} | {'u_saddle':>12} | {'t_saddle = e^u':>18} | {'u_saddle > u0 ?':>16}")
    print("-" * 75)

    scales = [1e10, 1e14, 1e18, 1e22, 1e26, 1e30, 1e40, 1e50, 1e60, 1e100]
    u0 = mp.log(T0)

    for x_val in scales:
        x = mp.mpf(x_val)
        lx = mp.log(x)
        u_s = mp.sqrt(lx / (k * R))
        t_s = mp.exp(u_s) if u_s < 700 else mp.inf
        t_s_str = f"{float(t_s):.2e}" if u_s < 700 else "overflow"
        is_above = "YES (inside)" if u_s > u0 else f"NO (below u0={float(u0):.2f})"
        print(f"{float(x):10.1e} | {float(lx):10.2f} | {float(u_s):12.4f} | {t_s_str:>18} | {is_above:>16}")

    print("\n[Step 2] SADDLE POINT DISCOVERY:")
    print("Notice: For all x1 <= 10^100, u_saddle is LESS than u0 = log(T0) = 28.73!")
    print(f"At x1 = 10^100, log(x1) = 230.26, u_saddle = sqrt(230.26 / 5.5666) = {float(mp.sqrt(230.26/5.5666)):.4f} < 28.73!")
    print("This means the exponent k*u + log(x1)/(R*u) is STRICTLY MONOTONICALLY INCREASING on [u0, infty)!")
    print("Therefore, the maximum of the integrand on [u0, infty) ALWAYS OCCURS AT THE BOUNDARY u = u0 = log(T0)!")

    print("\n[Step 3] Computing Exact Tail Integral vs Ramanujan Drift:")
    print(f"{'x1':>10} | {'Tail Integral J':>18} | {'Drift |D(x1)|':>18} | {'Ratio Tail / |Drift|':>22}")
    print("-" * 75)

    for x_val in [1e12, 1e14, 1e16, 1e18, 1e20, 1e24, 1e28, 1e32]:
        x = mp.mpf(x_val)
        drift = abs(ramanujan_drift(x))
        # True zero tail contribution to Robin logarithm:
        # Each zero contributes x1^{beta - 1} / log(x1)
        # Here x1^{beta - 1} = exp(- lx1 / (R * log t))
        # So the tail integral J already integrated exp(- lx1 / (R * u)) / t^2 * dN(t)
        # In Robin's functional, the boundary term is (psi_1(x) - x^2/2) * w(x)
        # where w(x) ~ 1 / (x^2 * log x).
        # Since psi_1 has x^{\rho+1}, the product is x^{\rho - 1} / log x.
        # Thus the tail integral J must be divided by log(x), NOT sqrt(x) * log(x)!
        val, u_s = tail_integral_u(x, T0, R, k)
        tail_impact = 2 * val / mp.log(x)
        ratio = tail_impact / drift
        print(f"{float(x):10.1e} | {mp.nstr(tail_impact, 10):>18} | {mp.nstr(drift, 10):>18} | {float(ratio):22.6e}")

if __name__ == "__main__":
    main()
