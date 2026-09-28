# CYCLE67_EXACT_PRIME_POLYNOMIAL.md

## The Exact Weil Prime-Phase Polynomial

### Derivation (Phase 0 & 1)
For an admissible test function $f$ supported on $[-L, L]$, let $g = f*\tilde{f}$. By the Plancherel theorem, $g(x) = \frac{1}{2\pi} \int_{\mathbb{R}} |F(\tau)|^2 e^{i\tau x} d\tau$.
The exact prime-power penalty in the Weil quadratic form is:
$$ \mathcal{P}(f) = \sum_{p^k \le e^{2L}} \frac{\log p}{p^{k/2}} \left[ g(k\log p) + g(-k\log p) \right] $$

Substituting the Fourier representation of $g$:
$$ \mathcal{P}(f) = \frac{1}{2\pi} \int_{\mathbb{R}} |F(\tau)|^2 \left( \sum_{p^k \le e^{2L}} \frac{2\log p}{p^{k/2}} \cos(\tau k \log p) \right) d\tau $$

### Canonical Form
The exact prime Dirichlet polynomial required for the quadratic bound is:
$$ P_X(\tau) = \sum_{n \le X} \frac{2 \Lambda(n)}{\sqrt{n}} \cos(\tau \log n) \quad \text{where } X = e^{2L} $$

### 1. Connection to the Explicit Formula
This specific polynomial $P_X(\tau)$ is precisely the real part of the truncated logarithmic derivative of the Riemann zeta function, evaluated on the critical line: $\Re \left[ \frac{\zeta'}{\zeta}(1/2 + i\tau) \right]_{\text{truncated}}$.

### 2. The Prime vs. Prime-Power Decomposition (Phase 8)
$$ P_X(\tau) = P_X^{(p)}(\tau) + P_X^{(\text{pp})}(\tau) $$
- **Primes ($k=1$):** $P_X^{(p)}(\tau) = \sum_{p \le X} \frac{2 \log p}{\sqrt{p}} \cos(\tau \log p)$. This is the dominant oscillatory term, contributing $\sim 2 \sqrt{X}$ to the $L^\infty$ norm.
- **Prime Powers ($k \ge 2$):** $P_X^{(\text{pp})}(\tau)$ converges absolutely as $X \to \infty$. It contributes a bounded $O(1)$ constant to the supremum and is completely negligible compared to the $e^L$ growth of the prime term. The obstruction lies entirely in the $k=1$ primes.
