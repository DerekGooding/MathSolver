import numpy as np
from scipy.special import digamma
import matplotlib.pyplot as plt

xi = np.linspace(-10, 10, 1000)

# True Archimedean symbol from Gamma function
s = 0.25 + 1j * xi / 2
gamma_term = 0.5 * np.real(digamma(s))
true_symbol = -0.5 * np.log(np.pi) + gamma_term

# Claimed symbol from Cycle 82/83
claimed_symbol = np.log(np.pi) - 0.5 / np.cosh(np.pi * xi)

plt.plot(xi, true_symbol, label="True: -1/2 log pi + 1/2 Re Gamma'/Gamma(1/4 + i xi/2)")
plt.plot(xi, claimed_symbol, label="Claimed: log pi - 1/(2 cosh(pi xi))", linestyle='--')
plt.legend()
plt.title("Comparison of Archimedean Symbols")
plt.grid(True)
plt.savefig("symbol_comparison.png")
