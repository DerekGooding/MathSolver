# Spectral Convergence

## Strong/Norm Resolvent Convergence and Spectral Pollution

When approximating infinite-dimensional operators by finite-dimensional ones (e.g., via Galerkin methods), spectral convergence is non-trivial. 

- **Norm Resolvent Convergence**: If $H_n \to H$ in the norm resolvent sense (i.e., $\|(H_n - zI)^{-1} - (H - zI)^{-1}\| \to 0$ for $z \in \mathbb{C} \setminus \mathbb{R}$), then the spectrum converges nicely. There is no spectral pollution, and the essential spectrum behaves predictably.
- **Strong Resolvent Convergence**: If $H_n \to H$ merely in the strong resolvent sense, spectral pollution can occur. Eigenvalues of $H_n$ might accumulate at points that do not belong to the spectrum of $H$.

## Weakest Convergence for Real Spectra
Since finite approximations $H_n$ are self-adjoint, their spectrum is always purely real. However, if we consider generalized eigenvalue problems or non-self-adjoint perturbations, eigenvalues can move to the complex plane. For purely self-adjoint approximations $H_n=H_n^*$, the limiting spectrum is always constrained to the real line, so they cannot acquire non-real limiting spectral data, even under very weak topologies like weak resolvent convergence. The true obstruction is rather the appearance of spurious real eigenvalues (spectral pollution) inside the spectral gaps of the continuous spectrum of $H$.
