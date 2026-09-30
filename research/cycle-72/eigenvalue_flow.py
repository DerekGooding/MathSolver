import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import scipy.linalg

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

def construct_GLM_operator(L_max, N_grid):
    """
    Construct the matrix representation of I + F_x
    We will track the eigenvalues as x increases.
    """
    dt = L_max / N_grid
    X = np.exp(2 * L_max)
    pps = get_primes(X)
    
    F = np.zeros(2 * N_grid + 1)
    for p, k, pk in pps:
        t = np.log(pk)
        if t <= 2 * L_max:
            idx = int(round(t / dt))
            if idx < len(F):
                F[idx] += - (np.log(p) / np.sqrt(pk)) / dt
                
    results = []
    
    for i in range(1, N_grid + 1):
        size = i + 1
        A = np.zeros((size, size))
        for j in range(size):
            A[j, j] = 1.0
            for k in range(size):
                weight = dt
                if k == 0 or k == size - 1:
                    weight = dt / 2.0
                A[j, k] += weight * F[k + j]
                
        # Calculate eigenvalues
        eigenvalues = scipy.linalg.eigvals(A).real
        min_eig = np.min(eigenvalues)
        det_A = np.prod(eigenvalues)
        
        # Count negative eigenvalues (inertia)
        neg_count = np.sum(eigenvalues < 0)
        
        results.append({
            'x': i * dt,
            'det': det_A,
            'min_eig': min_eig,
            'neg_count': neg_count
        })
        
    return results

def main():
    print("=" * 60)
    print("CYCLE 72: EIGENVALUE FLOW OF GLM PRIME OPERATOR")
    print("=" * 60)
    
    L_max = 5.0
    N_grid = 200
    
    results = construct_GLM_operator(L_max, N_grid)
    
    xs = [r['x'] for r in results]
    dets = [r['det'] for r in results]
    min_eigs = [r['min_eig'] for r in results]
    neg_counts = [r['neg_count'] for r in results]
    
    print(f"{'x':<8} | {'Det':<15} | {'Min Eig':<15} | {'Neg Eigs'}")
    print("-" * 55)
    for r in results[::10]:
        print(f"{r['x']:<8.3f} | {r['det']:<15.4e} | {r['min_eig']:<15.4f} | {r['neg_count']}")
        
    # Plotting
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 10))
    
    # Clip det to avoid inf
    dets_clipped = np.clip(dets, -1e10, 1e10)
    
    ax1.plot(xs, dets_clipped, 'b-')
    ax1.axhline(y=0, color='r', linestyle='--')
    ax1.set_title('Fredholm Determinant')
    ax1.set_yscale('symlog', linthresh=1e-5)
    
    ax2.plot(xs, min_eigs, 'g-')
    ax2.axhline(y=0, color='r', linestyle='--')
    ax2.set_title('Minimum Eigenvalue')
    
    ax3.plot(xs, neg_counts, 'k-')
    ax3.set_title('Number of Negative Eigenvalues (Inertia)')
    
    plt.tight_layout()
    plt.savefig('research/cycle-72/eigenvalue_flow.png')
    print("Plot saved to research/cycle-72/eigenvalue_flow.png")

if __name__ == "__main__":
    import os
    os.makedirs('research/cycle-72', exist_ok=True)
    main()
