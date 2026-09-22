import numpy as np
import scipy.special as sp

def arch_integrand_imag(x, T=10.0, sigma=0.5):
    def F(y): return np.exp(-y**2 / (2*sigma**2)) * np.exp(-1j * T * y)
    Fx = F(x)
    z = 0.25 + 1j * x / 2.0
    psi_re = np.real(sp.digamma(z))
    term = np.log(np.pi) - psi_re
    return np.imag(Fx * np.exp(x/2) * term)

if __name__ == "__main__":
    x = 2.0
    print(f"I(x) = {arch_integrand_imag(x)}")
    print(f"I(-x) = {arch_integrand_imag(-x)}")
    print(f"Sum = {arch_integrand_imag(x) + arch_integrand_imag(-x)}")
