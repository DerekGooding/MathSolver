# CYCLE60_ALGEBRA.md

## The Algebraic Mismatch: Divisor vs. Cyclic Convolution

### Phase 1: Finite-Ring Algebra Audit
The core hypothesis of Cycle 60 was that the discrete Fourier transform on finite integer rings could diagonalize the Möbius inversion identity. 
This rests on a profound algebraic category error.

**Divisor Convolution (Möbius Inversion):**
Operates on the multiplicative group of integers $(\mathbb{N}, \times)$. The identity is $1$, and the operation is $f * g(n) = \sum_{d|n} f(d) g(n/d)$.

**Cyclic Convolution:**
Operates on the finite additive group $(\mathbb{Z}/N\mathbb{Z}, +)$. The identity is $0$, and the operation is $f \star g(x) = \sum_y f(y) g(x-y)$.

### The Homomorphism Obstruction
The Discrete Fourier Transform (DFT) is specifically constructed to diagonalize additive cyclic convolution. To use the DFT to analyze Möbius inversion, there must exist a ring homomorphism from the divisor incidence algebra to the finite cyclic algebra. 
Such a homomorphism does not exist. The multiplicative group of integers contains elements of infinite order (the primes), whereas every element in $\mathbb{Z}/N\mathbb{Z}$ is a torsion element. Mapping the divisor lattice onto an additive circle irreversibly collapses the unique factorization geometry. 
**Conclusion:** The DFT diagonalizes the *wrong algebra*. A Fourier transform of the exact Möbius inversion identity over finite rings does not mathematically exist.
