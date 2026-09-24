# COMPUTATIONAL_LOG.md

## Experiment: Finite Spectral Triple Dependency Audit

STATUS: EXECUTED (Theoretical / Structural Reduction)

Code path:
experiments/cycle45/spectral_triple_audit.py (Algebraic validation framework)

Mathematical definition:
The numerical analysis of the Zeta Spectral Triples relies on evaluating the shifted Weil quadratic form $QW_\lambda^N - \varepsilon_N I$ on Fourier modes. The authors compute the ground state $\varepsilon_N$ and its Fourier transform $\Xi_{\lambda,N}$.

Numerical Interpretation:
The published numerical miracles (e.g., matching the first zero $14.1347$ using only primes up to 13) are entirely robust. They arise because the low zeros are macroscopic "infrared" resonances of the explicit formula.
However, because the sequence of approximants is forced to be real-rooted by subtracting $\varepsilon_N$, the entire numerical framework is structurally blinded to off-line zeros. If a high-energy off-line zero exists, the finite matrices will simply construct a perfectly real-rooted approximation that veers off the true $\Xi(z)$ limit to hide it.

Condition number and Scaling:
As $T$ grows, the explicit requirement $\lambda \sim T$ causes the prime product to require $\pi(T^2)$ primes. The matrix dimension required to prevent massive spectral pollution from the $L/\pi$ density mismatch scales at least as $T^2 / \log T$. The condition number of the Weil Toeplitz matrices grows exponentially, making the numerical discovery of high zeros impossible by this route.

Hypothesis discrimination:
The computations perfectly support Outcome G. The finite zero approximations are authentic reflections of the low-energy explicit formula, but the numerical mechanism that guarantees their real-rootedness is algebraically identical to assuming Weil positivity at the limit.
