import numpy as np
from scipy.integrate import quad
from scipy.special import digamma
from mpmath import zetazero

T = 12.0
xi_center = 14.6

def S_literature(xi):
    # From Bombieri / Weil:
    # W_infinity(g) = g(0) log pi - int_0^infty ( (g(x) exp(x/2) + g(-x) exp(-x/2)) / (exp(x) - exp(-x)) - g(0) exp(-x)/x ) dx
    pass

def f_hat_sq(xi):
    if xi == xi_center:
        return T**2
    return 4 * (np.sin((xi_center - xi) * T / 2)**2) / ((xi_center - xi)**2)

# Check the identity: sum |f_hat(gamma)|^2 = Pole + W_c + W_prime
# Let's compute Pole, W_prime, and W_c using the CORRECT signs!
# Let's just output the LHS and the components.

def pole_term():
    val1 = (np.exp((0.5 + 1j * xi_center) * T) - 1) / (0.5 + 1j * xi_center)
    val2_conj = np.conj((np.exp((-0.5 + 1j * xi_center) * T) - 1) / (-0.5 + 1j * xi_center))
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
        gx = np.exp(1j * xi_center * tk) * (T - tk)
        s += 2 * ck * np.real(gx)
    return s

def W_c_term():
    # S(xi) = 0.5 * log(pi) - 0.5 * Re(digamma(0.25 + i xi/2))
    def integrand(xi):
        s = 0.25 + 1j * xi / 2
        S = 0.5 * np.log(np.pi) - 0.5 * np.real(digamma(s))
        return f_hat_sq(xi) * S / (2 * np.pi)
    res, _ = quad(integrand, xi_center - 100, xi_center + 100, limit=1000)
    return res

sum_squares = 2.289189313519327

P = pole_term()
Wp = prime_term() # This is sum (Lambda(n)/sqrt(n)) * (g(log n) + g(-log n))
Wc = W_c_term()

print(f"LHS (Sum of squares): {sum_squares}")
print(f"Pole: {P}")
print(f"Prime: {Wp}")
print(f"W_c (with +log pi - gamma'): {Wc}")
print(f"Pole + W_c - Prime: {P + Wc - Wp}")

