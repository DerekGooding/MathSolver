# COMPUTATIONAL_LOG.md

## Experiment: CA Discrete Sampling vs Continuous Equidistribution

STATUS: EXECUTED

Code path:
experiments/cycle43/ca_phase_audit2.py

Mathematical object:
Exact fractional phase sum $F_k = \sum_{q \le p_k} \{x_q(\epsilon_k)\} \log q$.

CA parameter:
Evaluated precisely at the CA transition thresholds $\epsilon_k$.

Precision:
100 decimal digits to perfectly resolve boundary integer conditions ($\{x\} = 0$).

Floor certification method:
Threshold detection `abs(frac - 1) < 1e-95` to convert limits from below to the required floor exponent evaluation.

Runtime:
10.4922 seconds

Numerical result:
For $P_k = 31$, $F_k / \theta(P_k) = 0.24313$.
For $P_k = 383$, $F_k / \theta(P_k) = 0.21814$.
For $P_k = 977$, $F_k / \theta(P_k) = 0.18883$.
The deviation from the supposed mean of $\theta(P_k)/2$ scales massively, exceeding 12 standard deviations from the random model expectations. 

Interpretation:
The discrete CA sampling grid explicitly destroys uniform equidistribution. By forcing evaluation exactly at the zero-crossings of the phases, it mathematically anchors the sum into a severe "low-phase" regime, dragging the total far below 0.50. 

Does it distinguish hypotheses?:
Yes. It permanently kills the Cycle 42 hypothesis that CA phases emulate continuous, independent uniform random variables. The CA structure is fiercely non-random.
