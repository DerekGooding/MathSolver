import numpy as np
import math
from scipy.linalg import eigh

def get_single_shift_matrix(L, a, N_grid=1000):
    dx = 2 * L / (N_grid - 1)
    di = int(round(a / dx))
    
    A = np.zeros((N_grid, N_grid), dtype=float)
    if di > 0:
        for i in range(N_grid):
            if i + di < N_grid:
                A[i, i + di] += 1.0
                A[i + di, i] += 1.0
                
    return A, dx

def test_single_shift():
    print("Single Shift Adversarial Test")
    print("-" * 60)
    print(f"{'L':<5} | {'a':<5} | {'Flat RQ':<10} | {'Exact max(E)':<12} | {'Numerical max(E)':<15}")
    print("-" * 60)
    
    L = 3.0
    for a in [0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 5.5, 5.9]:
        A, dx = get_single_shift_matrix(L, a)
        
        flat_vec = np.ones(A.shape[0])
        flat_vec /= np.linalg.norm(flat_vec)
        
        flat_rq = np.dot(flat_vec, A.dot(flat_vec))
        
        eigenvalues = eigh(A, eigvals_only=True)
        num_max = max(eigenvalues)
        
        exact_max = 2 * math.cos(math.pi / (math.floor(2 * L / a) + 2))
        
        print(f"{L:<5.1f} | {a:<5.1f} | {flat_rq:<10.4f} | {exact_max:<12.4f} | {num_max:<15.4f}")

if __name__ == "__main__":
    test_single_shift()
