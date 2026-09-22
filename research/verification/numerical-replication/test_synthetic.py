import numpy as np

def fejer_transform(t_arr, sigma, L):
    z = t_arr + 1j * sigma
    Lz2 = L * z / 2.0
    
    # Handle division by zero
    zeros_mask = np.abs(Lz2) < 1e-10
    
    # Compute the formula
    with np.errstate(divide='ignore', invalid='ignore'):
        val = L * np.real((np.sin(Lz2) / Lz2)**2)
        
    val[zeros_mask] = L
    return val

def evaluate_synthetic_measure(T_vals, critical_zeros, offline_zeros, L):
    density = np.zeros_like(T_vals)
    
    for gamma in critical_zeros:
        density += fejer_transform(T_vals - gamma, 0.0, L)
        
    for gamma, sigma in offline_zeros:
        density += 2 * fejer_transform(T_vals - gamma, sigma, L)
        density += 2 * fejer_transform(T_vals + gamma, sigma, L)
        
    return density

if __name__ == "__main__":
    np.random.seed(42)
    critical_zeros = np.sort(np.random.uniform(10, 1000, 1000))
    
    T_vals = np.linspace(40, 60, 2000)
    density_A = evaluate_synthetic_measure(T_vals, critical_zeros, [], L=50)
    print(f"Case A (Critical only) min density: {np.min(density_A):.4f}")
    
    offline_zeros = [(50.0, 0.2)]
    density_B = evaluate_synthetic_measure(T_vals, critical_zeros, offline_zeros, L=50)
    print(f"Case B (One offline orbit) min density: {np.min(density_B):.4f}")
    
    offline_zeros_multi = [(50.0, 0.2), (51.0, 0.2), (52.0, 0.2)]
    density_E = evaluate_synthetic_measure(T_vals, critical_zeros, offline_zeros_multi, L=50)
    print(f"Case E (Multiple offline orbits) min density: {np.min(density_E):.4f}")
