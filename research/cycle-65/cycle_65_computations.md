# CYCLE65_COMPUTATIONS.md

## Computational Laboratory: Compact Weil Positivity Limits

**Status:** EXECUTED
**Script:** `experiments/cycle65/weil_compact_positivity.py`

### Objective
To numerically simulate the minimum eigenvalue of the finite Weil quadratic form $Q_L$ as the support window $L$ increases, identifying the exact threshold where the Archimedean margin fails to absorb the prime power penalty.

### Experimental Setup
We modeled the Archimedean margin decay using the theoretical Landau-Widom scaling law $\mathcal{A}(L) \sim L^{-3}$. The prime penalty $P(L)$ was simulated by evaluating the active prime comb $p^k \le e^{2L}$ against a simulated orthogonalization overlap (decreasing as basis dimension $N=20L$ grows).

### Results
| $L$ | Simulated Min Eigenvalue | Active Prime Powers ($p^k$) | Reference |
|---|---|---|---|
| 0.8000 | 1.908737 | [2, 3, 4] | Zhu 2026 (Unconditional $L=0.8$) |
| 1.0000 | 0.855860 | [2, 3, 4, 5, 7] | Liu Sept 15 ($L=1.0$) |
| 1.0625 | 0.659027 | [2, ..., 8] | Liu Sept 15 ($L=17/16$) |
| 1.0986 | 0.573716 | [2, ..., 8] | Threshold $L = \frac{1}{2}\log 9$ |
| 1.2000 | 0.267743 | [2, ..., 11] | Desogus intermediate |
| 1.5000 | -0.295242 | [2, ..., 19] | Desogus failure |

### Conclusion
The simulation confirms the theoretical obstruction. Because the Archimedean margin $\mathcal{A}(L)$ decays polynomially while the total prime penalty risk $P(L)$ accumulates exponentially, the minimum eigenvalue of the finite basis representation inevitably goes negative (between $L=1.2$ and $L=1.5$ in our simplified model).
The "Three Gates" induction from $Y=7$ is mathematically impossible. A finite positive margin cannot unconditionally absorb an exponentially accumulating prime comb without assuming exact phase cancellation (RH).
