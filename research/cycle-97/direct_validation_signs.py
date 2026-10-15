import mpmath
from mpmath import mp

mp.dps = 60

def Phi(u):
    u = mp.mpf(u)
    total = mp.mpf(0)
    for n in range(1, 100):
        term1 = 2 * (mp.pi**2) * (n**4) * mp.exp(9*u)
        term2 = 3 * mp.pi * (n**2) * mp.exp(5*u)
        exp_term = mp.exp(-mp.pi * (n**2) * mp.exp(4*u))
        term = (term1 - term2) * exp_term
        total += term
        if abs(term) < 1e-55:
            break
    return total

def H(t, x):
    t = mp.mpf(t)
    x = mp.mpf(x)
    
    def integrand(u):
        return mp.exp(t * (u**2)) * Phi(u) * mp.cos(x * u)
        
    res = mp.quad(integrand, [0, 5], method='tanh-sinh', maxdegree=6)
    return res

print(H(0, 222.0))
print(H(0, 222.059071))
print(H(0, 222.1))
