import numpy as np
import scipy.integrate as integrate
from scipy.linalg import eigh

def get_prime_powers(T):
    primes = []
    for p in range(2, int(np.exp(T))+1):
        is_prime = True
        for i in range(2, int(np.sqrt(p))+1):
            if p % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(p)
    events = []
    for p in primes:
        k = 1
        while k * np.log(p) <= T:
            events.append((k * np.log(p), np.log(p) / (p**(k/2))))
            k += 1
    events.sort()
    return events

def analyze_gap(T, N_basis=10):
    events = get_prime_powers(T)
    
    # Basis: phi_n(t) = 1/sqrt(T) exp(i * 2 pi n t / T)
    # n ranges from -N_basis to N_basis
    n_vals = np.arange(-N_basis, N_basis + 1)
    dim = len(n_vals)
    
    # 1. Potential Matrix
    # V_{nm} = \int_0^T M_T(t) phi_n(t) conj(phi_m(t)) dt
    # M_T(t) = sum_{t_k <= t} c_k + sum_{t_k <= T-t} c_k
    # We can integrate this analytically or just use a dense grid.
    N_grid = 10000
    t_grid = np.linspace(0, T, N_grid)
    dt = T / N_grid
    M_T = np.zeros(N_grid)
    for tk, ck in events:
        M_T += ck * (t_grid >= tk)
        M_T += ck * (t_grid <= T - tk)
        
    V = np.zeros((dim, dim), dtype=complex)
    for i, n in enumerate(n_vals):
        for j, m in enumerate(n_vals):
            # phi_n * conj(phi_m) = 1/T * exp(i * 2 pi (n-m) t / T)
            phase = np.exp(1j * 2 * np.pi * (n - m) * t_grid / T)
            V[i, j] = np.sum(M_T * phase) * dt / T
            
    # 2. Kinetic Matrix
    # K_kin_{nm} = sum_k c_k \int_{t_k}^T nabla_k phi_n conj(nabla_k phi_m) dt
    # nabla_k phi_n(t) = phi_n(t) - phi_n(t-t_k) = phi_n(t) (1 - exp(-i w_n t_k))
    K_kin = np.zeros((dim, dim), dtype=complex)
    for tk, ck in events:
        for i, n in enumerate(n_vals):
            for j, m in enumerate(n_vals):
                w_n = 2 * np.pi * n / T
                w_m = 2 * np.pi * m / T
                fact_n = 1 - np.exp(-1j * w_n * tk)
                fact_m = 1 - np.exp(-1j * w_m * tk)
                
                # \int_{t_k}^T exp(i (w_n - w_m) t) dt
                if n == m:
                    integral = T - tk
                else:
                    integral = (np.exp(1j * (w_n - w_m) * T) - np.exp(1j * (w_n - w_m) * tk)) / (1j * (w_n - w_m))
                
                K_kin[i, j] += ck * fact_n * np.conj(fact_m) * integral / T
                
    # 3. Continuous Matrix
    # W_c_{nm} = \int_{-\infty}^\infty \hat{\phi}_n(\xi) \conj{\hat{\phi}_m(\xi)} ( \log \pi - 1/(2 \cosh(\pi \xi)) ) d\xi
    # + \hat{\phi}_n(i/2) \conj{\hat{\phi}_m(i/2)} + \hat{\phi}_n(-i/2) \conj{\hat{\phi}_m(-i/2)}
    
    def hat_phi(n, xi):
        w_n = 2 * np.pi * n / T
        # if xi is close to w_n
        if np.abs(w_n - xi) < 1e-9:
            return np.sqrt(T)
        return (np.exp(1j * (w_n - xi) * T) - 1) / (1j * (w_n - xi) * np.sqrt(T))
        
    def hat_phi_imag(n, xi_imag):
        # xi = i * xi_imag
        w_n = 2 * np.pi * n / T
        return (np.exp(1j * w_n * T) * np.exp(xi_imag * T) - 1) / (1j * w_n + xi_imag) / np.sqrt(T)

    K_cont = np.zeros((dim, dim), dtype=complex)
    
    for i, n in enumerate(n_vals):
        for j, m in enumerate(n_vals):
            # Correct pole term: hat_f(i/2) * conj(hat_f(-i/2)) + hat_f(-i/2) * conj(hat_f(i/2))
            term1 = hat_phi_imag(n, 0.5) * np.conj(hat_phi_imag(m, -0.5))
            term2 = hat_phi_imag(n, -0.5) * np.conj(hat_phi_imag(m, 0.5))
            
            # Integral term
            def integrand(xi):
                h_n = hat_phi(n, xi)
                h_m = hat_phi(m, xi)
                return np.real(h_n * np.conj(h_m)) * (np.log(np.pi) - 0.5 / np.cosh(np.pi * xi))
                
            val, err = integrate.quad(integrand, -100, 100, limit=200)
            K_cont[i, j] = val + term1 + term2
            
    K_total = K_cont + K_kin
    
    # Check minimum eigenvalue
    evals = eigh(K_total - V, eigvals_only=True)
    print(f"T = {T}, N_basis = {N_basis}")
    print(f"Min eigenvalue of (K - V): {evals[0]}")
    
    # Rayleigh quotients
    # Vector for f(t) = 1 is just the n=0 component
    v1 = np.zeros(dim)
    v1[n_vals == 0] = 1.0
    
    kin1 = np.real(v1.T @ K_kin @ v1)
    cont1 = np.real(v1.T @ K_cont @ v1)
    pot1 = np.real(v1.T @ V @ v1)
    print(f"f=1: K_kin = {kin1:.4f}, K_cont = {cont1:.4f}, V = {pot1:.4f}, Balance = {kin1+cont1-pot1:.4f}")

analyze_gap(2.0, 10)
analyze_gap(4.0, 10)
