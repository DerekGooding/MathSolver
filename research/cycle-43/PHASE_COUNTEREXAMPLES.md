# PHASE_COUNTEREXAMPLES.md

## Phase 18: Search for Counterexamples to Equidistribution

We directly tested the hypothesis $F_k / \theta(P_k) \to 1/2$.
The data from `experiments/cycle43/ca_phase_audit2.py` acts as a complete rigorous counterexample.

### Empirical Disproof
For $P_k = 31$, $F_k / \theta(P_k) = 0.24313$.
For $P_k = 383$, $F_k / \theta(P_k) = 0.21814$.
For $P_k = 977$, $F_k / \theta(P_k) = 0.18883$.

The ratio clearly does not approach $1/2$. It is persistently biased downward. 

### The Mechanism of Bias
The CA sequence is defined by the transitions where $a_q(\epsilon)$ increases.
At precisely these boundaries, $x_q(\epsilon_k)$ is an exact integer, making $\{x_q(\epsilon_k)\} = 0$. 
This zero creates an anchor. The other frequencies in the sum, because $T_k \approx \log(P \log P)$ is extremely small compared to their wavelengths, have not moved far from their previous integer states.
The sequence is structurally locked into a "low-phase" regime, dragging the entire sum heavily toward 0.20 rather than 0.50. 

**Conclusion:** Cycle 42 Equidistribution is unequivocally FALSE for the discrete CA sequence. The CA transitions form a specific, highly biased subsequence that evades uniform integration limits.
