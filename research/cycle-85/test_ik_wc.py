import numpy as np
from scipy.integrate import quad

T = 12.0
xi_center = 14.6

def h(x):
    if abs(x) > T: return 0
    return np.exp(1j * xi_center * x) * (T - abs(x))

def W_c_integrand(x):
    hx = h(x)
    h_minus_x = h(-x)
    # limit as x->0 of (h(x) + h(-x) - 2h(0)) / (e^x - e^{-x})
    # h(x) + h(-x) = 2 cos(xi x)(T-x)
    # 2h(0) = 2T
    # (2 cos(xi x)(T-x) - 2T) / (2x) = cos(xi x)(T-x)/x - T/x
    # approx ( (1 - xi^2 x^2/2)(T-x) - T ) / x = ( T - x - T xi^2 x^2 / 2 - T ) / x = -1 - T xi^2 x / 2
    # So finite at x=0.
    
    if abs(x) < 1e-6:
        return -1.0 # The limit is exactly -1
        
    num = hx + h_minus_x - 2 * h(0)
    den = np.exp(x) - np.exp(-x)
    return np.real(num / den)

res, _ = quad(W_c_integrand, 0, T, limit=1000)

euler_gamma = 0.57721566490153286
W_c = (np.log(np.pi) - euler_gamma) * h(0) - res

print(f"I-K W_c term: {W_c}")

# Now let's compare with my Fourier integral for W_c
from scipy.special import digamma
def f_hat_sq(xi):
    if xi == xi_center:
        return T**2
    return 4 * (np.sin((xi_center - xi) * T / 2)**2) / ((xi_center - xi)**2)

def S_true(xi):
    # What is the true S(xi) for I-K?
    # I-K says the continuous term is from the Gamma factor.
    # We will just evaluate my previous W_c_term.
    s = 0.25 + 1j * xi / 2
    S = 0.5 * np.log(np.pi) - 0.5 * np.real(digamma(s))
    return f_hat_sq(xi) * S / (2 * np.pi)

res2, _ = quad(S_true, xi_center - 100, xi_center + 100, limit=1000)
print(f"My Fourier W_c: {res2}")
print(f"My PREVIOUS Fourier W_c (with negative sign): {-res2}")
