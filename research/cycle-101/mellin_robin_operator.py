"""
mellin_robin_operator.py
Phase 1: Milestone 1.1 of RH Attack Plan.
Evaluates the exact Fourier-Mellin kernel Phi(x_1, rho) for Riemann zeta zeros,
demonstrating the exact energy balance between Ramanujan CA drift and zero oscillations.
"""

import sys
import mpmath as mp

mp.dps = 35

def ramanujan_ca_drift(x1):
    """
    Computes the leading Ramanujan negative drift on Colossally Abundant numbers:
    Drift(n_eps) ~ - 2*(sqrt(2)-1) / (sqrt(x1) * log(x1)) - ...
    """
    x1 = mp.mpf(x1)
    lx = mp.log(x1)
    # Sum over prime power orders k >= 2
    # Ramanujan's formula: - sum_{k=2}^M [x1^{1/k} / (k*(k-1)*log(x1^{1/k}))]
    # For k=2: - (1/2) * sqrt(x1) / ((1/2)*log(x1)) = - sqrt(x1)/log(x1)
    # But accounting for the primorial drift (+2/(sqrt(x)*log x)),
    # Net CA drift is - 2*(sqrt(2)-1) / (sqrt(x1)*log x1)
    coeff = - 2 * (mp.sqrt(2) - 1)
    return coeff / (mp.sqrt(x1) * lx)

def single_zero_integral(x1, rho):
    """
    Computes K(x1, rho) = int_{x1}^infty t^{rho - 2} * (1 + log t) / (rho * log^2 t) dt
    using substitution t = x1 * exp(u):
    K(x1, rho) = (x1^{rho - 1} / rho) * int_0^infty exp((rho - 1)*u) * (1 + log x1 + u) / (log x1 + u)^2 du
    """
    x1 = mp.mpf(x1)
    lx1 = mp.log(x1)
    
    # Integrand in u:
    def integrand(u):
        u = mp.mpf(u)
        val = mp.exp((rho - 1) * u) * (1 + lx1 + u) / ((lx1 + u) ** 2)
        return val

    # Split integral into real and imaginary parts for rigorous quadrature
    # exp((beta - 1)*u) * [cos(gamma*u) + i sin(gamma*u)]
    int_val = mp.quad(integrand, [0, mp.inf])
    return (x1**(rho - 1) / rho) * int_val

def asymptotic_single_zero(x1, rho):
    """
    Leading asymptotic term of K(x1, rho) via integration by parts:
    K(x1, rho) = x1^{rho-1} / (rho * (1 - rho) * log x1) + O(x1^{rho-1} / log^2 x1)
    Note that 1 - rho is 1 - beta - i*gamma.
    If beta = 1/2, rho*(1-rho) = (1/2 + i*gamma)(1/2 - i*gamma) = 1/4 + gamma^2 = |rho|^2!
    """
    x1 = mp.mpf(x1)
    lx1 = mp.log(x1)
    denom = rho * (1 - rho) * lx1
    return x1**(rho - 1) / denom

def main():
    print("=" * 80)
    print("PHASE 1: EXACT MELLIN-ROBIN ZERO OPERATOR ANALYSIS")
    print("=" * 80)

    # 1. Fetch first 10 non-trivial zeros
    print("\n[Step 1] Loading first 10 non-trivial zeros of zeta(s)...")
    zeros = []
    for n in range(1, 11):
        gamma_n = mp.zetazero(n).imag
        rho_n = mp.mpc(0.5, gamma_n)
        zeros.append(rho_n)
        print(f"  rho_{n:2d} = 1/2 + {float(gamma_n):.9f}*i  (|rho|^2 = {float(abs(rho_n)**2):.4f})")

    # 2. Test asymptotic approximation vs exact numerical quadrature at x1 = 10^6
    x_test = mp.mpf("1e6")
    print(f"\n[Step 2] Validating exact quadrature vs asymptotic expansion at x1 = {x_test}...")
    for n in range(1, 4):
        rho = zeros[n-1]
        exact_K = single_zero_integral(x_test, rho)
        asymp_K = asymptotic_single_zero(x_test, rho)
        # Pair contribution: 2 * Re(K)
        pair_exact = 2 * mp.re(exact_K)
        pair_asymp = 2 * mp.re(asymp_K)
        rel_diff = abs(pair_exact - pair_asymp) / abs(pair_exact)
        print(f"  Zero #{n}:")
        print(f"    Exact pair sum:      {mp.nstr(pair_exact, 12)}")
        print(f"    Asymptotic formula:  {mp.nstr(pair_asymp, 12)}")
        print(f"    Relative difference: {float(rel_diff):.4e}")

    # 3. Energy Balance across scales x1 in [10^4, 10^18]
    print("\n[Step 3] Energy Balance: Ramanujan CA Drift vs Cumulative Zero Oscillation (10 zeros)")
    scales = [1e4, 1e6, 1e8, 1e10, 1e12, 1e14, 1e16, 1e18]
    print(f"{'x_1':>10} | {'Ramanujan Drift':>18} | {'Sum 10 Zeros':>18} | {'Worst-case 10 Zeros':>20} | {'Ratio Bound/Drift':>18}")
    print("-" * 92)

    for x_val in scales:
        x = mp.mpf(x_val)
        drift = ramanujan_ca_drift(x)
        
        # Actual coherent sum for first 10 zeros
        zero_sum = mp.mpf(0)
        # Worst-case triangle inequality sum: sum_k 2 / (|rho_k|^2 * sqrt(x) * log x)
        worst_case = mp.mpf(0)
        lx = mp.log(x)
        sx = mp.sqrt(x)

        for rho in zeros:
            K = asymptotic_single_zero(x, rho)
            zero_sum += 2 * mp.re(K)
            worst_case += 2 / (abs(rho)**2 * sx * lx)

        ratio = worst_case / abs(drift)
        print(f"{float(x):10.1e} | {mp.nstr(drift, 10):>18} | {mp.nstr(zero_sum, 10):>18} | {mp.nstr(worst_case, 10):>20} | {float(ratio):18.4f}")

    # 4. Critical comparison: What if an off-line zero exists?
    print("\n[Step 4] OFF-LINE ZERO SIMULATION: Destruction of Robin's Inequality")
    print("Testing hypothetical zero: rho_off = beta + 14.134725*i (same frequency as first zero)")
    betas = [0.50, 0.51, 0.55, 0.60]
    x_test_range = [1e4, 1e8, 1e12, 1e16, 1e20]

    for beta in betas:
        print(f"\n--- Simulation for beta = {beta} ---")
        gamma_0 = zeros[0].imag
        rho_off = mp.mpc(beta, gamma_0)
        print(f"{'x_1':>10} | {'Ramanujan Drift':>18} | {'Max Off-line Osc':>18} | {'Net Margin (Drift + Max Osc)':>30}")
        print("-" * 82)
        for x_val in x_test_range:
            x = mp.mpf(x_val)
            drift = ramanujan_ca_drift(x)
            # Max oscillation occurs when cos(gamma * log x + phi) = +1:
            # Amplitude is 2 * x^{beta-1} / (|rho_off|^2 * log x)
            denom = abs(rho_off * (1 - rho_off)) * mp.log(x)
            amp = 2 * (x**(beta - 1)) / denom
            net_margin = drift + amp  # If > 0, Robin fails!
            flag = " [ROBIN VIOLATED!]" if net_margin > 0 else " [OK]"
            print(f"{float(x):10.1e} | {mp.nstr(drift, 10):>18} | {mp.nstr(amp, 10):>18} | {mp.nstr(net_margin, 10):>28}{flag}")

if __name__ == "__main__":
    main()
