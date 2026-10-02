import numpy as np
from scipy.integrate import quad

T = 12.0

def h(x):
    return T - x if x < T else 0

def bombieri_integrand(x):
    if abs(x) < 1e-8:
        return 0
    num = h(x) * np.exp(x/2) + h(-x) * np.exp(-x/2)
    den = np.exp(x) - np.exp(-x)
    term1 = num / den
    term2 = h(0) * np.exp(-x) / x
    return term1 - term2

res, _ = quad(bombieri_integrand, 1e-8, T, limit=2000)
res_tail, _ = quad(bombieri_integrand, T, 100, limit=1000)

W_c = T * np.log(np.pi) - (res + res_tail)

print(f"Bombieri W_c: {W_c}")
