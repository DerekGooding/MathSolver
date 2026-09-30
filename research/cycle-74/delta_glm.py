import numpy as np
from scipy.linalg import solve

def get_r(c, N_grid):
    # Delta at index N_grid
    F = np.zeros(2*N_grid + 1)
    F[N_grid] = -c * N_grid
    
    # We solve at x = N_grid / 2 (so x+x = N_grid)
    x_idx = N_grid // 2
    size = x_idx + 1
    
    A = np.eye(size)
    for i in range(size):
        for j in range(size):
            A[i, j] += F[i+j] / N_grid
            
    b = -F[x_idx:x_idx+size] # b[j] = -F[x_idx + j]
    K = solve(A, b)
    return K[-1] # K(x,x)
    
print("c=0.5 -> r =", get_r(0.5, 1000))
print("c=0.9 -> r =", get_r(0.9, 1000))
