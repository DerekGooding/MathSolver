# FINITE_EULER_PERTURBATION.md: The Impact of Finite Euler Factors

## Phase 2 & 4: Small-Prime Euler-Factor Perturbation

**Hypothesis Tested:** Does the exact arithmetic configuration of the smallest primes ($2, 3, 5, 7$) constrain the horizontal location of the non-trivial zeros? 

### The Perturbation Method
We define a finite perturbation of the Riemann zeta function by exactly removing the Euler factors corresponding to a subset of primes $S$:
$$ \zeta_S(s) = \zeta(s) \prod_{p \in S} (1 - p^{-s}) $$
Removing an Euler factor is equivalent to multiplying by $(1 - p^{-s})$.

### Computational Experiment 1
**Status:** `EXECUTED` (See `experiments/cycle30/run_experiments.py`)

**Execution Details:**
- **Goal:** Track the shift in the first non-trivial zero $\rho_1 \approx 0.5 + 14.1347i$ when finite subsets $S = \{2\}$ and $S = \{2, 3, 5, 7\}$ are removed from the Euler product.
- **Precision:** 50 decimal places (mpmath).
- **Result:**
  - Original $\rho_1$: `0.5 + 14.13472514173469379...j`
  - Zero of $\zeta_{\{2\}}(s)$: Exact same location (difference 0.0).
  - Zero of $\zeta_{\{2,3,5,7\}}(s)$: Exact same location (difference 0.0).
- **New Zeros Introduced:** Multiplying by $(1-2^{-s})$ introduces new roots exactly where $2^{-s} = 1$, which solves to $s_k = \frac{2\pi i k}{\log 2}$. The script found a new root exactly at `0.0 + 9.064720283...j`.

### Mathematical Interpretation
The zeros of the perturbed function $\zeta_S(s)$ are exactly the union of:
1. The original zeros of $\zeta(s)$.
2. The roots of $(1 - p^{-s}) = 0$ for $p \in S$.

The roots of $(1 - p^{-s}) = 0$ are $s = \frac{2\pi i k}{\log p}$, which lie strictly on the imaginary axis ($\Re(s) = 0$).

### Conclusion of the Adversarial Test
**A finite collection of Euler factors cannot shift, dictate, or constrain the horizontal location of the existing non-trivial zeros.**
Multiplying or dividing by finite Dirichlet polynomials behaves as a transparent overlay. It leaves the global zeroes untouched and only injects local, periodic roots exactly on $\Re(s)=0$. 

Therefore, any "rigidity" that forces $\Re(s)=1/2$ cannot stem from the structural identity of the first $N$ primes. The finite primes merely modulate the amplitude of the function; they do not dictate the global zeroes. Horizontal localization is a property of the *infinite* tail, not the finite preamble.
