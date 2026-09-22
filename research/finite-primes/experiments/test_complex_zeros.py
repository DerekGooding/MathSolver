import numpy as np
import sympy

def eval_fejer_complex(t, sigma, L=1.0):
    z = t + 1j * sigma
    Lz2 = L * z / 2.0
    if np.abs(Lz2) < 1e-10:
        return L
    return L * np.real((np.sin(Lz2) / Lz2)**2)

def eval_gaussian_complex(t, sigma, alpha=1.0):
    return np.sqrt(2 * np.pi / alpha) * np.exp(-(t**2 - sigma**2) / (2 * alpha)) * np.cos(t * sigma / alpha)

if __name__ == "__main__":
    t_vals = np.linspace(-10, 10, 1000)
    sigma = 0.25 # corresponding to beta = 3/4
    
    fejer_vals = [eval_fejer_complex(t, sigma, L=5.0) for t in t_vals]
    min_fejer = np.min(fejer_vals)
    print(f"Min Fejer (sigma={sigma}): {min_fejer:.4f}")
    
    gauss_vals = [eval_gaussian_complex(t, sigma, alpha=1.0) for t in t_vals]
    min_gauss = np.min(gauss_vals)
    print(f"Min Gaussian (sigma={sigma}): {min_gauss:.4f}")
