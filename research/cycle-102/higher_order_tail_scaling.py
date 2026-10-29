"""
higher_order_tail_scaling.py
Cycle 102 Audit: Higher-Order Smoothing Tail and Boundary Term Analysis.
Demonstrates the separation between the k-th remainder integral (which decays factorially)
and the lower-endpoint boundary sum sum_{j=1}^k (-1)^j R_j(x1) w^(j-1)(x1) (which does not vanish for un-tapered weights).
Documents the retraction of un-tapered k >= 2 horizon scaling.
"""

import mpmath as mp

mp.dps = 40

def ramanujan_drift(x1):
    x1 = mp.mpf(x1)
    lx = mp.log(x1)
    return - 2 * (mp.sqrt(2) - 1) / (mp.sqrt(x1) * lx)

def remainder_integral_tail_k(x1, T0, R, k):
    """
    Computes (k+1)! * int_{u0}^infty exp(-(k*u + lx1/(R*u))) * ((u - log 2pi)/(2pi)) du / log(x1)
    This bounds ONLY the k-th remainder integral:
      |int_{x1}^infty R_k(t) w^(k)(t) dt|.
    """
    x1 = mp.mpf(x1)
    lx1 = mp.log(x1)
    u0 = mp.log(T0)
    
    def integrand(u):
        u = mp.mpf(u)
        expo = - (k * u + lx1 / (R * u))
        poly = (u - mp.log(2 * mp.pi)) / (2 * mp.pi)
        return mp.exp(expo) * poly

    integral_val = mp.quad(integrand, [u0, mp.inf])
    fact = mp.factorial(k + 1)
    remainder_impact = 2 * fact * integral_val / lx1
    return remainder_impact

def main():
    print("=" * 80)
    print("CYCLE 102 AUDIT: HIGHER-ORDER SMOOTHING REMAINDER VS BOUNDARY TERMS")
    print("=" * 80)

    T0 = mp.mpf("3e12")
    R = mp.mpf("5.56663")
    print(f"Zero verification height: T0 = {T0}")
    print(f"Zero-free region constant: R = {R}")

    print("\n[Step 1] Evaluation of the k-th Remainder Integral at x1 = 10^20:")
    x_test = mp.mpf("1e20")
    drift_test = abs(ramanujan_drift(x_test))
    print(f"Ramanujan Drift at 10^20: {mp.nstr(drift_test, 10)}")
    print(f"{'k':>3} | {'Remainder Impact':>22} | {'Ratio Remainder/|Drift|':>25}")
    print("-" * 55)

    for k in range(1, 6):
        rem_k = remainder_integral_tail_k(x_test, T0, R, k)
        ratio_k = rem_k / drift_test
        print(f"{k:3d} | {mp.nstr(rem_k, 12):>22} | {mp.nstr(ratio_k, 12):>25}")

    print("\n[Step 2] AUDIT FINDING & RETRACTION OF UN-TAPERED HORIZONS:")
    print("  In un-tapered k-fold integration by parts, the full identity is:")
    print("    int_{x1}^infty R_0(t) w(t) dt = sum_{j=1}^k (-1)^j R_j(x1) w^(j-1)(x1) + (-1)^k int_{x1}^infty R_k(t) w^(k)(t) dt")
    print("  Notice that w^(j-1)(x1) != 0 for all j >= 1.")
    print("  In particular, the j = 1 boundary term -R_1(x1) w(x1) is ALWAYS PRESENT and has k = 1 damping O(1/gamma^2).")
    print("  Therefore, un-tapered k >= 2 smoothing DOES NOT expand the certified horizon to 10^47 or 10^119.")
    print("  -> RETRACTED: Un-tapered horizon table (10^47 to 10^119).")
    print("  -> PATH FORWARD: To achieve true higher-order suppression, w(t) must be smoothly tapered near x1.")

if __name__ == "__main__":
    main()
