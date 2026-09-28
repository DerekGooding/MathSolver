# CYCLE68_PALEY_WIENER.md

## Paley-Wiener Concentration and Spatial Overlap

### The Dual Perspectives (Phase 2 & 5)
The peak-squeezing theorem can be understood purely through Fourier concentration (Landau-Pollak), but the exact $1/L$ constant is much easier to derive in the dual physical space.

### The Overlap Constraint
Because $F \in PW_L$, its inverse Fourier transform $f(x)$ must be identically zero outside $[-L, L]$.
The prime-phase polynomial acts in physical space by shifting the function by $a = \log n$.
The term $\int f(x) f(x+a) dx$ represents the overlap of the test function with a shifted copy of itself.
If $a = \log n \approx 2L$, the shift moves almost the entire function out of the $[-L, L]$ window. The overlap area shrinks linearly as $(2L - a) / 2L = 1 - a / 2L$.

### The Inevitable Decay
In the frequency domain, this means that $F(\tau)$ is too broad to squeeze into the narrow prime phase-alignment peaks. 
In the physical domain, this means that $f(x)$ simply runs out of room on the interval $[-L, L]$ to overlap with the highest-risk prime shifts.

The geometric constraint is absolute. It proves that the Paley-Wiener restriction structurally forces a $1/L$ decay factor on the maximal quadratic risk.
