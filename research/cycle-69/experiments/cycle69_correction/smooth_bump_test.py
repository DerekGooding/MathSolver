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

def generate_smooth_bump(N_grid):
    # A generic smooth bump function on [-1, 1] mapped to grid
    # For example, cos^2(pi * x / 2L)
    x = np.linspace(-1, 1, N_grid)
    v = np.cos(math.pi * x / 2)**2
    v /= np.linalg.norm(v)
    return v

def test_smooth_bump():
    print("Smooth Bump Function Test for P_L")
    print("-" * 55)
    print(f"{'L':<5} | {'X':<6} | {'Flat RQ':<12} | {'Smooth Bump RQ':<15}")
    print("-" * 55)
    
    N_grid = 2000
    for L in [1.0, 2.0, 3.0, 3.5]:
        X = math.exp(2 * L)
        pps = get_prime_powers(X)
        dx = 2 * L / (N_grid - 1)
        
        A = np.zeros((N_grid, N_grid), dtype=float)
        for p, k, pk in pps:
            a = math.log(pk)
            if a >= 2 * L: continue
            c_n = math.log(p) / math.sqrt(pk)
            di = int(round(a / dx))
            
            if di > 0:
                for i in range(N_grid):
                    if i + di < N_grid:
                        A[i, i + di] += c_n
                        A[i + di, i] += c_n
        
        flat_vec = np.ones(N_grid) / math.sqrt(N_grid)
        flat_rq = np.dot(flat_vec, A.dot(flat_vec))
        
        bump_vec = generate_smooth_bump(N_grid)
        bump_rq = np.dot(bump_vec, A.dot(bump_vec))
        
        print(f"{L:<5.1f} | {X:<6.1f} | {flat_rq:<12.4f} | {bump_rq:<15.4f}")

if __name__ == "__main__":
    test_smooth_bump()
