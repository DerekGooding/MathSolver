# FOURIER_PHASE_SUMS.md

## Phase 14 & 15: Fourier Expansion and Fixed-Frequency Attack

If we expand $D_P = \sum_{q \le P} (\{x_q(\epsilon_k)\} - 1/2) \log q$ using the standard sawtooth Fourier series, we obtain sums of the form:
$$ S_m(P, L_k) = \sum_{q \le P} \log q \cdot \exp\left( 2\pi i m \frac{L_k}{\log q} \right) $$

### Bounding the Exponential Sum
Can this sum be bounded unconditionally?
Cycle 42 claimed that standard prime number theorem zero-free regions imply strong cancellation here. 
This is FALSE.
The parameter $L_k \approx \log(P \log P)$. 
Therefore, the argument inside the exponential is $\approx \frac{\log P}{\log q}$. 
This is a very slowly varying phase! 
For $q \in [P/2, P]$, $\log q \approx \log P$, so the frequency $\frac{1}{\log q}$ barely changes. The total phase variation over the entire bulk interval is on the order of a few radians.
Because the phase does not wrap around the circle rapidly, the exponential terms point in roughly the same direction. There is virtually **no cancellation**.

**Conclusion:** The exponential sum $S_m(P, L_k)$ at the CA threshold parameters is trivial. It exhibits no macroscopic cancellation because the time parameter $L_k$ is too small compared to the wavelength. The sum is simply $O(P)$, not $O(P \exp(-\dots))$. Cycle 42's PNT error bound was completely hallucinated.
