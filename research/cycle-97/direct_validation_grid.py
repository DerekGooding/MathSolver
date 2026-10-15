import numpy as np
from scipy.integrate import quad
import warnings
warnings.filterwarnings('ignore')

def Phi(u):
    n = np.arange(1, 10)
    term1 = 2 * np.pi**2 * n**4 * np.exp(9*u)
    term2 = 3 * np.pi * n**2 * np.exp(5*u)
    exp_term = np.exp(-np.pi * n**2 * np.exp(4*u))
    return np.sum((term1 - term2) * exp_term)

def H(t, x):
    def integrand(u):
        return np.exp(t * u**2) * Phi(u) * np.cos(x * u)
    res, _ = quad(integrand, 0, 3, epsrel=1e-9, epsabs=1e-9, limit=100)
    return res

t_vals = [0, -0.05, -0.10, -0.20, -0.30, -0.35, -0.40, -0.45]
x_grid = np.linspace(221, 225, 200)

for t in t_vals:
    vals = [H(t, x) for x in x_grid]
    # find sign changes
    roots = []
    for i in range(len(vals)-1):
        if np.sign(vals[i]) != np.sign(vals[i+1]):
            # Linear interpolation
            x0 = x_grid[i]
            x1 = x_grid[i+1]
            y0 = vals[i]
            y1 = vals[i+1]
            root = x0 - y0 * (x1 - x0) / (y1 - y0)
            roots.append(root)
    if len(roots) >= 2:
        # Get the pair near 222-224
        # Assume they are the first two roots in this window
        r1, r2 = roots[0], roots[1]
        gap = r2 - r1
        print(f"t={t:<5}: x34 = {r1:.4f}, x35 = {r2:.4f}, gap = {gap:.4f}, gap^2 = {gap**2:.4f}")
    elif len(roots) == 1:
        print(f"t={t:<5}: Only one root found (Double root / collision!) at x={roots[0]:.4f}")
    else:
        print(f"t={t:<5}: Roots collided and left the real line!")
