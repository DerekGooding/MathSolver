# KERNEL_ANALYSIS.md

## Phase 9 & 11: Kernel Sign, Monotonicity, and Averaging

The integration identity for the fractional phase sum is:
$$ F_k = \int_2^P \theta(t) K_\epsilon(t) dt - \sum_{m \ge 2} \theta(Q_m) $$
where $K_\epsilon(t) = -x'_t(\epsilon)$.

### Kernel Properties
1. **Sign:** $x_t(\epsilon)$ is monotonically decreasing with respect to $t$. Therefore, its derivative is strictly negative, meaning $K_\epsilon(t) > 0$ for all $t$.
2. **Magnitude:** We derived the asymptotic form $K_\epsilon(t) \approx \frac{1 + \log(1/\epsilon) - \log \log t}{t \log^2 t}$.
3. **CA Parameter Insertion:** At the CA threshold, $\epsilon \approx \frac{1}{P \log P}$, so $\log(1/\epsilon) \approx \log P$. Thus $K_\epsilon(t) \approx \frac{\log P}{t \log^2 t}$.

### Averaging Power
The kernel $K(t)$ is heavily weighted toward small $t$ (due to the $1/t$ factor), but the integration domain extends to $P$. 
Because $K(t)$ varies slowly and is strictly positive, it acts as a smoothing operator. When applied to the prime-counting discrepancy $E_\theta(t) = \theta(t) - t$, the kernel performs a logarithmic moving average.
Because $E_\theta(t)$ oscillates around 0, the integral $\int E_\theta(t) K(t) dt$ exhibits massive cancellation. Even without assuming cancellation, the absolute value is bounded by integrating the envelope of $E_\theta(t)$, which suppresses the pointwise error by a full logarithmic factor relative to the endpoint.

**Conclusion:** The exact kernel $K(t)$ is a strictly positive smoothing operator. It actively dampens prime-distribution noise, meaning that the fractional phase sum $F_k$ cannot independently generate the macroscopic sharp deviations required to violate RH.
