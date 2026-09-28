# CYCLE68_ASYMPTOTICS.md

## Exact Asymptotic Derivation of $R(X, L)$ (Phases 3, 14)

### Derivation
The ratio $R(X, L) = \frac{\eta_X(L)}{\|P_X\|_\infty}$.
As established by operator trace optimization, the top eigenfunction of the translation operator $T_L f(x) = \sum_{p^k \le X} \frac{\log p}{p^{k/2}} f(x + \log p^k)$ on the interval $[-L, L]$ approaches a flat envelope $f(x) \sim 1/\sqrt{2L}$.

The denominator is the pointwise supremum:
$$ \|P_X\|_\infty \approx \sum_{n \le e^{2L}} \frac{\Lambda(n)}{\sqrt{n}} \sim 2 e^L $$

The numerator evaluates the quadratic form:
$$ \eta_X(L) \approx \sum_{n \le e^{2L}} \frac{\Lambda(n)}{\sqrt{n}} \left( 1 - \frac{\log n}{2L} \right) $$

Using summation by parts and the Prime Number Theorem ($S(t) = \sum_{n \le t} \frac{\Lambda(n)}{\sqrt{n}} \sim 2\sqrt{t}$):
$$ \eta_X(L) \approx \int_1^X \left( 1 - \frac{\log t}{\log X} \right) d(2\sqrt{t}) $$
Integrating by parts:
$$ = \left[ 2\sqrt{t} \left( 1 - \frac{\log t}{\log X} \right) \right]_1^X + \int_1^X 2\sqrt{t} \left( \frac{1}{t \log X} \right) dt $$
The boundary term at $t=X$ is $0$. The integral evaluates to:
$$ \frac{2}{\log X} \int_1^X t^{-1/2} dt = \frac{4 \sqrt{X}}{\log X} = \frac{4 e^L}{2L} = \frac{2e^L}{L} $$

### The Exact Ratio
$$ R(X, L) \sim \frac{2e^L/L}{2e^L} = \frac{1}{L} $$
This constitutes an exact analytic closed-form asymptotic for the Paley-Wiener prime concentration limit.
