import numpy as np
import math
from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh
from scipy.sparse import lil_matrix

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

def compute_eta_fourier(L, X, N_basis):
    pps = get_prime_powers(X)
    M = 2 * N_basis + 1
    P_matrix = np.zeros((M, M), dtype=complex)
    
    for idx_m, m in enumerate(range(-N_basis, N_basis + 1)):
        for idx_n, n in enumerate(range(-N_basis, N_basis + 1)):
            val = 0.0
            freq = (n - m) * math.pi / L
            for p, k, pk in pps:
                a = math.log(pk)
                if a >= 2 * L: continue
                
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

    eigenvalues, eigenvectors = eigh(P_matrix)
    eta_L = max(eigenvalues.real)
    return eta_L, eigenvectors[:, -1]

def compute_eta_real_space(L, X, N_grid):
    pps = get_prime_powers(X)
    A = lil_matrix((N_grid, N_grid), dtype=float)
    dx = 2 * L / (N_grid - 1)
    
    for p, k, pk in pps:
        a = math.log(pk)
        if a >= 2 * L: continue
        c_n = math.log(p) / math.sqrt(pk)
        di = int(round(a / dx))
        if di == 0: continue
        for i in range(N_grid):
            if i + di < N_grid:
                A[i, i + di] += c_n
                A[i + di, i] += c_n
                
    if A.nnz == 0:
        return 0.0, np.zeros(N_grid)
        
    A_csr = A.tocsr()
    eigenvalues, eigenvectors = eigsh(A_csr, k=1, which='LA')
    return eigenvalues[0], eigenvectors[:, 0]

def theoretical_bounds(L, X):
    pps = get_prime_powers(X)
    flat_rq = 0.0
    sum_lambda_max = 0.0
    pointwise = 0.0
    
    for p, k, pk in pps:
        a = math.log(pk)
        c_n = math.log(p) / math.sqrt(pk)
        pointwise += 2 * c_n
        if a < 2 * L:
            # Flat Rayleigh quotient
            flat_rq += 2 * c_n * (1 - a / (2 * L))
            # Exact max eigenvalue for single shift
            chain_len = math.floor(2 * L / a) + 1
            sum_lambda_max += 2 * c_n * math.cos(math.pi / (chain_len + 1))
            
    return pointwise, flat_rq, sum_lambda_max

def main():
    print("Cycle 69: Compressed Prime-Shift Operator Analysis")
    print("-" * 110)
    print(f"{'L':<5} | {'X':<7} | {'||P_X||':<9} | {'Flat RQ':<9} | {'SumMax':<9} | {'Fourier':<9} | {'RealSpc':<9} | {'Ratio(R/||P||)':<13}")
    print("-" * 110)
    
    for L in [1.0, 2.0, 3.0, 3.5]:
        X = math.exp(2 * L)
        pt, flat_rq, sum_max = theoretical_bounds(L, X)
        
        eta_F, _ = compute_eta_fourier(L, X, N_basis=80)
        eta_R, v_R = compute_eta_real_space(L, X, N_grid=2000)
        
        # Check eigenfunction shape for real space
        v_abs = np.abs(v_R)
        v_bulk = v_abs[int(len(v_abs)*0.2):int(len(v_abs)*0.8)]
        v_cv = np.std(v_bulk) / (np.mean(v_bulk) + 1e-12)
        
        ratio = eta_R / pt if pt > 0 else 0
        
        print(f"{L:<5.1f} | {X:<7.1f} | {pt:<9.4f} | {flat_rq:<9.4f} | {sum_max:<9.4f} | {eta_F:<9.4f} | {eta_R:<9.4f} | {ratio:<13.4f} | CV={v_cv:.2f}")

    print("-" * 110)
    
    print("\nBasis Convergence (L=3.0, X=403.4)")
    L, X = 3.0, math.exp(6.0)
    for N in [20, 40, 80, 160, 240, 320]:
        eta, _ = compute_eta_fourier(L, X, N)
        print(f"N_basis={N:<4} => eta = {eta:.6f}")

if __name__ == "__main__":
    main()
