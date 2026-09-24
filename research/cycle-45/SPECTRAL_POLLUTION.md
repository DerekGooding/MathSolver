# SPECTRAL_POLLUTION.md

## Phase 10: Finite Operator Spectrum Versus Limit Spectrum

Even setting aside the circularity of the limit, does the finite operator $D_{\log}^{(\lambda,N)}$ suffer from spectral pollution?

### Pollution Mechanics
A common issue in truncating differential operators on infinite domains is that the boundary conditions imposed at the finite cutoffs ($\pm L/2$) introduce spurious eigenvalues that do not correspond to the true spectrum on the whole line.
In the Zeta Spectral Triples construction, the operator is explicitly constructed as a rank-one perturbation using a highly specific boundary condition derived from the finite ground state $\xi_N$. 

### Spurious Zeros
Because the finite determinant is the Fourier transform of a compactly supported function (on $[-L/2, L/2]$), by the Paley-Wiener theorem, its zero counting function $N(T)$ grows linearly: $N(T) \sim \frac{L}{\pi} T = \frac{2\log \lambda}{\pi} T$.
The true Riemann zeros grow as $\frac{T}{2\pi} \log \frac{T}{2\pi}$. 
Thus, for any *fixed* finite $\lambda$, the finite operator has drastically the wrong asymptotic density of states!
For large $T$, the finite spectrum contains infinitely many spurious "high-energy" zeros that correspond strictly to the artificial boundary $L$, not to the Riemann zeros. 

**Verdict:** The finite operators suffer from massive spectral pollution at high energies. The spectral matching is strictly a low-energy phenomenon. The entire spectrum cannot be approximated uniformly without taking $\lambda \to \infty$ simultaneously with the observation energy window.
