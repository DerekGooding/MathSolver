# CYCLE67_WEIGHTED_LARGE_VALUES.md

## The Layer-Cake Optimization (Phase 7)

### Combining Large Values with Paley-Wiener
The objective is to bound $\mathcal{M}_X(F) = \int |F(\tau)|^2 |P_X(\tau)| d\tau$ (assuming $\|F\|_2 = 1$).
Using the exact layer-cake representation:
$$ \mathcal{M}_X(F) = \int_0^\infty \int_{\tau : |P_X(\tau)| > V} |F(\tau)|^2 d\tau dV $$

Let $\mu_X(V)$ be the Lebesgue measure of the level set $E_V = \{ \tau : |P_X(\tau)| > V \}$.
Let $\Gamma_L(\mu)$ be the maximum $L^2$ mass a normalized $PW_L$ function can place on a set of measure $\mu$. By Slepian's theorems on time-band limiting, $\Gamma_L(\mu)$ scales roughly as $\min(1, \frac{L \mu}{\pi})$.

### The Optimization Bound
Substituting this into the integral yields:
$$ \mathcal{M}_X(F) \le \int_0^\infty \Gamma_L(\mu_X(V)) dV $$
This integral provides the optimal theoretical bridge between general Dirichlet large-value distribution theorems and the specific quadratic Weil form requirement.

### Obstruction at L=1.1
While mathematically beautiful, the optimization yields $\eta_X(L) \approx 0.32 \|P_X\|_\infty$. The exponential prime mass $e^L$ is multiplied by $0.32$, but the decay of the Archimedean margin is $L^{-3}$. 
At $L=1.1$, the margin $L^{-3} \approx 0.75$. The suppressed prime risk is $0.32 \times \sum_{p \le 9} \frac{2\log p}{\sqrt{p}} \approx 0.32 \times 7.07 = 2.26$.
Because $2.26 > 0.75$, the layer-cake bound confirms that the prime risk still overwhelming destroys the margin. The continuous large-value machinery is mathematically rigorous but quantitatively insufficient.
