# CYCLE69_VARIATIONAL_AUDIT.md

## Audit of the Cycle 69 Operator Asymptotics

### 1. The Rayleigh Quotient Asymmetry
In Cycle 68 and initial Cycle 69 reports, the flat test function $f_{\text{flat}}(x) = 1/\sqrt{2L}$ was used to evaluate the prime shift operator. This yielded $Q(f_{\text{flat}}) \sim 2e^L/L$.
**Correction:** By the variational principle, $Q(f_{\text{flat}})$ strictly provides a **lower bound** on the operator's spectral supremum:
$$ \sup \operatorname{spec}(T_{X,L}) \ge Q(f_{\text{flat}}) \sim \frac{2e^L}{L} $$
It does not establish an upper bound. The claim that $f_{\text{flat}}$ is the true optimizer was an invalid leap.

### 2. Disproof of the Spatial Overlap Heuristic
The heuristic that "shifts cause a linear $1 - a/2L$ loss of interval overlap for all functions" is definitively false.
For a single shift $T_a$, we explicitly constructed endpoint-concentrated functions. The numerical evaluation proves that the true supremum of $T_a$ is $2\cos(\pi / (\lfloor 2L/a \rfloor + 2))$. For shifts $a \to 2L$, this approaches $1.0$, whereas the flat envelope overlap approaches $0.0$.
**Correction:** Single shifts admit highly oscillatory or endpoint-concentrated eigenfunctions that almost entirely evade the spatial area penalty.

### 3. The True Operator Supremum
When evaluating the full prime sum operator $T_{X,L}$, numerical exact diagonalization reveals that the true spectral supremum is strictly larger than the flat-envelope lower bound, but strictly smaller than the Schur sum-of-maxima upper bound.
At $L=3.5$:
- Flat Lower Bound: $31.40$
- True Numerical Supremum: $36.62$
- Schur Upper Bound: $68.67$

**Correction:** The true operator supremum does not exactly equal the flat Rayleigh quotient. It is pushed higher by functions that find an optimal compromise between flatness and minor endpoint oscillations. 

### 4. Convergence Topology
Because $T_{X,L}$ is a finite sum of translation operators $\Pi_L S_a \Pi_L$ on a finite interval, it is a bounded but **non-compact** operator. 
**Correction:** The numerical values obtained via finite Fourier Galerkin methods compute the maximum eigenvalue of the finite-dimensional projection. As the dimension $N \to \infty$, these eigenvalues converge to the supremum of the spectrum of $T_{X,L}$. We must refer to this as $\sup \operatorname{spec}(T_{X,L})$ rather than the "maximum eigenvalue," as the supremum may belong to the essential spectrum.
