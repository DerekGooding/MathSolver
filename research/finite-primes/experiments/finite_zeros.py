import numpy as np
import scipy.optimize as opt
import sympy

def N_bar(T):
    # exact Riemann-Siegel theta function / pi
    # theta(T) = arg Gamma(1/4 + i T/2) - T/2 log pi
    # For large T, N_bar(T) ~ T/(2pi) log(T/(2pi e)) + 7/8
    # Let's use the precise theta
    import scipy.special as sp
    # Gamma(1/4 + i T/2)
    # Actually, the asymptotic is fine for T > 10
    return (T / (2 * np.pi)) * np.log(T / (2 * np.pi * np.e)) + 7.0/8.0

def S_P(T, primes, max_m=10):
    val = 0.0
    for p in primes:
        logp = np.log(p)
        for m in range(1, max_m + 1):
            val -= (1.0 / (np.pi * m * (p**(m/2.0)))) * np.sin(T * m * logp)
    return val

def N_P(T, primes):
    return N_bar(T) + S_P(T, primes)

def find_zero_P(n, primes):
    # We want to solve N_P(T) = n - 1/2
    # Initial guess from N_bar(T) = n - 1/2
    # We can just use a simple root finder
    def f(T):
        return N_P(T, primes) - (n - 0.5)
    
    # approximate guess
    T_guess = 2 * np.pi * n / np.log(max(n, 2))
    if T_guess < 10: T_guess = 10.0
    
    # bracket the root
    T_min = T_guess * 0.5
    T_max = T_guess * 2.0
    while f(T_min) > 0:
        T_min *= 0.8
    while f(T_max) < 0:
        T_max *= 1.2
        
    try:
        root = opt.brentq(f, T_min, T_max)
        return root
    except ValueError:
        return np.nan

if __name__ == "__main__":
    # True first 10 Riemann zeros
    true_zeros = [
        14.134725142, 21.022039639, 25.010857580, 30.424876126, 32.935061588,
        37.586178159, 40.918719012, 43.327073281, 48.005150881, 49.773832478
    ]
    
    for P in [10, 100, 1000, 10000]:
        primes = list(sympy.primerange(2, P+1))
        print(f"\n--- Finite Prime System P={P} ---")
        for n in range(1, 11):
            gamma_n_P = find_zero_P(n, primes)
            err = gamma_n_P - true_zeros[n-1]
            print(f"n={n:2d} | gamma={gamma_n_P:.6f} | true={true_zeros[n-1]:.6f} | err={err:+.6f}")
