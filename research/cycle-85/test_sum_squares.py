import numpy as np
from mpmath import zetazero

T = 12.0
xi_center = 14.6

def f_hat_sq(gamma):
    if gamma == xi_center:
        return T**2
    return 4 * (np.sin((xi_center - gamma) * T / 2)**2) / ((xi_center - gamma)**2)

sum_squares = 0
for i in range(1, 1000):
    gamma = float(zetazero(i).imag)
    sum_squares += f_hat_sq(gamma)
    sum_squares += f_hat_sq(-gamma)

print(f"Sum over first 1000 pairs of zeros: {sum_squares}")
