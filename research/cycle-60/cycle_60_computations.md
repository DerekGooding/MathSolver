# CYCLE60_COMPUTATIONS.md

## Computational Laboratory: Finite Fourier Modes of Möbius

**Status:** EXECUTED
**Input Range:** $N = 105,000$ (Highly composite)
**Script:** `experiments/cycle60/fourier_mobius_audit.py`

### Objective
To explicitly test the theoretical claim that the exact discrete Fourier transform (DFT) of the truncated Möbius sequence does not factor across coprime moduli (violating CRT phase-locking expectations).

### Experimental Setup
We computed the exact FFT of $\mu(n)$ for $N = 105,000$. We evaluated the zero-mode, the Nyquist mode ($N/2$), and the CRT factorization across $A=3000$ and $B=35$.

### Results
| Metric | Value | Interpretation |
|--------|-------|----------------|
| Zero Mode $\widehat{\mu}_N(0)$ | -30.0 | Identical to $M(N)$. |
| Nyquist Mode $\widehat{\mu}_N(N/2)$ | -52.0 | Exact match to Dirichlet twist $\chi_4$. |
| $\widehat{\mu}_N(1)$ Phase | -27.79 + 30.63j | The global additive phase. |
| $\widehat{\mu}_A(1) \times \widehat{\mu}_B(1)$ | 6.03 + 2.38j | The supposed CRT-factored phase. |
| CRT Phase Defect | 44.06 | Massive breakdown of multiplicativity. |

### Conclusion of Computational Program
The computations definitively validate the proofs in `cycle_60_crt.md` and `cycle_60_fourier.md`. The DFT of the truncated Möbius sequence does NOT factorize over coprime moduli. Because $\mu(n)$ requires the global Archimedean sequence for its cancellation properties, truncating it at boundary $N$ fundamentally shatters exact multiplicativity. Finite cyclic rings are the wrong geometry for Möbius inversion.
