# CYCLE65_LI_COEFFICIENTS.md

## Audit of Li Coefficient Sign-Change Asymptotics

### Phase 16: Correcting the Crossover Scale

In Cycle 64, we noted that an off-line zero causes the Li coefficients $\lambda_n$ to eventually go negative. We must derive the exact mathematical scale of this crossover.

### Derivation
Let $\rho = \beta + i\gamma$ be a hypothetical zero with $\beta = 0.5 + \delta$ (where $\delta > 0$).
By the functional equation, $1-\bar{\rho} = 0.5 - \delta + i\gamma$ is also a zero.
The Li coefficient sum includes the term:
$$ - \left( 1 - \frac{1}{1-\bar{\rho}} \right)^n $$
We compute the magnitude of the base:
$$ \left| 1 - \frac{1}{0.5 - \delta + i\gamma} \right|^2 = \frac{(0.5 + \delta)^2 + \gamma^2}{(0.5 - \delta)^2 + \gamma^2} = 1 + \frac{2\delta}{(0.5 - \delta)^2 + \gamma^2} $$
For large $\gamma$, this is approximately $1 + \frac{2\delta}{\gamma^2}$.
The term grows exponentially as roughly $\exp\left( n \frac{\delta}{\gamma^2} \right)$.

### Crossover Threshold
For pure zeros, the sum grows as $\sim \frac{n}{2} \log n$.
The exponential term from the off-line zero overtakes the pure growth when:
$$ \exp\left( n \frac{\delta}{\gamma^2} \right) \sim \frac{n}{2} \log n $$
Taking logarithms:
$$ n \frac{\delta}{\gamma^2} \sim \log n $$
Solving for $n$ yields the crossover scale:
$$ n_c \sim \frac{\gamma^2}{\delta} \log\left(\frac{\gamma^2}{\delta}\right) $$

### Conclusion
If an off-line zero exists extremely close to the critical line (e.g., $\delta = 10^{-10}$) but at a large height (e.g., $\gamma = 10^4$), the sign change does not occur until $n_c \sim \frac{10^8}{10^{-10}} \log(10^{18}) \sim 4 \times 10^{19}$. 
This definitively proves that finite numerical verification of Li coefficients (e.g., $n \le 10^{23}$) can only rule out zeros with specific macroscopic combinations of height and displacement. It cannot rule out zeros arbitrarily close to the line, rendering finite verification useless as an unconditional proof route.
