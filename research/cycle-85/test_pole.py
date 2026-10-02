import numpy as np
from scipy.integrate import quad

T = 12.0
xi_center = 14.6

def g(x):
    if abs(x) > T: return 0
    return np.exp(1j * xi_center * x) * (T - abs(x))

def phi1_integrand_real(x):
    return np.real(g(x) * np.exp(x / 2))

def phi1_integrand_imag(x):
    return np.imag(g(x) * np.exp(x / 2))

res_real, _ = quad(phi1_integrand_real, -T, T, limit=1000)
res_imag, _ = quad(phi1_integrand_imag, -T, T, limit=1000)

phi1 = res_real + 1j * res_imag

def pole_term_direct():
    val1 = (np.exp((0.5 + 1j * xi_center) * T) - 1) / (0.5 + 1j * xi_center)
    val2_conj = np.conj((np.exp((-0.5 + 1j * xi_center) * T) - 1) / (-0.5 + 1j * xi_center))
    phi1_formula = val1 * val2_conj
    return 2 * np.real(phi1_formula)

print(f"Phi(1) integral: {phi1}")
print(f"Phi(1) + Phi(0) from integral: {2 * np.real(phi1)}")
print(f"Phi(1) + Phi(0) from formula: {pole_term_direct()}")
