import mpmath
from mpmath import mp

mp.dps = 25

def Phi(u):
    u = mp.mpf(u)
    total = mp.mpf(0)
    for n in range(1, 150): 
        term1 = 2 * (mp.pi**2) * (n**4) * mp.exp(9*u)
        term2 = 3 * mp.pi * (n**2) * mp.exp(5*u)
        exp_term = mp.exp(-mp.pi * (n**2) * mp.exp(4*u))
        term = (term1 - term2) * exp_term
        total += term
        if abs(term) < 1e-35:
            break
    return total

def H(t, x):
    t = mp.mpf(t)
    x = mp.mpf(x)
    
    def integrand(u):
        return mp.exp(t * (u**2)) * Phi(u) * mp.cos(x * u)
        
    res = mp.quad(integrand, [0, 4], method='tanh-sinh')
    return res

# Known roots at t=0
x34_0 = 2 * mp.zetazero(34).imag
x35_0 = 2 * mp.zetazero(35).imag

print(f"t=0:   x34 = {float(x34_0):.6f}, x35 = {float(x35_0):.6f}, gap = {float(x35_0 - x34_0):.6f}")

def find_roots(t_val, guess1, guess2):
    try:
        r1 = mp.findroot(lambda x: H(t_val, x), guess1, solver='muller')
        r2 = mp.findroot(lambda x: H(t_val, x), guess2, solver='muller')
        return r1, r2
    except:
        return None, None

t_vals = [0, -0.02, -0.05, -0.08, -0.10, -0.20, -0.30, -0.35, -0.40]

g1, g2 = x34_0, x35_0
results = {}

for t in t_vals:
    if t == 0: continue
    r1, r2 = find_roots(t, g1, g2)
    if r1 is not None and r2 is not None:
        if abs(r1.imag) > 1e-10 or abs(r2.imag) > 1e-10:
            print(f"t={t}: Roots became complex! r1={r1}, r2={r2}")
            break
        print(f"t={t:<5}: x34 = {float(r1.real):.6f}, x35 = {float(r2.real):.6f}, gap = {float(r2.real - r1.real):.6f}")
        g1, g2 = r1.real, r2.real
        results[t] = (r1.real, r2.real)
    else:
        print(f"t={t}: Root finding failed.")
