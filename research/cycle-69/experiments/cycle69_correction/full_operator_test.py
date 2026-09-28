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

def compute_operator(L, X, N_grid=2000):
    pps = get_prime_powers(X)
    dx = 2 * L / (N_grid - 1)
    
    A = np.zeros((N_grid, N_grid), dtype=float)
    flat_rq = 0.0
    
    for p, k, pk in pps:
        a = math.log(pk)
        if a >= 2 * L: continue
        c_n = math.log(p) / math.sqrt(pk)
        di = int(round(a / dx))
        
        # Flat RQ theoretically
        flat_rq += 2 * c_n * (1 - a / (2 * L))
        
        if di > 0:
            for i in range(N_grid):
                if i + di < N_grid:
                    A[i, i + di] += c_n
                    A[i + di, i] += c_n
                    
    # Numerically evaluate flat function on this specific grid matrix
    flat_vec = np.ones(N_grid) / math.sqrt(N_grid)
    rq_grid = np.dot(flat_vec, A.dot(flat_vec))
    
    # Get true maximum eigenvalue
    eigenvalues = eigh(A, eigvals_only=True)
    num_max = max(eigenvalues)
    
    return flat_rq, rq_grid, num_max

def test_full_operator():
    print("Full Prime Operator Extremal Test")
    print("-" * 65)
    print(f"{'L':<5} | {'X':<6} | {'Flat RQ (th)':<13} | {'Flat RQ (grid)':<15} | {'True Max':<12}")
    print("-" * 65)
    
    for L in [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]:
        X = math.exp(2 * L)
        flat_th, flat_grid, num_max = compute_operator(L, X, N_grid=1500)
        print(f"{L:<5.1f} | {X:<6.1f} | {flat_th:<13.4f} | {flat_grid:<15.4f} | {num_max:<12.4f}")

if __name__ == "__main__":
    test_full_operator()
