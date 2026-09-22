import numpy as np
import sympy

def compute_density_fejer(T_vals, P, max_m=10):
    primes = np.array(list(sympy.primerange(2, P+1)), dtype=np.float64)
    logp = np.log(primes)
    logP = np.log(P)
    
    d_P = (1.0 / (2 * np.pi)) * np.log(T_vals / (2 * np.pi))
    
    for m in range(1, max_m + 1):
        # Fejer weight
        weights = 1.0 - (m * logp) / logP
        # Only keep positive weights
        mask = weights > 0
        
        if not np.any(mask):
            continue
            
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
    
    d_P = compute_density_fejer(T_vals, P)
    
    neg_idx = np.where(d_P < 0)[0]
    print(f"Number of points with negative density (Fejer) (d_P < 0): {len(neg_idx)}")
    if len(neg_idx) > 0:
        print("Fejer N_P(T) is NOT monotonic!")
        print(f"Minimum density: {np.min(d_P):.4f}")
    else:
        print("Fejer N_P(T) is strictly monotonic in this range.")
        print(f"Minimum density: {np.min(d_P):.4f}")
