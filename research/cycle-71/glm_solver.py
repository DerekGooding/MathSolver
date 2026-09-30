import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def get_primes(X):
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

def solve_glm_discrete(L_max, N_grid):
    """
    Solve K(x,y) + F(x+y) + int_0^x K(x,s)F(s+y)ds = 0
    where F(t) = - sum (log p / p^(k/2)) * delta(t - log p^k).
    Since we only evaluate for x, y <= L_max, the maximum t is 2*L_max.
    We ignore the archimedean part A(t) for this pure-prime structural test,
    to see if the discrete delta functions generate a well-defined K(x,y).
    """
    dt = L_max / N_grid
    
    X = np.exp(2 * L_max)
    pps = get_primes(X)
    
    # Construct discrete F(t) array (size 2*N_grid + 1 to cover t up to 2*L_max)
    F = np.zeros(2 * N_grid + 1)
    for p, k, pk in pps:
        t = np.log(pk)
        if t <= 2 * L_max:
            # Distribute delta onto grid (approximate Dirac by 1/dt)
            idx = int(round(t / dt))
            if idx < len(F):
                F[idx] += - (np.log(p) / np.sqrt(pk)) / dt
    
    # Solve GLM layer by layer for K(x, y). We only need K(x, y) for y <= x.
    # K[i, j] represents K(i*dt, j*dt)
    K = np.zeros((N_grid + 1, N_grid + 1))
    
    # K(x, y) + F(x+y) + \int_0^x K(x,s)F(s+y)ds = 0
    # Discretized: K[i, j] + F[i+j] + sum_{k=0}^{i} K[i, k] F[k+j] dt = 0
    # For a fixed i (x), this is a linear system for K[i, :] (0 <= j <= i).
    
    positivity_record = []
    
    for i in range(N_grid + 1):
        # We need to solve for vector k_vec = K[i, 0:i+1]
        # k_vec[j] + dt * sum_{k=0}^i k_vec[k] F[k+j] = -F[i+j]  for 0 <= j <= i
        # System: A * k_vec = b
        size = i + 1
        A = np.zeros((size, size))
        b = np.zeros(size)
        
        for j in range(size):
            A[j, j] = 1.0  # Identity part
            for k in range(size):
                # Trapezoidal rule adjustment for boundaries
                weight = dt
                if k == 0 or k == size - 1:
                    weight = dt / 2.0
                
                A[j, k] += weight * F[k + j]
                
            b[j] = -F[i + j]
            
        try:
            # Determinant of A is the local Fredholm determinant for I + F_x!
            det_A = np.linalg.det(A)
            positivity_record.append((i*dt, det_A))
            
            k_vec = np.linalg.solve(A, b)
            K[i, 0:size] = k_vec
        except np.linalg.LinAlgError:
            print(f"Singularity at x = {i*dt}")
            positivity_record.append((i*dt, 0.0))
            break
            
    return K, positivity_record

def main():
    print("=" * 60)
    print("CYCLE 71: GLM NONLINEAR INVERSION OF PRIME COMB")
    print("=" * 60)
    
    L_max = 5.0
    N_grid = 1000
    print(f"L_max = {L_max}, N_grid = {N_grid}")
    
    K, det_record = solve_glm_discrete(L_max, N_grid)
    
    xs = [r[0] for r in det_record]
    dets = [r[1] for r in det_record]
    
    print("\nFredholm Determinant Det(I + F_x) [pure prime part]:")
    print("-" * 50)
    print(f"{'x':<10} | {'Det':<20}")
    print("-" * 50)
    for i in range(0, len(xs), len(xs)//20):
        print(f"{xs[i]:<10.4f} | {dets[i]:<20.6e}")
        
    fig, ax = plt.subplots(1, 1, figsize=(10, 6))
    ax.plot(xs, dets, 'b-', linewidth=2)
    ax.axhline(y=0, color='r', linestyle='--', linewidth=1)
    ax.set_yscale('symlog', linthresh=1e-10)
    ax.set_xlabel('String length x', fontsize=12)
    ax.set_ylabel('Fredholm Determinant (symlog scale)', fontsize=12)
    ax.set_title('Nonlinear Stability of GLM Inversion on Prime Comb', fontsize=14)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('research/cycle-71/glm_stability.png', dpi=150)
    print(f"\nPlot saved to research/cycle-71/glm_stability.png")

if __name__ == "__main__":
    main()
