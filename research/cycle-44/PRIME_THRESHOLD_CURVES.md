# PRIME_THRESHOLD_CURVES.md

## Phase 8 & 9: Prime Threshold Curves and Kernel Analysis

We analyze the terms in the integration error identity:
$$ F(\epsilon) = \int_2^P \theta(t) (-x'_t(\epsilon)) dt - \sum_{m=2}^\infty \theta(Q_m(\epsilon)) $$

### The Derivative Kernel
The kernel is $-x'_t(\epsilon)$. We know $x_t$ is strictly decreasing with $t$, so $-x'_t > 0$.
$$ x_t(\epsilon) = \frac{\log((t^{1+\epsilon}-1)/(t^\epsilon-1))}{\log t} $$
For small $\epsilon$, $x_t \approx \frac{\log(1/\epsilon) - \log \log t}{\log t} + 1$.
Differentiating with respect to $t$:
$$ x'_t \approx \frac{-\frac{1}{t\log t}\log t - (\log(1/\epsilon) - \log \log t)\frac{1}{t}}{\log^2 t} = - \frac{1 + \log(1/\epsilon) - \log \log t}{t \log^2 t} $$
Since $\log(1/\epsilon) \approx \log(P \log P)$, the kernel is positive and varies extremely slowly across the bulk of the primes.

### The Thresholds $Q_m$
The threshold $Q_m$ is defined by $x_Q = m+1$.
Using the approximation $x_Q \approx \frac{\log(1/\epsilon)}{\log Q} + 1$, we get:
$$ m \approx \frac{\log(1/\epsilon)}{\log Q_m} \implies \log Q_m \approx \frac{1}{m} \log(1/\epsilon) \approx \frac{1}{m} \log(P \log P) $$
Thus $Q_m \approx (P \log P)^{1/m} \approx P^{1/m}$.
The discrete sum $\sum_{m \ge 2} \theta(Q_m) \approx \theta(P^{1/2}) + \theta(P^{1/3}) + \dots$
This matches the exact higher-order prime power sum in $\psi(P) - \theta(P) \approx \sqrt{P}$.

### Explaining the 0.20 Hypothesis
In the experiments, $F_k \approx \int_2^P \theta(t) (-x'_t) dt - \sqrt{P}$.
By substituting $\theta(t) \sim t$, the integral becomes:
$$ \int_2^P \frac{1 + \log(1/\epsilon) - \log \log t}{\log^2 t} dt $$
Since $\log(1/\epsilon) \approx \log P$, this integral evaluates asymptotically to $\frac{P}{\log P}$.
This explains the discovery in `ca_staircase_integration.py` that $F_k / (P_k/\log P_k) \approx 1.30$. 
The $0.20$ observed in Cycle 43 was merely $\frac{P_k / \log P_k}{P_k} = \frac{1}{\log P_k}$. For $P_k \approx 1000$, $1/\log 1000 \approx 0.14$, padded up to $\approx 0.20$ by the $1.30$ coefficient and secondary terms.
**Conclusion:** $F_k$ is not bounded by $\theta(P)$. It is unconditionally asymptotically equal to $O(P / \log P)$. The apparent $0.20$ was a finite-range illusion of a decaying function (Hypothesis D & E).
