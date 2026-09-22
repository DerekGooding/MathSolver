# Finite-to-Infinite Obstruction: Preserving Self-Adjointness and Failure Modes

## 1. Introduction

A central challenge in the operator-theoretic approach to the Riemann Hypothesis is the transition from finite approximations (which can be made trivially self-adjoint) to the infinite-dimensional limit. This document investigates whether the infinite limiting object preserves self-adjointness and analyzes potential failure modes.

## 2. Preserving Self-Adjointness in the Limit

Let $H_N$ be a sequence of finite-dimensional self-adjoint Hamiltonians (as constructed in the Hilbert-Polya finite case). We seek to define an infinite-dimensional operator $H$ such that $H_N \to H$ in some sense.

If $H_N$ are bounded and converge in the norm topology to $H$, then $H$ is trivially self-adjoint. However, the zeroes of the zeta function are unbounded, so $H$ must be an unbounded operator. For unbounded operators, strong resolvent convergence is the standard tool.

Even if $H_N$ converges to $H$ in the strong resolvent sense on a dense domain $\mathcal{D}$, the limiting operator $H$ might only be symmetric, not essentially self-adjoint. This means $H$ could have multiple self-adjoint extensions, or none at all (deficiency indices might not match).

## 3. Failure Modes in the Limit

### 3.1 Spectral Pollution
Spectral pollution occurs when the spectrum of the finite approximations contains values that do not belong to the spectrum of the limiting operator. 
$$ \exists \lambda \in \mathbb{R} : \lambda \in \sigma(H_N) \text{ for all } N, \text{ but } \lambda \notin \sigma(H) $$
This is highly common when approximating unbounded operators using basis truncations (like the Galerkin method). In the context of the zeta function, spectral pollution would mean our finite matrices produce "fake zeroes" that persist but have no counterpart in the actual zeta function.

### 3.2 Eigenvalue Escape (Loss of Compactness)
Eigenvalue escape is the phenomenon where true eigenvalues of the limiting operator $H$ are not approximated by the eigenvalues of $H_N$. The discrete spectrum of $H_N$ might "escape to infinity" as $N \to \infty$, leaving $H$ with empty point spectrum. This happens if the resolvent of $H_N$ loses compactness in the limit.

### 3.3 Emergence of Continuous Spectrum
The Berry-Keating operator $xp$ is essentially self-adjoint on $\mathbb{R}$, but its spectrum is entirely continuous (the whole real line). If our finite operators $H_N$ (which have purely discrete spectra) converge to something like $xp$, the discrete eigenvalues merge into a continuum. This is the failure mode Connes encountered, forcing him to look at the zeroes not as eigenvalues, but as an absorption spectrum (missing states from the continuum).

## 4. General Theorems and Constraints

Does any general theorem prevent these failures for the zeta construction?

### 4.1 The Abstract Cauchy Problem and Resolvent Convergence
Trotter-Kato theorems guarantee that if $H_N$ strongly converges to an essentially self-adjoint operator $H$, the unitary groups $e^{itH_N}$ converge strongly to $e^{itH}$. However, they do *not* guarantee the point spectrum is preserved without additional compactness assumptions.

### 4.2 Essential Spectrum Obstructions
Weyl's theorem states that compact perturbations do not change the essential spectrum. The potential $V_N$ encoding the primes in our construction grows. If the limiting potential is not relatively compact with respect to the kinetic term, the essential spectrum can change drastically.

In the Connes/Meyer framework, the failure mode (Emergence of Continuous Spectrum) is actually a feature, circumvented by defining a generalized trace (using a cutoff) where the zeroes appear in the distributional trace formula. 

For a true Hilbert-Polya Hamiltonian with purely discrete spectrum, no general theorem guarantees that self-adjoint $H_N$ matrices will converge to a self-adjoint $H$ with purely discrete spectrum unless the resolvents $(H_N - z)^{-1}$ are uniformly compact (e.g., they converge in norm to a compact operator). Proving uniform compactness for the prime-based potentials is precisely where the analytic difficulty of the Riemann Hypothesis lies.
