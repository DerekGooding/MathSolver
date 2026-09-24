# THRESHOLD_MAP.md

## Phase 1 & 2: Quantitative Frontier and RH Thresholds

We audit the quantitative thresholds that, if crossed, would imply RH.

1. **Zero-Density Estimates**
   - *Estimate Form:* $N(\sigma, T) \ll T^{A(\sigma)(1-\sigma)}$
   - *Current Record:* $A(\sigma) \le 2.4$ for $\sigma$ near 1 (Huxley).
   - *Threshold for RH:* $A(\sigma) \to 0$ for all $\sigma > 1/2$. (Wait, even $A=0$ doesn't force RH! Density Hypothesis is $A=2$. RH implies $N(\sigma, T) = 0$ for $\sigma > 1/2$, which is stronger than any density hypothesis. No continuous parameter crosses a threshold to force exactly 0, unless the exponent drops to literally 0 and the constant is $<1$).

2. **Prime Distribution**
   - *Estimate Form:* $\psi(x) = x + O(x^\theta \log^2 x)$
   - *Current Record:* $\theta < 1$ is known, specifically $\theta = 1$ with zero-free regions giving error terms like $\exp(-c \sqrt{\log x})$. 
   - *Threshold for RH:* $\theta = 1/2$.
   - *Gap:* The entire range $(1/2, 1)$ is a vacuum. No known method pushes $\theta$ to a specific constant $<1$ without assuming a quasi-RH.

3. **Möbius Cancellation**
   - *Estimate Form:* $M(x) = O(x^\alpha)$
   - *Current Record:* $\alpha = 1$ with logarithmic saving.
   - *Threshold for RH:* $\alpha = 1/2 + \epsilon$.

4. **Critical Line Proportion**
   - *Estimate Form:* $\kappa = \liminf_{T \to \infty} \frac{N_0(T)}{N(T)}$
   - *Current Record:* $\kappa \ge 0.4173$ (Pratt et al., 2020).
   - *Threshold for RH:* $\kappa = 1$. (Note: $\kappa=1$ does not strictly imply RH, as there could be a density $0$ set of off-line zeros. To imply RH, $100\%$ is not enough; one needs $N_{\text{off}}(T) = 0$).

5. **de Bruijn-Newman Constant**
   - *Estimate Form:* $\Lambda \le c$
   - *Current Record:* $\Lambda \le 0.2$ (Polymath 15) and unconditionally $\Lambda \ge 0$ (Rodgers-Tao).
   - *Threshold for RH:* $\Lambda \le 0$. (Since $\Lambda \ge 0$, exactly $\Lambda=0$).

### Conclusion of the Map
There is no "gradual" parameter that implies RH at some intermediate value like $0.75$. In every formulation, the threshold for RH is the absolute mathematical limit of the inequality ($\theta=1/2$, $\Lambda=0$, $\alpha=1/2$). This implies that combination arguments (Theorem A + Theorem B) cannot succeed by simply accumulating small numerical gains.
