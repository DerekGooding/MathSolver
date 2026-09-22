import numpy as np
import scipy.optimize as opt
import sympy

def N_bar(T):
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

if __name__ == "__main__":
    P = 100000
    primes = list(sympy.primerange(2, P+1))
    
    # We will search for T in the range [10, 50] to see if N_P(T) is non-monotonic
    T_vals = np.linspace(10, 50, 4000)
    N_vals = np.array([N_P(t, primes) for t in T_vals])
    
    # Find local extrema
    diffs = np.diff(N_vals)
    crossings = np.where(np.diff(np.sign(diffs)))[0]
    
    print(f"Number of non-monotonic points (local extrema) found: {len(crossings)}")
    if len(crossings) > 0:
        print("N_P(T) is NOT strictly monotonic!")
        for idx in crossings[:5]:
            print(f"Extremum around T={T_vals[idx]:.3f}, N_P={N_vals[idx]:.3f}")
    else:
        print("N_P(T) is strictly monotonic in this range.")
