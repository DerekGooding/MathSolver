from scipy.integrate import quad
import numpy as np
T = 12.0
xi = 14.6
def f(x):
    return np.cos(xi*x) * (T-x) * 2 * np.cosh(x/2)
print('Pole 1 side:', quad(f, 0, T)[0] * 2)
