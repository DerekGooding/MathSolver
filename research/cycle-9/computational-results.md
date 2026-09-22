# Computational Results

## Numerical Issues in Spectral Approximation

1. **Spurious Eigenvalues (Spectral Pollution)**: When computing the spectrum of unbounded operators or operators with essential spectrum using finite element or Fourier bases, the numerical spectrum often contains eigenvalues in the spectral gaps that do not vanish as grid resolution increases.
2. **Boundary Condition Sensitivity**: For truncated domains (e.g., in Berry-Keating models), the computed spectrum is hypersensitive to the chosen boundary conditions (Dirichlet, Neumann, Robin). As the domain size $L \to \infty$, the discrete eigenvalues do not stabilize but become dense, mimicking the continuous spectrum.
3. **Conditioning of Determinants**: Computing $D_n(z) = \det(I+K_n(z))$ numerically leads to extreme ill-conditioning. As $n \to \infty$, $K_n(z)$ often has many small eigenvalues, and floating-point errors accumulate, causing the numerical determinant to underflow to 0 or overflow, obscuring the true zeros.
4. **Slow Convergence**: Even when spectral pollution is avoided (e.g., using quadratic forms or spectral inclusion methods), the rate of convergence of eigenvalues is often slow (algebraic rather than exponential) due to singularities in the potential or eigenfunctions.
