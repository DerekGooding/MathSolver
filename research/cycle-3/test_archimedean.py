import numpy as np
import scipy.integrate as integrate
import scipy.special as sp
import mpmath
mpmath.mp.dps = 30

def get_zeros():
    # First 5 zeros
    return [14.13472514173469, 21.02203963877155, 25.01085758014569, 30.42487612585951, 32.93506158773919]

def test_explicit_formula(T, L):
    # Test function F(x) = exp(-x^2 / (2 sigma^2)) exp(-iTx)
    # We use a Gaussian so it's smooth and exact
    sigma = 0.5
    
    def F(x):
        return np.exp(-x**2 / (2*sigma**2)) * np.exp(-1j * T * x)
        
    def F_hat(gamma):
        # Fourier transform evaluated at s = 1/2 + i gamma
        # Phi(1/2 + i gamma) = int F(x) exp(i gamma x) dx
        # = int exp(-x^2/2sigma^2) exp(i (gamma - T) x) dx
        # = sqrt(2 pi sigma^2) exp(- (gamma - T)^2 sigma^2 / 2)
        return np.sqrt(2 * np.pi * sigma**2) * np.exp(- (gamma - T)**2 * sigma**2 / 2)
        
    # Sum over zeros
    zeros = get_zeros() # just a few for a rough check, or we can use mpmath for more
    # Actually it's better to just compute the Archimedean term and see if it's real!
    
    def arch_integrand_imag(x):
        Fx = F(x)
        # Using the standard formula F(x) * exp(x/2) * [...]
        z = 0.25 + 1j * x / 2.0
        psi_re = np.real(sp.digamma(z))
        term = np.log(np.pi) - psi_re
        # The term in standard formula: F(x) * e^{x/2} * term
        return np.imag(Fx * np.exp(x/2) * term)
        
    def arch_integrand_imag_sym(x):
        # Symmetric version: (F(x) + F(-x)) * ... ?
        # Or F(x) e^{x/2} + F(-x) e^{-x/2} ?
        Fx = F(x)
        F_minus_x = F(-x)
        z = 0.25 + 1j * x / 2.0
        psi_re = np.real(sp.digamma(z))
        term = np.log(np.pi) - psi_re
        return np.imag((Fx * np.exp(x/2) + F_minus_x * np.exp(-x/2)) / 2 * term)
        
    val1, _ = integrate.quad(arch_integrand_imag, -10, 10, limit=1000)
    val2, _ = integrate.quad(arch_integrand_imag_sym, -10, 10, limit=1000)
    
    print(f"Asymmetric imag part: {val1}")
    print(f"Symmetric imag part: {val2}")

if __name__ == "__main__":
    test_explicit_formula(10.0, 5.0)
