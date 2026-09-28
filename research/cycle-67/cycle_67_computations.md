# CYCLE67_COMPUTATIONS.md

## Computational Laboratory: Pointwise vs. Quadratic Prime Bounds

**Status:** EXECUTED
**Script:** `experiments/cycle67/dirichlet_prime_phase.py`

### Objective (Phase 17)
Compute the exact ratio between the Paley-Wiener weighted maximum $\eta_X(L)$ and the trivial pointwise bound $\|P_X\|_\infty$ to determine if the concentration gap scales favorably.

### Results
| L | $\|P_X\|_\infty$ | $\eta_X(L)$ | Ratio |
|---|---|---|---|
| 0.50 | 0.980258 | 0.490129 | 0.5000 |
| 0.80 | 2.941974 | 1.219137 | 0.4144 |
| 1.00 | 5.852468 | 1.928660 | 0.3295 |
| 1.10 | 7.075006 | 2.285711 | 0.3231 |
| 1.20 | 8.520991 | 2.695515 | 0.3163 |
| 1.50 | 13.015654 | 4.286431 | 0.3293 |

### Findings
1. **The Gap is Real:** The Paley-Wiener quadratic bound is strictly and massively lower than the pointwise bound. The uncertainty principle successfully prevents the test function from concentrating entirely on the phase-alignment peaks.
2. **The Asymptotics Fail:** The ratio stabilizes around $0.32$. It does not decay to 0. 
3. **The Wall Survives:** Because $0.32 e^L$ still grows exponentially, it crosses the polynomially decaying Archimedean margin $L^{-3}$ roughly at $L \approx 1.15$. The gap bought us a tiny fraction of a step, but the quadratic wall remains mathematically intact.
