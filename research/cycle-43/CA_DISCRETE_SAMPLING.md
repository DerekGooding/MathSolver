# CA_DISCRETE_SAMPLING.md

## Phase 6 & 12: CA Discrete Sampling Test

Does the exact CA transition sequence inherit the continuous average of $\frac{1}{2}\theta(P)$?
We tested this rigorously in `experiments/cycle43/ca_phase_audit2.py` by evaluating exactly at $\epsilon_k$.

### The Bias Mechanism
At exactly $\epsilon_k$, at least one prime $q$ is transitioning its exponent, meaning $x_q(\epsilon_k)$ is exactly an integer.
Therefore, its fractional part $\{x_q(\epsilon_k)\}$ is identically $0$. 
This immediately introduces a negative bias into the sum, because a term that would normally average to $0.5$ is forced to $0$.

### The Empirical Collapse
The exact computational evaluation proves that this bias is systemic and massive across the entire sum.
- For $P_k = 97$, $F_k / \theta(P_k) = 0.25998$
- For $P_k = 491$, $F_k / \theta(P_k) = 0.21021$
- For $P_k = 977$, $F_k / \theta(P_k) = 0.18883$

As $P_k$ grows, the ratio actively drifts further and further away from $0.5$. 

### The Illusion of Uniformity
Why did Cycle 42 observe values near 0.5?
Because the cycle 42 experiment evaluated the function at $T_{test} = (\epsilon_{k} + \epsilon_{k+1})/2$, exactly halfway between transitions! It was deliberately measuring the continuous time-average behavior *away* from the actual structural points of the Colossally Abundant numbers.

**Conclusion:** The discrete CA sequence actively destroys equidistribution. The sampling times $T_k = \log(1/\epsilon_k)$ are precisely the zero-crossings of the phases. This creates a severe, structurally forced bias that drags $F_k$ massively below $\frac{1}{2}\theta(P)$. CA parameters do not sample the continuous flow uniformly; they actively hunt its anomalies.
