import numpy as np
import sympy

def compute_density(T_vals, P, max_m=10):
    primes = np.array(list(sympy.primerange(2, P+1)), dtype=np.float64)
    logp = np.log(primes)
    
    # d_P(T) = N_bar'(T) + S_P'(T)
    # N_bar'(T) = 1/(2pi) log(T / (2pi))
    d_P = (1.0 / (2 * np.pi)) * np.log(T_vals / (2 * np.pi))
    
    # S_P'(T) = - 1/pi \sum_{p, m} log p / p^(m/2) cos(T m log p)
    for m in range(1, max_m + 1):
        coefs = logp / (primes**(m / 2.0))
        # T_vals is shape (N,), primes is shape (P,)
        # angles is shape (N, P)
        angles = np.outer(T_vals, m * logp)
        cos_vals = np.cos(angles)
        # multiply by coefs and sum over p
        term = np.dot(cos_vals, coefs)
        d_P -= (1.0 / np.pi) * term
        
    return d_P

if __name__ == "__main__":
    P = 100000
    T_vals = np.linspace(10, 50, 4000)
    
    d_P = compute_density(T_vals, P)
    
    neg_idx = np.where(d_P < 0)[0]
    print(f"Number of points with negative density (d_P < 0): {len(neg_idx)}")
    if len(neg_idx) > 0:
        print("N_P(T) is NOT monotonic!")
        print(f"Minimum density: {np.min(d_P):.4f}")
    else:
        print("N_P(T) is strictly monotonic in this range.")
        print(f"Minimum density: {np.min(d_P):.4f}")
