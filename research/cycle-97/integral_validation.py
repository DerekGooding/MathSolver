import mpmath
from mpmath import mp

mp.dps = 30

def Phi(u):
    u = mp.mpf(u)
    total = mp.mpf(0)
    for n in range(1, 100): # n=100 is plenty due to hyper-exponential decay
        # (2*pi^2 n^4 e^{9u} - 3*pi n^2 e^{5u}) * exp(-pi n^2 e^{4u})
        term1 = 2 * (mp.pi**2) * (n**4) * mp.exp(9*u)
        term2 = 3 * mp.pi * (n**2) * mp.exp(5*u)
        exp_term = mp.exp(-mp.pi * (n**2) * mp.exp(4*u))
        term = (term1 - term2) * exp_term
        total += term
        if abs(term) < 1e-40:
            break
    return total

def H(t, x):
    t = mp.mpf(t)
    x = mp.mpf(x)
    # Integral from 0 to infinity
    # We can truncate at u=10 because Phi(10) is unimaginably small.
    # Actually exp(-pi e^40) is tiny.
    # Let's find a good upper limit
    limit = mp.mpf(5)
    
    # We define the integrand
    def integrand(u):
        return mp.exp(t * (u**2)) * Phi(u) * mp.cos(x * u)
        
    res = mp.quad(integrand, [0, limit])
    return res

print("H(0, 14.134725) =", H(0, 14.134725))
print("H(0, 14.134725 / 2) =", H(0, 14.134725 / 2))
