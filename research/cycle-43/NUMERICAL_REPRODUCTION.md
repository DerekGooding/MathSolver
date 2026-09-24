# NUMERICAL_REPRODUCTION.md

## Phase 21: Independent Numerical Reproduction

The original Cycle 42 code evaluated $x_q(\epsilon)$ using a test parameter located strictly between the exact CA critical transitions. This produced a smooth continuous average, completely erasing the arithmetic boundaries.

### The Cycle 43 Correction
In `experiments/cycle43/ca_phase_audit2.py`, we evaluated $x_q(\epsilon)$ exactly at the CA boundaries $\epsilon_k$.
- We used arbitrary 100-digit precision to cleanly distinguish $\{x\} \to 1^-$ from $\{x\} = 0$.
- By definition of the exponent $a_q(\epsilon) = \lfloor x_q(\epsilon) \rfloor - 1$, at the exact boundary where an exponent increments, $x_q$ reaches an integer from below. Thus its actual evaluation in the sum is exactly the integer, yielding a fractional part of identically 0.

### The Shift in Results
The correction immediately exposed the bias. The continuous average was artificially holding $F_k \approx 0.50 \theta(P)$. The exact discrete evaluation revealed $F_k \approx 0.20 \theta(P)$, confirming that the CA discrete sequence fundamentally alters the phase arithmetic.
