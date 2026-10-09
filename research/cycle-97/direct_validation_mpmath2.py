import mpmath
from mpmath import mp
import sys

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
    res = mp.quad(integrand, [0, 5], method='tanh-sinh', maxdegree=10)
    return res

# The roots of H_0 are at 2 * gamma
z34_0 = 2 * mp.zetazero(34).imag
z35_0 = 2 * mp.zetazero(35).imag

print(f"t=0:   z34 = {float(z34_0):.6f}, z35 = {float(z35_0):.6f}")

t_vals = [-0.05, -0.20, -0.38, -0.40]

g1, g2 = z34_0, z35_0

for t in t_vals:
    # Use mpmath findroot with Muller
    # H values are very small, around 10^-38. findroot might struggle with default tolerances.
    # We will use secant with manual tolerance
    x0, x1 = g1 - mp.mpf('0.1'), g1 + mp.mpf('0.1')
    f0, f1 = H(t, x0), H(t, x1)
    for _ in range(20):
        if abs(f1) < 1e-55 or abs(x1 - x0) < 1e-20: break
        x_new = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0 = x1, f1
        x1 = x_new
        f1 = H(t, x1)
    r1 = x1
    
    x0, x1 = g2 - mp.mpf('0.1'), g2 + mp.mpf('0.1')
    f0, f1 = H(t, x0), H(t, x1)
    for _ in range(20):
        if abs(f1) < 1e-55 or abs(x1 - x0) < 1e-20: break
        x_new = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0 = x1, f1
        x1 = x_new
        f1 = H(t, x1)
    r2 = x1
    
    # Verify if it's the same root (collision)
    gap = float(r2 - r1)
    if abs(gap) < 0.0001:
        print(f"t={t:<5}: COLLISION / DOUBLE ROOT near {float(r1):.6f}")
    else:
        print(f"t={t:<5}: z34 = {float(r1):.6f}, z35 = {float(r2):.6f}, gap = {gap:.6f}")
        g1, g2 = r1, r2
