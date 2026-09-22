# Unconditional Explicit Formula Bounds

To test the variance anomaly mechanism, we must unconditionally bound the explicit formula.
For a test function $f$ localized at height $T$ with scale $L$, the explicit formula reads:
$$ X_f = X_{\text{poles}} + X_{\Gamma} - X_{\text{primes}} $$

## 1. The Prime Sum Bound
The prime sum is $X_{\text{primes}} = \sum_{p^m} \frac{\Lambda(p^m)}{p^{m/2}} \hat{f}(m \log p)$.
If the support of $\hat{f}$ is restricted to $[-A, A]$, the sum is truncated at $X = e^A$.
- **Unconditional Theorem:** If we restrict $X \le T$ (as in Montgomery's pair correlation approach), we can bound the variance of the prime sum using the mean value theorem for Dirichlet polynomials. The variance is unconditionally bounded by $\sim \frac{1}{\pi^2} \log X$.
- **The Noise Floor:** Without assuming RH, any attempt to extend $X > T$ runs into the off-diagonal terms of the Dirichlet polynomial. These off-diagonal terms cannot be bounded unconditionally better than $O(T^\epsilon)$ or worse, due to our lack of knowledge of the pair correlation for wide supports.

## 2. Comparison with Off-Line Zeros
If an off-line zero exists at $\beta = 1/2 + \delta$, it generates a linear signal of size $X^\delta$ in the explicit formula evaluated via primes up to $X$.
To rigorously detect this zero, we need:
$$ X^\delta > \text{Unconditional Noise Floor} $$
Since the unconditional noise floor for $X > T$ is $O(T^\epsilon)$, we must use $X \le T$.
But for $X \le T$, the signal is $T^\delta$.
If $\delta < \epsilon$, the signal is smaller than the noise. 
We cannot separate a zero slightly off the critical line from the unconditional uncertainty in the prime distribution.

## 3. Anti-Circularity Conclusion
Any claim that bounding the variance strictly rules out off-line zeros requires setting $\epsilon = 0$, which relies on knowing that the off-diagonal terms cancel perfectly. But the off-diagonal terms only cancel perfectly if the zeros obey exact GUE pair correlation, which in turn strictly relies on the zeros being on the critical line!
Therefore, the Cycle 5 mechanism contains a circular dependency: it requires GUE-level precision to detect the off-line zero, but the GUE-level precision is destroyed by the very existence of the off-line zero.
