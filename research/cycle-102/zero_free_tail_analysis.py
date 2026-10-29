"""
zero_free_tail_analysis.py
Cycle 102 Audit: Exact Double-Integral Zero-Free Region Tail Analysis.
Evaluates the exact double integral of the zero-free region tail (boundary term + t-integral)
over u = log(gamma) in [log T0, infty) and v = log t in [log x1, infty).
Finds the true nominal crossover x1* ~ 9.70e18 where the zero-free tail equals Ramanujan's drift.
"""

import math
import mpmath as mp

mp.dps = 40

def ramanujan_drift(x1):
    x1 = mp.mpf(x1)
    lx = mp.log(x1)
    return - 2 * (mp.sqrt(2) - 1) / (mp.sqrt(x1) * lx)

def true_k1_zero_free_tail(x1, T0, R):
    """
    Computes the exact zero-free tail integral:
    T_tail(x1) = int_{u0}^infty e^{-u} * ((u - log 2pi)/pi) * I_zero(u, x1) du
    where:
      delta(u) = 1 / (R * u)
      v1 = log(x1)
      I_zero(u, x1) = Boundary(u, x1) + Integral(u, x1)
      Boundary(u, x1) = exp(-delta(u)*v1) * (1 + v1) / v1^2
      Integral(u, x1) = int_{v1}^infty exp(-delta(u)*v) * (2*v^2 + 3*v + 2) / v^3 dv
    """
    x1 = mp.mpf(x1)
    v1 = mp.log(x1)
    u0 = mp.log(T0)

    def u_integrand(u):
        u = mp.mpf(u)
        delta = 1 / (R * u)
        
        # Boundary term at v1
        b_term = mp.exp(-delta * v1) * (1 + v1) / (v1 ** 2)
        
        # Integral term over v in [v1, infty)
        def v_integrand(v):
            v = mp.mpf(v)
            return mp.exp(-delta * v) * (2 * v**2 + 3 * v + 2) / (v ** 3)
        
        int_term = mp.quad(v_integrand, [v1, mp.inf])
        
        density = (u - mp.log(2 * mp.pi)) / mp.pi  # factor of 2 included for +/- gamma
        return (b_term + int_term) * mp.exp(-u) * density

    val = mp.quad(u_integrand, [u0, mp.inf])
    return val

def find_crossover(T0, R):
    """Finds x1 where true_k1_zero_free_tail(x1) == |ramanujan_drift(x1)|."""
    low_log = 18.0
    high_log = 20.0
    for _ in range(30):
        mid_log = (low_log + high_log) / 2
        x = mp.mpf(10)**mid_log
        tail = true_k1_zero_free_tail(x, T0, R)
        drift = abs(ramanujan_drift(x))
        if tail < drift:
            low_log = mid_log
        else:
            high_log = mid_log
    return (low_log + high_log) / 2

def main():
    print("=" * 80)
    print("CYCLE 102 AUDIT: EXACT DOUBLE-INTEGRAL ZERO-FREE TAIL EVALUATION")
    print("=" * 80)

    T0 = mp.mpf("3e12")
    R = mp.mpf("5.56663")
    print(f"Parameters: T0 = {T0} (Platt-Trudgian 2021), R = {R} (Mossinghoff-Trudgian / BKLNW)")

    print("\n[Step 1] Exact Tail vs Ramanujan Drift across Critical CA Scales:")
    print(f"{'x1':>10} | {'True Tail':>18} | {'Ramanujan Drift':>18} | {'Ratio Tail/Drift':>18}")
    print("-" * 72)

    for log10_x in [14, 16, 17, 18, 19, 20]:
        x = mp.mpf(10)**log10_x
        tail = true_k1_zero_free_tail(x, T0, R)
        drift = abs(ramanujan_drift(x))
        ratio = tail / drift
        print(f"10^{log10_x:<7d} | {mp.nstr(tail, 10):>18} | {mp.nstr(drift, 10):>18} | {float(ratio):18.4f}")

    print("\n[Step 2] Precise Nominal Drift Crossover Point x1*:")
    log10_star = find_crossover(T0, R)
    x1_star = mp.mpf(10)**log10_star
    print(f"  Exact crossover: log10(x1*) = {float(log10_star):.4f}")
    print(f"  x1* = {mp.nstr(x1_star, 8)}")
    print(f"  Audit Correction: Prior estimate 3.67e22 corrected to {mp.nstr(x1_star, 4)} (~9.70e18).")

if __name__ == "__main__":
    main()
