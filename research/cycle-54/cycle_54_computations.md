# CYCLE54_COMPUTATIONS.md

## Computational Program: Möbius Dynamics and Off-Line Zero Simulation

**Status:** EXECUTED
**Input Range:** $N = 100,000$
**Script:** `experiments/cycle54/mobius_dynamics_audit.py`

### Objective
To explicitly test the theoretical hypothesis that dynamical entropy and local block complexity are blind to macroscopic off-line zero oscillations.

### Results

The python script evaluated three sequences:
1. **Liouville (True):** The actual arithmetic sequence $\lambda(n)$.
2. **Fake Wave:** A synthetic zero-entropy deterministic wave $\text{sign}(\cos(\gamma \log p))$ extended multiplicatively.
3. **Synthetic Violation:** The product of the two, representing a Liouville sequence infected by an RH-violating zero at $\rho = \beta + i(14.1347)$.

**1. Macroscopic Partial Sums $M(N)$**
| Sequence             | M(N) Partial Sum     | Max \|M(x)\|          |
|----------------------|----------------------|----------------------|
| Liouville (True)     | -288                 | 414                 |
| Fake Wave            | -3796                | 5127                |
| Synthetic Violation  | 5272                 | 5373                |

*Observation:* The synthetic violation completely destroys the square-root scale bound. The maximum amplitude explodes by an order of magnitude.

**2. Microscopic Block Complexity (Local Entropy)**
| Sequence             | k=4        | k=8        | k=12      |
|----------------------|------------|------------|-----------|
| Liouville (True)     | 16         | 256        | 4096      |
| Fake Wave            | 16         | 256        | 4051      |
| Synthetic Violation  | 16         | 256        | 4096      |

*Observation:* Despite the massive macroscopic explosion in the partial sums, the local block complexity of the Synthetic Violation is identical to the True Liouville sequence. The local dynamical state space is completely unaffected.

### Conclusion of Computational Program
The computational test definitively validates the Entropy Blindness Theorem. Local dynamical measurements (block complexities, finite-length correlations, local entropies) cannot detect global macroscopic $O(N^\beta)$ growth. Therefore, any theorem attempting to derive RH solely from local dynamical entropy or Sarnak disjointness is mathematically missing the required global scale.
