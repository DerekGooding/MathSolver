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

# The roots of H_0 are at 2 * gamma
x34_0 = 2 * mp.zetazero(34).imag
x35_0 = 2 * mp.zetazero(35).imag

print(f"t=0:   x34 = {float(x34_0):.6f}, x35 = {float(x35_0):.6f}, gap = {float(x35_0 - x34_0):.6f}")

# Target standard t values
t_vals = [-0.02, -0.05, -0.08, -0.10]

for t in t_vals:
    # Use secant method manually to control evaluations
    # Find root near x34_0
    x0, x1 = x34_0 - mp.mpf('0.5'), x34_0 + mp.mpf('0.5')
    f0, f1 = H(t, x0), H(t, x1)
    
    # Secant iteration for r1
    for _ in range(10):
        if abs(f1) < 1e-45: break
        x_new = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0 = x1, f1
        x1 = x_new
        f1 = H(t, x1)
    r1 = x1
    
    # Find root near x35_0
    x0, x1 = x35_0 - mp.mpf('0.5'), x35_0 + mp.mpf('0.5')
    f0, f1 = H(t, x0), H(t, x1)
    for _ in range(10):
        if abs(f1) < 1e-45: break
        x_new = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0 = x1, f1
        x1 = x_new
        f1 = H(t, x1)
    r2 = x1
    
    print(f"t={t:<5}: x34 = {float(r1):.6f}, x35 = {float(r2):.6f}, gap = {float(r2 - r1):.6f}")
