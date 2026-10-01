import numpy as np
import scipy.integrate as integrate
from scipy.linalg import eigh

def get_prime_powers(T):
    primes = []
    for p in range(2, int(np.exp(T))+1):
        is_prime = True
        for i in range(2, int(np.sqrt(p))+1):
            if p % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(p)
    events = []
    for p in primes:
        k = 1
        while k * np.log(p) <= T:
            events.append((k * np.log(p), np.log(p) / (p**(k/2))))
            k += 1
    events.sort()
    return events

def analyze_kin_vs_pot(T, N_basis=30):
    events = get_prime_powers(T)
    n_vals = np.arange(-N_basis, N_basis + 1)
    n_vals = n_vals[n_vals != 0] # Remove low frequency (n=0)
    dim = len(n_vals)
    
    N_grid = 10000
    t_grid = np.linspace(0, T, N_grid)
    dt = T / N_grid
    M_T = np.zeros(N_grid)
    for tk, ck in events:
        M_T += ck * (t_grid >= tk)
        M_T += ck * (t_grid <= T - tk)
        
    V = np.zeros((dim, dim), dtype=complex)
    for i, n in enumerate(n_vals):
        for j, m in enumerate(n_vals):
            phase = np.exp(1j * 2 * np.pi * (n - m) * t_grid / T)
            V[i, j] = np.sum(M_T * phase) * dt / T
            
    K_kin = np.zeros((dim, dim), dtype=complex)
    for tk, ck in events:
        for i, n in enumerate(n_vals):
            for j, m in enumerate(n_vals):
                w_n = 2 * np.pi * n / T
                w_m = 2 * np.pi * m / T
                fact_n = 1 - np.exp(-1j * w_n * tk)
                fact_m = 1 - np.exp(-1j * w_m * tk)
                if n == m:
                    integral = T - tk
                else:
                    integral = (np.exp(1j * (w_n - w_m) * T) - np.exp(1j * (w_n - w_m) * tk)) / (1j * (w_n - w_m))
                K_kin[i, j] += ck * fact_n * np.conj(fact_m) * integral / T
                
    evals = eigh(K_kin - V, eigvals_only=True)
    print(f"T = {T}, (no f=0)")
    print(f"Min eigenvalue of (K_kin - V): {evals[0]}")

analyze_kin_vs_pot(4.0)
analyze_kin_vs_pot(6.0)
