import numpy as np
from scipy.special import digamma
from scipy.fft import fft, fftfreq, fftshift

E = np.linspace(-100, 100, 20000)
dE = E[1] - E[0]

gamma_term = digamma(0.25 + 1j * E / 2)
W_arch = fftshift(fft(gamma_term)) * dE / (2 * np.pi)
t = fftshift(fftfreq(len(E), dE)) * 2 * np.pi

mask = (t > 0.5) & (t < 5.0)
t_val = t[mask]
W_val = W_arch[mask].real

for i in range(10, 100, 20):
    t_ = t_val[i]
    val1 = -np.exp(t_/2) / (np.exp(2*t_) - 1)
    val2 = -np.exp(-t_/2) / (1 - np.exp(-2*t_))
    print(f"t={t_:.4f} FFT={W_val[i]:.6f} | Weil1={val1:.6f} Weil2={val2:.6f}")
