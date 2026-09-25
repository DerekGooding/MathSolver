# CYCLE60_FOURIER.md

## Rational Frequencies and Character Decomposition

### Phase 2 & Phase 3: Exact DFT of Truncated Möbius
If we ignore the algebraic mismatch and simply apply the DFT to the truncated sequence $\mu_N(n)$, what information do the frequencies contain?
$$ \widehat{\mu}_N(k) = \sum_{n=1}^N \mu(n) e^{2\pi i n k / N} $$

### The Zero-Mode
At $k=0$, $\widehat{\mu}_N(0) = M(N)$. Bounding this coefficient is tautologically identical to bounding the partial sum of the Möbius function.

### The Non-Zero Modes
At $k \neq 0$, let $k/N = a/q$ in lowest terms. The Fourier mode becomes the exponential sum $S(N; a/q) = \sum_{n=1}^N \mu(n) e(a n / q)$.
By standard harmonic analysis, exponential phases $e(a n / q)$ can be perfectly decomposed into a linear combination of Dirichlet characters $\chi \pmod q$ and Ramanujan sums (for $(n,q) > 1$). 
Thus, bounding $\widehat{\mu}_N(k)$ for any non-zero frequency is identically equivalent to bounding the twisted Möbius sums $M(N; \chi) = \sum_{n \le N} \mu(n) \chi(n)$.

**Conclusion:** The rational-frequency Fourier modes of the truncated Möbius sequence contain zero independent information. They are precisely a change-of-basis representation of Dirichlet L-functions. Any proof bounding these frequencies is mathematically equivalent to proving the Generalized Riemann Hypothesis (GRH). It provides no new Independent Arithmetic Rigidity Primitive (IARP).
