# RANDOM_CONTROL.md

## Phase 24 & 25: Random-Phase Control Model

To formalize the failure of equidistribution, we compare it against a true random model.

### The Uniform Random Model
Assume $U_q \sim \text{Uniform}[0, 1)$ are independent random variables.
$$ F_{random} = \sum_{q \le P} U_q \log q $$
- Expected value: $E[F_{random}] = \frac{1}{2} \theta(P)$.
- Variance: $\text{Var}(F_{random}) = \frac{1}{12} \sum \log^2 q \approx \frac{1}{12} P \log P$.
- Standard Deviation: $\sigma \approx \sqrt{P \log P / 12}$.

For $P = 977$:
- $\theta(977) \approx 935.5$.
- $E[F_{random}] \approx 467.7$.
- $\sigma \approx \sqrt{977 \cdot 6.8 / 12} \approx 23.5$.

### The True CA Evaluation
From our Python execution:
- Actual $F_{977} = 176.66$.
- This is $467.7 - 176.66 = 291$ below the mean.
- $291 / 23.5 \approx 12.3$ standard deviations below the mean!

**Conclusion:** A $12\sigma$ deviation at $P=977$ is mathematically impossible under the random phase hypothesis. The fractional phases evaluated at the CA transition grid are unequivocally NOT independent uniform random variables. The CA discrete structure exerts an overwhelming deterministic downward bias on the phase sum.
