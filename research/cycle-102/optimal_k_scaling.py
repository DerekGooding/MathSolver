"""
optimal_k_scaling.py
Cycle 102 Audit: Optimal Smoothing Order and Boundary Obstacle Analysis.
Evaluates the effective coupling constant E_k for the k-th remainder integral.
Documents the retraction of un-tapered x1* = 10^690.35 and explains the boundary-term obstacle.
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
    """
    fact = mp.factorial(k + 1)
    prod_sq = mp.mpf(1)
    for j in range(k + 1):
        term_sq = (mp.mpf(j) + 0.5)**2 + mp.mpf(gamma_1)**2
        prod_sq *= term_sq
    
    e_k_first_zero = 2 * fact / mp.sqrt(prod_sq)
    return e_k_first_zero

def main():
    print("=" * 80)
    print("CYCLE 102 AUDIT: OPTIMAL SMOOTHING ORDER AND BOUNDARY OBSTACLE")
    print("=" * 80)

    gamma_1 = 14.134725
    print("\n[Step 1] Tracking Remainder Integral Coupling Constant E_k for k = 1 to 30:")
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

    print(f"\nMinimum of remainder coupling occurs at k* = {min_k}: E_{min_k} = {mp.nstr(min_e, 12)}")

    print("\n[Step 2] AUDIT FINDING & RETRACTION OF 10^690.35 HORIZON:")
    print("  In Cycle 102, an unconditional CA horizon of 10^690.35 was computed assuming")
    print("  that E_k suppresses the ENTIRE oscillation integral.")
    print("  However, k-fold integration by parts produces boundary terms:")
    print("    sum_{j=1}^k (-1)^j R_j(x1) w^(j-1)(x1)")
    print("  The j = 1 boundary term is -R_1(x1) w(x1) = -(psi_1(x1) - x1^2/2) w(x1), which")
    print("  has un-damped k = 1 coupling E_1 = 0.0199 and tail scaling O(T0^{-1}).")
    print("  -> RETRACTED: Un-tapered certified horizon x1* = 10^690.35.")
    print("  -> VALID SCOPE: E_k decay applies strictly to the remainder integral or to a C^k-tapered weight.")

if __name__ == "__main__":
    main()
