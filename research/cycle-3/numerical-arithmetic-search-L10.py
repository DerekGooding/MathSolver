import numpy as np
import scipy.integrate as integrate
import scipy.special as sp
import sympy
import warnings

def K_hat_L(z, L):
    Lz2 = L * z / 2.0
    if np.abs(Lz2) < 1e-10:
        return L
    return L * (np.sin(Lz2) / Lz2)**2

def A_L(T, L):
    z_pole = T - 1j * 0.5
    pole_term = 2 * np.real(K_hat_L(z_pole, L))
    
    primes = list(sympy.primerange(2, int(np.exp(L)) + 1))
    prime_term = 0.0
    for p in primes:
        logp = np.log(p)
        m = 1
        while m * logp <= L:
            term = (logp / (p**(m/2.0))) * (1.0 - (m * logp) / L) * np.cos(T * m * logp)
            prime_term -= 2 * term
            m += 1
            
    def arch_integrand(r):
        z = 0.25 + 1j * r / 2.0
        psi_re = np.real(sp.digamma(z))
        term = psi_re - 0.5 * np.log(np.pi)
        Kh = np.real(K_hat_L(r - T, L))
        return Kh * term / np.pi
        
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        arch_term, err = integrate.quad(arch_integrand, T - 100/L, T + 100/L, limit=2000)
        
    total = pole_term + prime_term + arch_term
    return total, pole_term, prime_term, arch_term

if __name__ == "__main__":
    L = 10.0
    T_vals = np.linspace(10, 30, 100)
    
    min_A = float('inf')
    for T in T_vals:
        total, pt, pr, ar = A_L(T, L)
        min_A = min(min_A, total)
        print(f"T={T:5.2f} | A_L={total:8.4f} | Pole={pt:8.4f} | Prime={pr:8.4f} | Arch={ar:8.4f}")
        
    print(f"Min A_L for L={L} in [10, 30]: {min_A:8.4f}")
