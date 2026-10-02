import numpy as np
from scipy.integrate import quad
from scipy.special import digamma
from mpmath import zetazero

T = 12.0

def f_hat_sq(gamma):
    if gamma == 0:
        return T**2
    return 4 * (np.sin(gamma * T / 2)**2) / (gamma**2)

sum_squares = 0
for i in range(1, 500):
    gamma = float(zetazero(i).imag)
    sum_squares += f_hat_sq(gamma)
    sum_squares += f_hat_sq(-gamma)

print(f"LHS (Sum of squares): {sum_squares}")

def pole_term():
    val1 = (np.exp(0.5 * T) - 1) / 0.5
    val2_conj = np.conj((np.exp(-0.5 * T) - 1) / -0.5)
    phi1 = val1 * val2_conj
    return 2 * np.real(phi1)

events = []
for p in range(2, int(np.exp(T))+1):
    is_prime = True
    for i in range(2, int(np.sqrt(p))+1):
        if p % i == 0:
            is_prime = False
            break
    if is_prime:
        k = 1
        while k * np.log(p) <= T:
            events.append((k * np.log(p), np.log(p) / (p**(k/2))))
            k += 1

def prime_term():
    s = 0
    for tk, ck in events:
        gx = (T - tk) # xi_center = 0 -> exp(0) = 1
        s += 2 * ck * gx
    return s

def W_c_term():
    def integrand(xi):
        s = 0.25 + 1j * xi / 2
        S = 0.5 * np.log(np.pi) - 0.5 * np.real(digamma(s))
        return f_hat_sq(xi) * S / (2 * np.pi)
    res, _ = quad(integrand, -100, 100, limit=1000)
    return res

P = pole_term()
Wp = prime_term()
Wc = W_c_term()

print(f"Pole: {P}")
print(f"Prime: {Wp}")
print(f"W_c: {Wc}")
print(f"Pole + W_c - Prime: {P + Wc - Wp}")
