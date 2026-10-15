import numpy as np
from scipy.integrate import quad
from scipy.optimize import root_scalar
from mpmath import mp
import warnings
warnings.filterwarnings('ignore')

mp.dps = 15
x34_0 = float(2 * mp.zetazero(34).imag)
x35_0 = float(2 * mp.zetazero(35).imag)

print(f"t=0: x34 = {x34_0:.6f}, x35 = {x35_0:.6f}, gap = {x35_0 - x34_0:.6f}")

def Phi(u):
    n = np.arange(1, 10)
    term1 = 2 * np.pi**2 * n**4 * np.exp(9*u)
    term2 = 3 * np.pi * n**2 * np.exp(5*u)
    exp_term = np.exp(-np.pi * n**2 * np.exp(4*u))
    return np.sum((term1 - term2) * exp_term)

def H(t, x):
    def integrand(u):
        return np.exp(t * u**2) * Phi(u) * np.cos(x * u)
    res, _ = quad(integrand, 0, 3, epsrel=1e-12, epsabs=1e-12, limit=200)
    return res

t_vals = [-0.02, -0.05, -0.10, -1.50, -0.30, -0.35, -0.40]

g1, g2 = x34_0, x35_0
for t in t_vals:
    # Bracket the roots
    try:
        r1 = root_scalar(lambda x: H(t, x), bracket=[g1-1.5, g1+1.5]).root
        r2 = root_scalar(lambda x: H(t, x), bracket=[g2-1.5, g2+1.5]).root
        gap = r2 - r1
        print(f"t={t:<5}: x34 = {r1:.6f}, x35 = {r2:.6f}, gap = {gap:.6f}, gap^2 = {gap**2:.6f}")
        g1, g2 = r1, r2
    except ValueError as e:
        print(f"t={t}: Root finding failed or complex collision! Error: {e}")
        break
