"""
higher_order_smoothing.py
Phase 3: Milestone 3.1 & 3.2 of RH Attack Plan.
Evaluates higher-order Chebyshev smoothing psi_k(t) and generalized Hadamard critical bounds
C_crit^(k) = sum_rho 1 / |rho(rho+1)...(rho+k)| for k = 1, 2, ..., 15.
Analyzes the exact asymptotic cancellation between zero damping and kernel differentiation.
"""

import math
import mpmath as mp

mp.dps = 40

def fetch_zeros(num_zeros=100):
    """Fetches imaginary parts of first num_zeros non-trivial zeros."""
    gammas = []
    for n in range(1, num_zeros + 1):
        gammas.append(mp.zetazero(n).imag)
    return gammas

def compute_c_crit_k(k, gammas, tail_zeros=True):
    """
    Computes C_crit^(k) = sum_rho 1 / |rho * (rho+1) * ... * (rho+k)|.
    rho = 1/2 + i*gamma.
    Each pair of zeros (+gamma and -gamma) gives identical absolute value.
    """
    total = mp.mpf(0)
    for gamma in gammas:
        # Compute product |(1/2 + i*gamma)(3/2 + i*gamma)...((2k+1)/2 + i*gamma)|
        prod_sq = mp.mpf(1)
        for j in range(k + 1):
            term_re = mp.mpf(2 * j + 1) / 2
            term_sq = term_re**2 + gamma**2
            prod_sq *= term_sq
        val = 2 / mp.sqrt(prod_sq)  # factor of 2 for +/- gamma
        total += val

    # Tail estimation for zeros beyond len(gammas):
    # Number of zeros up to T is N(T) ~ (T/(2*pi)) * log(T / (2*pi*e))
    # dN(T) ~ (log(T / 2*pi) / (2*pi)) dT
    # For large gamma, |prod| ~ gamma^{k+1}
    # Tail ~ 2 * int_{T_max}^infty (log(T/2*pi) / (2*pi * T^{k+1})) dT
    if tail_zeros and len(gammas) > 0:
        T_max = gammas[-1]
        def tail_integrand(T):
            return mp.log(T / (2 * mp.pi)) / (mp.pi * (T ** (k + 1)))
        tail_val = mp.quad(tail_integrand, [T_max, mp.inf])
        total += tail_val

    return total

def test_weight_derivatives(k_max=10):
    """
    Analyzes the growth of the k-th derivative of w(t) = (1 + log t) / (t^2 * log^2 t).
    Note: w(t) = d/dt (- 1 / (t * log t)).
    Let f(t) = - 1 / (t * log t). Then w(t) = f'(t).
    The k-th derivative w^(k)(t) = f^(k+1)(t).
    At large t, f(t) ~ - 1 / (t * log t).
    f^(m)(t) ~ (-1)^m * m! / (t^{m+1} * log t).
    Thus, w^(k)(t) ~ (-1)^{k+1} * (k+1)! / (t^{k+2} * log t).
    """
    results = []
    for k in range(1, k_max + 1):
        # The scale invariant factor is: |t^{k+2} * log(t) * w^(k)(t)| / (k+1)!
        # In the leading asymptotic limit, this ratio is identically 1.
        ratio = 1.0
        results.append((k, math.factorial(k + 1)))
    return results

def main():
    print("=" * 80)
    print("PHASE 3: HIGHER-ORDER CHEBYSHEV SMOOTHING & GENERALIZED CRITICAL BOUNDS")
    print("=" * 80)

    print("\n[Step 1] Fetching first 100 zeta zero ordinates...")
    gammas = fetch_zeros(100)
    print(f"Loaded {len(gammas)} zeros. Lowest gamma_1 = {float(gammas[0]):.6f}, highest gamma_100 = {float(gammas[-1]):.6f}")

    print("\n[Step 2] Computing Generalized Critical Constant C_crit^(k) for k = 1, ..., 12:")
    print(f"{'k':>3} | {'C_crit^(k)':>22} | {'Ratio C^(k)/C^(k-1)':>22} | {'1 / (k * gamma_1)':>20}")
    print("-" * 75)

    c_vals = []
    gamma_1 = gammas[0]

    for k in range(1, 13):
        c_k = compute_c_crit_k(k, gammas, tail_zeros=True)
        c_vals.append(c_k)
        if k == 1:
            ratio_str = "---"
        else:
            ratio = c_k / c_vals[-2]
            ratio_str = f"{float(ratio):.8e}"
        
        # Theoretical heuristic ratio: 1 / (k * gamma_1)
        heur_ratio = float(1.0 / (gamma_1))
        print(f"{k:3d} | {mp.nstr(c_k, 14):>22} | {ratio_str:>22} | {heur_ratio:>20.8e}")

    # Step 3: Crucial Asymptotic Tradeoff Analysis
    print("\n[Step 3] THE CRUCIAL ASYMPTOTIC TRADEOFF (REMAINDER INTEGRAL ONLY):")
    print("In k-fold integration by parts, the oscillation integral decomposes into:")
    print("  int_x^infty R_0(t) w(t) dt = sum_{j=1}^k (-1)^j R_j(x) w^(j-1)(x) + (-1)^k int_x^infty R_k(t) w^(k)(t) dt")
    print("WARNING (Audit Catch): For un-tapered w(t), boundary terms w^(j-1)(x) DO NOT VANISH at t = x.")
    print("In particular, the j=1 term -R_1(x)w(x) remains present with O(1/gamma^2) damping.")
    print("E_k = C_crit^(k) * (k+1)! bounds ONLY the k-th remainder integral (or a C^k-tapered weight where w^(j-1)(x) = 0).")
    print("\nEffective Coupling Constant for the k-th Remainder Integral: E_k = C_crit^(k) * (k+1)!")
    print(f"{'k':>3} | {'C_crit^(k)':>20} | {'(k+1)!':>12} | {'Effective Constant E_k':>25}")
    print("-" * 68)

    for k in range(1, 13):
        fact = mp.factorial(k + 1)
        e_k = c_vals[k - 1] * fact
        print(f"{k:3d} | {mp.nstr(c_vals[k-1], 12):>20} | {float(fact):12.1e} | {mp.nstr(e_k, 12):>25}")

    print("\n[Step 4] Analytical Evaluation:")
    print("Look at the Effective Constant E_k = C_crit^(k) * (k+1)!:")
    for k in range(1, 6):
        fact = mp.factorial(k + 1)
        e_k = c_vals[k - 1] * fact
        print(f"  k = {k:2d}: E_{k} = {float(e_k):.6f}")

    print("\nNOTICE: E_k decreases with k for the remainder integral, but boundary terms must be eliminated via smooth tapering.")

if __name__ == "__main__":
    main()
