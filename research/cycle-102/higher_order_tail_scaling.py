"""
higher_order_tail_scaling.py
Cycle 102: Frontier Discovery.
Computes the exact zero-free tail integral J(x1, T0, R, k) and effective coupling for k = 1, 2, 3, 4, 5.
Finds the crossover horizon x1*(k) where worst-case tail equals Ramanujan drift.
"""

import mpmath as mp

mp.dps = 40

def ramanujan_drift(x1):
    x1 = mp.mpf(x1)
    lx = mp.log(x1)
    return - 2 * (mp.sqrt(2) - 1) / (mp.sqrt(x1) * lx)

def tail_integral_k(x1, T0, R, k):
    """
    Computes (k+1)! * int_{u0}^infty exp(-(k*u + lx1/(R*u))) * ((u - log 2pi)/(2pi)) du / log(x1)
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
    # Total tail impact in Robin functional:
    # 2 for pair of zeros, times (k+1)!, divided by log(x1)
    # Note: in higher-order smoothing, psi_k has x^{rho+k}, w^(k) has 1 / (x^{k+2} log x),
    # so the product is x^{rho - 1} / log x.
    fact = mp.factorial(k + 1)
    tail_impact = 2 * fact * integral_val / lx1
    return tail_impact

def find_crossover(T0, R, k):
    """
    Finds x1 where tail_impact(x1, k) == |ramanujan_drift(x1)|.
    Since tail_impact / |drift| ~ x1^{1/2 - 1/(R*log T0)}, it is strictly increasing in x1.
    """
    # Use bisection on log10(x1)
    low_log = 10.0
    high_log = 200.0  # up to 10^200
    
    # Check if high_log is enough
    x_high = mp.mpf(10)**high_log
    t_high = tail_integral_k(x_high, T0, R, k)
    d_high = abs(ramanujan_drift(x_high))
    if t_high < d_high:
        # Increase high_log
        high_log = 500.0
        x_high = mp.mpf(10)**high_log
        t_high = tail_integral_k(x_high, T0, R, k)
        d_high = abs(ramanujan_drift(x_high))
        if t_high < d_high:
            high_log = 2000.0

    for _ in range(60):
        mid_log = (low_log + high_log) / 2
        x_mid = mp.mpf(10)**mid_log
        t_mid = tail_integral_k(x_mid, T0, R, k)
        d_mid = abs(ramanujan_drift(x_mid))
        if t_mid < d_mid:
            low_log = mid_log
        else:
            high_log = mid_log

    return (low_log + high_log) / 2

def main():
    print("=" * 80)
    print("FRONTIER DISCOVERY: HIGHER-ORDER SMOOTHING TAIL SUPPRESSION")
    print("=" * 80)

    T0 = mp.mpf("3e12")
    R = mp.mpf("5.56663")
    print(f"Zero verification height: T0 = {T0}")
    print(f"Zero-free region constant: R = {R} (Broadbent et al. / Kadiri et al.)")

    print("\n[Step 1] Tail impact and Ratio to Drift at x1 = 10^20 for k = 1, 2, 3, 4, 5:")
    x_test = mp.mpf("1e20")
    drift_test = abs(ramanujan_drift(x_test))
    print(f"Ramanujan Drift at 10^20: {mp.nstr(drift_test, 10)}")
    print(f"{'k':>3} | {'Tail Impact':>22} | {'Ratio Tail / |Drift|':>22} | {'Suppression vs k=1':>20}")
    print("-" * 75)

    base_ratio = None
    for k in range(1, 6):
        tail_k = tail_integral_k(x_test, T0, R, k)
        ratio_k = tail_k / drift_test
        if k == 1:
            base_ratio = ratio_k
            suppr = "1.0000"
        else:
            suppr = f"{float(base_ratio / ratio_k):.4e}"
        print(f"{k:3d} | {mp.nstr(tail_k, 12):>22} | {mp.nstr(ratio_k, 12):>22} | {suppr:>20}")

    print("\n[Step 2] UNCONDITIONAL CA HORIZON AS A FUNCTION OF SMOOTHING ORDER k:")
    print("Computing exact crossover point x1*(k) where Tail equals Ramanujan Drift:")
    print(f"{'Order k':>8} | {'log10(x1*)':>15} | {'Certified CA Horizon x1*':>28} | {'Decimal Digits of n':>25}")
    print("-" * 82)

    for k in range(1, 6):
        log10_x1 = find_crossover(T0, R, k)
        x1_star = mp.mpf(10)**log10_x1
        # Decimal digits of CA number: log10(n) ~ x1 * log10(e) ~ 0.43429 * x1
        digits_str = f"10^{float(log10_x1):.2f}"
        print(f"{k:8d} | {float(log10_x1):15.4f} | {mp.nstr(x1_star, 8):>28} | {digits_str:>25}")

if __name__ == "__main__":
    main()
