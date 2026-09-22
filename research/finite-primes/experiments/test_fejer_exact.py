import numpy as np
import scipy.special as sp
import sympy

def exact_N_bar_prime(T):
    # psi is the digamma function
    # Re(psi(1/4 + i T / 2)) / 2pi - log(pi) / 2pi
    z = 0.25 + 1j * T / 2.0
    return (np.real(sp.polygamma(0, z)) - np.log(np.pi)) / (2 * np.pi)

def compute_density_fejer_exact(T_vals, P, max_m=10):
    primes = np.array(list(sympy.primerange(2, P+1)), dtype=np.float64)
    logp = np.log(primes)
    logP = np.log(P)
    
    d_P = exact_N_bar_prime(T_vals)
    
    for m in range(1, max_m + 1):
        weights = 1.0 - (m * logp) / logP
        mask = weights > 0
        if not np.any(mask): continue
            
        valid_primes = primes[mask]
        valid_logp = logp[mask]
        valid_weights = weights[mask]
        
        coefs = valid_logp / (valid_primes**(m / 2.0)) * valid_weights
        angles = np.outer(T_vals, m * valid_logp)
        cos_vals = np.cos(angles)
        
        term = np.dot(cos_vals, coefs)
        d_P -= (1.0 / np.pi) * term
        
    return d_P

if __name__ == "__main__":
    P = 100000
    T_vals = np.linspace(10, 50, 4000)
    
    d_P = compute_density_fejer_exact(T_vals, P)
    
    neg_idx = np.where(d_P < 0)[0]
    print(f"Number of points with negative density (Fejer+Exact) (d_P < 0): {len(neg_idx)}")
    if len(neg_idx) > 0:
        print("Fejer N_P(T) is NOT monotonic!")
        print(f"Minimum density: {np.min(d_P):.4f}")
    else:
        print("Fejer N_P(T) is strictly monotonic in this range.")
        print(f"Minimum density: {np.min(d_P):.4f}")
