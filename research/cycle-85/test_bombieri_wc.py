import numpy as np
from scipy.integrate import quad

T = 12.0
xi_center = 14.6

def h(x):
    if abs(x) > T: return 0
    return np.exp(1j * xi_center * x) * (T - abs(x))

euler_gamma = 0.57721566490153286

def bombieri_integrand(x):
    hx = h(x)
    h_minus = h(-x)
    num = hx * np.exp(x/2) + h_minus * np.exp(-x/2)
    den = np.exp(x) - np.exp(-x)
    
    # We must handle the singularity at x=0.
    # num approx h(0)(exp(x/2) + exp(-x/2)) + h'(0) x (exp(x/2) - exp(-x/2))
    # wait, Bombieri uses:
    # int_0^infty ( (h(x)e^{x/2} + h(-x)e^{-x/2}) / (e^x - e^{-x}) - h(0) e^{-x}/x ) dx
    # Let's check the singularity of this at x=0.
    # (2h(0) + x(h'(0) + h(0)/2 + -h'(0) - h(0)/2)) / 2x = h(0)/x.
    # The subtract term is h(0) e^{-x}/x approx h(0)/x.
    # So the singularity cancels!
    
    if abs(x) < 1e-6:
        # Limit at x->0 of [ (hx e^{x/2} + h_minus e^{-x/2}) / (e^x - e^{-x}) - h(0) e^{-x}/x ]
        # h(x) = exp(i xi x)(T-x)
        # h'(0+) = i xi T - 1
        # h(-x) = exp(-i xi x)(T-x)
        # limit is h'(0+) / 2 ? No, let's just use a small cutoff.
        return 0 # will use quad with points
        
    term1 = num / den
    term2 = h(0) * np.exp(-x) / x
    return np.real(term1 - term2)

res, _ = quad(bombieri_integrand, 1e-8, T, limit=2000)
res_tail, _ = quad(bombieri_integrand, T, T+100, limit=1000)

W_c = h(0) * np.log(np.pi) - (res + res_tail)

print(f"Bombieri W_c: {W_c}")

# Let's also check the true Fourier integral:
from scipy.special import digamma
def f_hat_sq(xi):
    if xi == xi_center:
        return T**2
    return 4 * (np.sin((xi_center - xi) * T / 2)**2) / ((xi_center - xi)**2)

def S_true(xi):
    s = 0.25 + 1j * xi / 2
    S = 0.5 * np.log(np.pi) - 0.5 * np.real(digamma(s))
    return f_hat_sq(xi) * S / (2 * np.pi)

res2, _ = quad(S_true, xi_center - 100, xi_center + 100, limit=1000)
print(f"Fourier W_c: {res2}")
