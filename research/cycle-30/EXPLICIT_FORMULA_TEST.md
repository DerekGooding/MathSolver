# EXPLICIT_FORMULA_TEST.md: Finite Truncation of the Explicit Formula

## Phase 7: Explicit-Formula Prime/Zero Duality

**Hypothesis Tested:** Can a finite-prime truncation of the explicit formula reconstruct horizontal zero data ($\Re(\rho) - 1/2$) independent of the infinite tail?

### The Truncated Sum
We evaluate the Guinand-Weil explicit formula approximation near a known zero height $t$:
$$ F_Y(t) = \sum_{n \le Y} \frac{\Lambda(n)}{\sqrt{n}} \cos(t \log n) $$

### Computational Experiment 3
**Status:** `EXECUTED` (See `experiments/cycle30/run_experiments.py`)

**Execution Details:**
- **Goal:** Evaluate $F_Y(t)$ at the first zero $t_1 = 14.13472514\dots$ for increasing prime cutoffs $Y$.
- **Result:**
  - $Y=10$: Sum = $-1.641$
  - $Y=100$: Sum = $-3.476$
  - $Y=1000$: Sum = $-6.998$
  - $Y=10000$: Sum = $-15.844$

### Mathematical Interpretation
The sum $F_Y(t)$ diverges toward $-\infty$ as $Y \to \infty$. This divergence is the construction of the delta-function singularity at the zero $\rho = 1/2 + it_1$. 

**Can this recover $\Re(\rho) = 1/2$?**
If we assumed $\rho = \sigma + it_1$, the required weighting in the sum would be $n^{-\sigma}$. By choosing the test weighting $n^{-1/2}$, the sum builds the divergence. 
However, any finite truncation $F_Y(t)$ yields a finite real number. There is no rigorous inequality linking the finite sum's value to the exact horizontal offset $|\sigma - 1/2|$. 

To extract $\sigma$ from $F_Y(t)$, we would need a bound on the tail $\sum_{n > Y} n^{-\sigma} \cos(t \log n)$. But bounding this tail *is* exactly the problem of bounding the zeta function in the critical strip, which depends on the zeros.

### The Artifact of Truncation
Numerical attempts to extract $\sigma$ from finite explicit formulas often succeed in practice only because they assume the functional equation or use test functions that are perfectly symmetric around $1/2$. The apparent "reconstruction" of $\sigma=1/2$ is an artifact of plugging in a symmetric test function, not a genuine extraction of $\sigma$ from the finite primes.

**Verdict:** 
The finite explicit formula sum builds the singularity, but finite truncations cannot perfectly localize $\Re(s)=1/2$ independent of the infinite tail. The truncation error masks any potential horizontal bound.
