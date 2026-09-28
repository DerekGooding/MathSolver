import numpy as np
import math
from scipy.linalg import eigh

def get_prime_powers(X):
    primes = []
    if X < 2: return primes
    is_prime = [True] * (int(X) + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(X) + 1):
        if is_prime[p]:
            primes.append(p)
            for i in range(p * p, int(X) + 1, p):
                is_prime[i] = False
    
    pps = []
    for p in primes:
        k = 1
        while p**k <= X:
            pps.append((p, k, p**k))
            k += 1
    return pps

def compute_eta_L(L, N_basis=80):
    max_X = math.exp(2 * L)
    pps = get_prime_powers(max_X)
    
    L_inf = sum((2.0 * math.log(p)) / math.sqrt(pk) for p, k, pk in pps)
    if L_inf == 0:
        return 0, 0
        
    M = 2 * N_basis + 1
    P_matrix = np.zeros((M, M), dtype=complex)
    
    for idx_m, m in enumerate(range(-N_basis, N_basis + 1)):
        for idx_n, n in enumerate(range(-N_basis, N_basis + 1)):
            val = 0.0
            for p, k, pk in pps:
                a = math.log(pk)
                if a >= 2 * L: continue
                
                freq = (n - m) * math.pi / L
                if abs(freq) < 1e-12:
                    int_val_pos = (L - a - (-L)) / (2 * L)
                    int_val_neg = (L - (-L + a)) / (2 * L)
                else:
                    int_val_pos = (np.exp(1j * freq * (L - a)) - np.exp(1j * freq * (-L))) / (1j * freq * 2 * L)
                    int_val_neg = (np.exp(1j * freq * L) - np.exp(1j * freq * (-L + a))) / (1j * freq * 2 * L)
                
                phase_a = np.exp(1j * n * math.pi * a / L)
                phase_neg = np.exp(-1j * n * math.pi * a / L)
                
                val += (math.log(p) / math.sqrt(pk)) * (int_val_pos * phase_a + int_val_neg * phase_neg)
                
            P_matrix[idx_m, idx_n] = val

    eigenvalues = eigh(P_matrix)[0]
    eta_L = max(eigenvalues.real)
    
    return L_inf, eta_L

def main():
    print("Cycle 68: Peak-Squeezing Asymptotics Laboratory")
    print("-" * 80)
    print(f"{'L':<6} | {'X':<8} | {'||P_X||_inf':<12} | {'eta(L)':<12} | {'R(X,L)':<10} | {'R * L':<10}")
    print("-" * 80)
    
    # Push L from 0.5 to 3.5
    for L in np.arange(0.5, 3.6, 0.25):
        L_inf, eta_L = compute_eta_L(L, N_basis=120)  # High basis dimension for convergence
        if L_inf > 0:
            ratio = eta_L / L_inf
            X = math.exp(2*L)
            print(f"{L:<6.2f} | {X:<8.1f} | {L_inf:<12.4f} | {eta_L:<12.4f} | {ratio:<10.4f} | {ratio * L:<10.4f}")

    print("-" * 80)
if __name__ == "__main__":
    main()
