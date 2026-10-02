import numpy as np
from scipy.integrate import quad
from scipy.special import digamma

T = 12.0
xi_center = 14.6

def S_true(xi):
    s = 0.25 + 1j * xi / 2
    gamma_term = 0.5 * np.real(digamma(s))
    return -0.5 * np.log(np.pi) + gamma_term

def f_hat_sq(xi):
    if xi == xi_center:
        return T**2
    return 4 * (np.sin((xi_center - xi) * T / 2)**2) / ((xi_center - xi)**2)

def integrand(xi):
    return f_hat_sq(xi) * S_true(xi) / (2 * np.pi)

res, err = quad(integrand, xi_center - 100, xi_center + 100, limit=1000)
print(f"Exact W_c Fourier Integral: {res}")
print(f"Approximation S_true(xi_center)*T: {S_true(xi_center)*T}")

