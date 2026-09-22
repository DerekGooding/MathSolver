# Synthetic Zero Set Construction and Testing

This document details the construction of a mathematically controlled synthetic zero set to evaluate the robustness of our variance bounds against off-line perturbations.

## 1. Baseline Zero Set Construction

We start with a baseline set of zeros $\{\gamma_j\}$ on the critical line $\Re(s) = \frac{1}{2}$. To emulate the local statistics of the Riemann zeta function, we draw the local spacings $\delta_j = \gamma_{j+1} - \gamma_j$ from the Gaussian Unitary Ensemble (GUE) nearest-neighbor spacing distribution, specifically the Gaudin distribution, with mean spacing governed by $\frac{2\pi}{\log(\gamma/2\pi)}$ for $\gamma_j \approx \gamma$.

The baseline variance statistic $V_T(\text{baseline})$ is computed over the interval $[T, 2T]$. By construction, since all zeros lie on the critical line, this represents our null hypothesis behavior.

## 2. Perturbation from One Off-Line Orbit

We introduce a single off-line zero at $s_0 = \beta_0 + i\gamma_0$, where $\beta_0 = \frac{1}{2} + \delta$ for some small $\delta > 0$. 
Due to the functional equation and Schwarz reflection principle, this forces an "orbit" of four zeros (if $\beta_0 \neq \frac{1}{2}$ and $\gamma_0 \neq 0$):
- $\rho_1 = \frac{1}{2} + \delta + i\gamma_0$
- $\rho_2 = \frac{1}{2} - \delta + i\gamma_0$
- $\rho_3 = \frac{1}{2} + \delta - i\gamma_0$
- $\rho_4 = \frac{1}{2} - \delta - i\gamma_0$

We replace a local cluster of baseline critical-line zeros with this off-line orbit to maintain the overall counting function $N(T)$. 

## 3. Scaling with $T$, $\delta$, and $\gamma$

We analyze the perturbation to our test statistic $\Delta V = V_T(\text{perturbed}) - V_T(\text{baseline})$.

- **Scaling with $\delta$:** The perturbation to the explicit formula (and thus our variance measure) from the displacement $\delta$ typically scales as $\cosh(\delta \log p) - 1 \approx \frac{1}{2}\delta^2 (\log p)^2$ for small $\delta$. We test this quadratic scaling for $\delta \in [10^{-4}, 10^{-1}]$.
- **Scaling with $\gamma$:** The position of the off-line zero $\gamma_0 \in [T, 2T]$ affects the local density of zeros. The influence on the smoothed sums scales with the test function evaluated at $\gamma_0$.
- **Scaling with $T$:** As $T \to \infty$, the logarithmic factor in the density $\log(T/2\pi)$ increases. The signal from a fixed $\delta$ perturbation may be drowned out by the natural variance of the GUE background if $T$ is taken sufficiently large without scaling $\delta$.

## 4. Cancellation from Symmetry Partners

A key vulnerability in variance-based tests is the cancellation between symmetry partners. The paired zeros at $\frac{1}{2} \pm \delta + i\gamma_0$ contribute to prime sums via:
$$ p^{-(\frac{1}{2} + \delta + i\gamma_0)} + p^{-(\frac{1}{2} - \delta + i\gamma_0)} = p^{-1/2 - i\gamma_0} (p^{-\delta} + p^{\delta}) = p^{-1/2 - i\gamma_0} \cdot 2\cosh(\delta \log p) $$
Since $2\cosh(\delta \log p) = 2(1 + \frac{1}{2}\delta^2 \log^2 p + \dots)$, the leading term perfectly matches two zeros on the critical line. The deviation is strictly positive and of order $O(\delta^2)$.
If $\delta$ is exceptionally small ($\delta \ll 1/\log X$ where $X$ is the truncation point of our prime sum), the cancellation from the symmetry partners makes the off-line zero virtually indistinguishable from two critical line zeros in any finite-length smoothed explicit formula. Our synthetic tests explicitly measure the threshold at which this $O(\delta^2)$ term falls below the natural variance floor of the GUE baseline.
