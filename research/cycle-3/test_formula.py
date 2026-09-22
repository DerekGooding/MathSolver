import numpy as np
import scipy.integrate as integrate
import scipy.special as sp

def psi_re(x):
    z = 0.25 + 1j * x / 2.0
    return np.real(sp.digamma(z))

def integrand_real(x, T, L):
    KL = max(0, 1.0 - abs(x)/L)
    H_x = np.exp(-x/2) + np.exp(x/2) * (1.0 + (np.log(np.pi) / (2*np.pi)) - (psi_re(x) / np.pi))
    return KL * np.cos(T * x) * H_x

def integrand_imag(x, T, L):
    KL = max(0, 1.0 - abs(x)/L)
    H_x = np.exp(-x/2) + np.exp(x/2) * (1.0 + (np.log(np.pi) / (2*np.pi)) - (psi_re(x) / np.pi))
    return -KL * np.sin(T * x) * H_x

def test_imaginary_part():
    L = 5.0
    T = 10.0
    
    int_real, _ = integrate.quad(integrand_real, -L, L, args=(T, L), limit=1000)
    int_imag, _ = integrate.quad(integrand_imag, -L, L, args=(T, L), limit=1000)
    
    print(f"Real part: {int_real}")
    print(f"Imag part: {int_imag}")

if __name__ == "__main__":
    test_imaginary_part()
