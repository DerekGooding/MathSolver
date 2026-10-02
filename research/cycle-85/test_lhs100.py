import numpy as np
from mpmath import zetazero

T = 100.0
s = 0
for i in range(1, 1000):
    g = float(zetazero(i).imag)
    s += 8 * (np.sin(g * T / 2)**2) / (g**2)

print('LHS T=100:', s)
