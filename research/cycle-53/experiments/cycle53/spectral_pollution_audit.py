import numpy as np
from scipy.optimize import root
import math

def truncated_zeta(s, N):
    # s is a complex number
    res = 0j
    for n in range(1, N + 1):
        res += 1 / (n ** s)
    return res

def find_roots(N, grid_size=30):
    # We will search for roots in the critical strip and to the right of it.
    # We create a grid of initial guesses.
    best_root = None
    max_real = -float('inf')
    
    # We know by Turan's results that for large N, there are roots with Re(s) > 1.
    # We search the region Re(s) in [0.5, 2.5] and Im(s) in [5, 40]
    
    re_vals = np.linspace(0.5, 2.5, grid_size)
    im_vals = np.linspace(5.0, 40.0, grid_size)
    
    def equations(vars):
        # vars = [Re(s), Im(s)]
        s = complex(vars[0], vars[1])
        z = truncated_zeta(s, N)
        return [z.real, z.imag]
        
    for re in re_vals:
        for im in im_vals:
            sol = root(equations, [re, im], method='hybr')
            if sol.success:
                s_root = complex(sol.x[0], sol.x[1])
                # Verify it's a true root
                if abs(truncated_zeta(s_root, N)) < 1e-6:
                    if s_root.real > max_real:
                        max_real = s_root.real
                        best_root = s_root
                        
    return best_root

def main():
    print("Spectral Pollution Audit: Rightmost zeros of finite truncated zeta determinants.")
    print("This simulates the spectral behavior of finite trace approximants over Spec(Z).")
    print("-" * 80)
    print(f"{'Truncation N':<15} | {'Rightmost Root Re(s)':<25} | {'Rightmost Root Im(s)':<25}")
    print("-" * 80)
    
    for N in [5, 10, 15, 20]:
        r = find_roots(N, grid_size=40)
        if r is not None:
            print(f"{N:<15} | {r.real:<25.5f} | {r.imag:<25.5f}")
        else:
            print(f"{N:<15} | {'No root found':<25} | {'-':<25}")
            
if __name__ == "__main__":
    main()
