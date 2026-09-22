# Exact Off-Line Contribution and The Symmetry Audit

## 1. The 4-Zero Symmetry Orbit
Suppose there is a hypothetical off-line zero $\rho_0 = \beta + i\gamma$ with $\beta = 1/2 + \delta$ ($\delta > 0$).
By the functional equation and complex conjugation, the zeros of $\zeta(s)$ must be symmetric about the real axis and the critical line. Therefore, this zero comes in a 4-zero orbit (assuming $\gamma \neq 0$):
1. $\rho_1 = 1/2 + \delta + i\gamma$
2. $\rho_2 = 1/2 - \delta + i\gamma$
3. $\rho_3 = 1/2 + \delta - i\gamma$
4. $\rho_4 = 1/2 - \delta - i\gamma$

## 2. Contribution to Linear Statistics
Consider a weighted linear statistic of the zeros:
$$ X_f = \sum_{\rho} f(\rho) $$
where $f$ is a suitable analytic test function. By the explicit formula, this is equal to a prime sum:
$$ \sum_\rho f(\rho) = \text{Poles} + \text{Gamma} - \sum_{n=2}^\infty \frac{\Lambda(n)}{\sqrt{n}} \left( g(\log n) + g(-\log n) \right) $$
If we isolate the contribution of the 4-zero orbit to the zero-sum side, it is:
$$ f(1/2+\delta+i\gamma) + f(1/2-\delta+i\gamma) + f(1/2+\delta-i\gamma) + f(1/2-\delta-i\gamma) $$
If we test the system with a function localized near the height $\gamma$, the term $f(1/2+\delta+i\gamma)$ evaluates to some amplitude $A$.

## 3. The Local vs Global Variance Disconnect
The Cycle 5 claim hypothesized that this amplitude creates a "macroscopic variance anomaly." We must separate the *linear statistic* from the *variance of critical-line zero counts*.

If we measure the global sliding-window variance $V(T, H) = \frac{1}{T} \int_T^{2T} (N_0(t, H) - \mathbb{E}N_0)^2 dt$, a single 4-zero off-line orbit produces a strictly *local* perturbation in $N_0(t, H)$ around $t \approx \gamma$. 
Because the variance is defined as an average over the entire interval $[T, 2T]$, a local perturbation of constant (or even logarithmic) size contributes $O(1/T)$ to the global integral. 
**As $T \to \infty$, the contribution of a finite number of off-line zeros to the global variance is exactly zero.**

Therefore, the implication:
`large local explicit-formula contribution => large global variance`
is mathematically **FALSE**. An off-line zero can be completely hidden in global variance statistics.

## 4. The Dirichlet Polynomial Resolution Limit
If one attempts to use a local statistic (e.g., evaluating the explicit formula at $t = \gamma$), one must bound the prime sum unconditionally.
The prime sum is a Dirichlet polynomial of length $X$. To detect the amplitude of an off-line zero at $\beta = 1/2+\delta$, the polynomial length $X$ must be large enough that $X^\delta$ overcomes the unconditional error terms.
However, unconditional bounds on such Dirichlet polynomials (e.g., Montgomery's pair correlation theorem) strictly require $X \le T$ (support of $\hat{f}$ inside $[-1,1]$).
If $X \le T$, the signal from the off-line zero is $T^\delta$.
The unconditional error term is $O(T^\epsilon)$.
If the off-line zero is very close to the critical line (i.e., $\delta < \epsilon$), the signal $T^\delta$ is strictly smaller than the unconditional noise floor $T^\epsilon$. The off-line zero is perfectly camouflaged by the unresolvable prime oscillation.
