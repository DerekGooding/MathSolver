from scipy.integrate import quad
import numpy as np

T = 12.0

def h(x):
    return T - x if x < T else 0

def integrand(x):
    if abs(x) < 1e-8:
        return -1.0 # 2(-x)/2x = -1
    return (2 * h(x) - 2 * T) / (np.exp(x) - np.exp(-x))

res, _ = quad(integrand, 0, T)
res_tail, _ = quad(integrand, T, 100)

W_c = T * (np.log(np.pi) - 0.5772156649) - (res + res_tail)
print('I-K W_c:', W_c)
