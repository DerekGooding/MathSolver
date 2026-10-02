from scipy.integrate import quad
import numpy as np

T = 12.0
xi_center = 14.6

def pole_integrand(x):
    return 4 * np.cos(xi_center * x) * (T - x) * np.cosh(x / 2.0)

res, _ = quad(pole_integrand, 0, T, limit=1000)
print(f"Exact Pole Integral: {res}")
