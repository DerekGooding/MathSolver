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

res_fourier, err = quad(integrand, xi_center - 100, xi_center + 100, limit=1000)

def g(x):
    if abs(x) > T: return 0
    return np.exp(1j * xi_center * x) * (T - abs(x))

def real_domain_integrand(x):
    gx = g(x)
    g_minus_x = g(-x)
    term1 = (gx + g_minus_x) / (np.exp(x) - np.exp(-x))
    # Wait, the exact Bombieri formula is:
    # int_0^infty [ (g(x) exp(x/2) + g(-x) exp(-x/2)) / (exp(x) - exp(-x)) - g(0) exp(-x)/x ] dx
    # Let's use the explicit formula from Iwaniec & Kowalski, page 109.
    pass
