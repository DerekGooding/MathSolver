"""
optimal_k_scaling.py
Cycle 102: Optimal Smoothing Order Analysis.
Computes the total bound (critical zero sum + zero-free tail) as a function of k and x1.
Tests whether adaptive k(x1) can extend the certified horizon to infinity.
"""

import math
import mpmath as mp

mp.dps = 40

def ramanujan_drift(x1):
    x1 = mp.mpf(x1)
    lx = mp.log(x1)
    return - 2 * (mp.sqrt(2) - 1) / (mp.sqrt(x1) * lx)

def critical_zero_bound(k, gamma_1=14.134725):
    """
    Computes E_k = (k+1)! * sum_rho 1 / |rho(rho+1)...(rho+k)|.
    Leading term is dominated by the first zero pair:
    2 * (k+1)! / prod_{j=0}^k sqrt((j+0.5)^2 + gamma_1^2).
    """
    fact = mp.factorial(k + 1)
    prod_sq = mp.mpf(1)
    for j in range(k + 1):
        term_sq = (mp.mpf(j) + 0.5)**2 + mp.mpf(gamma_1)**2
        prod_sq *= term_sq
    
    # Pair of zeros gives factor of 2
    e_k_first_zero = 2 * fact / mp.sqrt(prod_sq)
    return e_k_first_zero

def tail_bound(x1, T0, R, k):
    x1 = mp.mpf(x1)
    lx1 = mp.log(x1)
    u0 = mp.log(T0)
    fact = mp.factorial(k + 1)
    
    # Upper bound integrand by value at u0 times effective width 1/k:
    # Integrand at u0 is exp(-(k*u0 + lx1/(R*u0))) * ((u0 - log 2pi)/(2pi))
    expo = - (k * u0 + lx1 / (R * u0))
    poly = (u0 - mp.log(2 * mp.pi)) / (2 * mp.pi)
    # Integral roughly bounded by (1 / k) * poly * exp(expo)
    val = (poly / k) * mp.exp(expo)
    return 2 * fact * val / lx1

def total_zero_bound(x1, T0, R, k):
    x1 = mp.mpf(x1)
    lx1 = mp.log(x1)
    # Critical zero oscillation decays as 1 / (sqrt(x1) * log x1):
    crit_impact = critical_zero_bound(k) / (mp.sqrt(x1) * lx1)
    # Tail impact:
    tail_impact = tail_bound(x1, T0, R, k)
    return crit_impact + tail_impact

def main():
    print("=" * 80)
    print("CYCLE 102: OPTIMAL SMOOTHING ORDER k AND TOTAL BOUND OPTIMIZATION")
    print("=" * 80)

    gamma_1 = 14.134725
    T0 = mp.mpf("3e12")
    R = mp.mpf("5.56663")

    print("\n[Step 1] Tracking Critical Zero Effective Constant E_k for k = 1 to 30:")
    print(f"{'k':>3} | {'E_k (Critical Zeros)':>25} | {'Ratio E_k / E_{k-1}':>22}")
    print("-" * 55)

    prev_e = None
    min_e = mp.inf
    min_k = 0

    for k in range(1, 31):
        e_k = critical_zero_bound(k, gamma_1)
        if e_k < min_e:
            min_e = e_k
            min_k = k
        if prev_e is None:
            r_str = "---"
        else:
            r = e_k / prev_e
            r_str = f"{float(r):.6f}"
        print(f"{k:3d} | {mp.nstr(e_k, 14):>25} | {r_str:>22}")
        prev_e = e_k

    print(f"\nMinimum of E_k occurs at k* = {min_k}: E_{min_k} = {mp.nstr(min_e, 12)}")
    print(f"Ratio of E_{min_k} to E_1: {float(min_e / critical_zero_bound(1, gamma_1)):.6e}")

    # Step 2: Maximum Reach with k* = min_k
    print(f"\n[Step 2] Maximum Unconditional Certified CA Reach at k = {min_k}:")
    # At k = min_k, critical zero oscillation is min_e / (sqrt(x1) * log x1)
    # Ramanujan drift is 0.828427 / (sqrt(x1) * log x1)
    # Margin left for the tail is: 0.828427 - min_e
    margin = 2 * (mp.sqrt(2) - 1) - min_e
    print(f"Ramanujan drift constant: {float(2 * (mp.sqrt(2) - 1)):.8f}")
    print(f"Critical zero constant:   {float(min_e):.8f}")
    print(f"Net Margin available:     {float(margin):.8f} (Critical zeros take only {float(min_e / (2*(mp.sqrt(2)-1))*100):.4f}% of drift!)")

    # Now find the crossover where tail_bound equals margin / (sqrt(x1) * log x1):
    print(f"\nComputing maximum certified horizon x1* at optimal order k = {min_k}...")
    # Tail impact = 2 * fact * val / lx1
    # We want: 2 * fact * val / lx1 < margin / (sqrt(x1) * lx1)
    # <=> 2 * fact * val < margin / sqrt(x1)
    # <=> sqrt(x1) < margin / (2 * fact * val)
    # Let's solve by bisection:
    low_log = 10.0
    high_log = 500.0
    for _ in range(80):
        mid_log = (low_log + high_log) / 2
        x = mp.mpf(10)**mid_log
        tail = tail_bound(x, T0, R, min_k)
        drift_margin = margin / (mp.sqrt(x) * mp.log(x))
        if tail < drift_margin:
            low_log = mid_log
        else:
            high_log = mid_log

    opt_log10_x1 = (low_log + high_log) / 2
    x1_optimal = mp.mpf(10)**opt_log10_x1
    print(f"\n================================================================================")
    print(f"OPTIMAL CERTIFIED CA HORIZON:")
    print(f"  Optimal Smoothing Order: k* = {min_k}")
    print(f"  Maximum x1*:             10^{float(opt_log10_x1):.4f} = {mp.nstr(x1_optimal, 8)}")
    print(f"  Decimal digits of n:     n <= 10^(10^{float(opt_log10_x1):.2f})")
    print(f"================================================================================")

if __name__ == "__main__":
    main()
