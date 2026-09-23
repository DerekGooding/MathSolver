# EXACT_PRIME_MODEL.md: The Exact Arithmetic Setup

## Phase 1: Repairing the Arithmetic Setup

### 1. The Infinite Euler Product
For $\Re(s) > 1$, the Riemann zeta function is defined as:
$$ \zeta(s) = \prod_{p} (1 - p^{-s})^{-1} $$
This relates the integers directly to the prime numbers via unique factorization.

### 2. Logarithmic Derivative
For $\Re(s) > 1$, taking the logarithmic derivative yields:
$$ -\frac{\zeta'(s)}{\zeta(s)} = \sum_{n=1}^{\infty} \frac{\Lambda(n)}{n^s} $$
where $\Lambda(n) = \log p$ if $n = p^k$, and $0$ otherwise.

### 3. The Explicit Formula
The exact explicit formula relating the prime powers to the zeros of $\zeta(s)$ (Riemann-von Mangoldt) evaluated on a smooth test function $f$ is:
$$ \sum_{n=1}^{\infty} \Lambda(n) f(\log n) + \sum_{n=1}^{\infty} \Lambda(n) f(-\log n) = \int_{-\infty}^{\infty} f(x) e^x dx - \sum_{\rho} F(\rho) - \sum_{n=1}^{\infty} F(-2n) + F(0) \text{ terms} $$
where $F(s) = \int_{-\infty}^{\infty} f(x) e^{(s-1/2)x} dx$, $\rho$ are the non-trivial zeros, $-2n$ are the trivial zeros, and the $e^x$ term arises from the pole at $s=1$. 

In its truncated sum form (Guinand-Weil style evaluated near $t$):
$$ \psi_0(x) = x - \sum_{\rho} \frac{x^\rho}{\rho} - \frac{\zeta'(0)}{\zeta(0)} - \frac{1}{2}\log(1-x^{-2}) $$

### 4. Functional Symmetry
The functional equation of $\zeta(s)$ is:
$$ \pi^{-s/2} \Gamma(s/2) \zeta(s) = \pi^{-(1-s)/2} \Gamma((1-s)/2) \zeta(1-s) $$
This imposes a symmetry on the non-trivial zeros:
$$ \rho \leftrightarrow 1 - \rho $$
Because $\zeta(\bar{s}) = \overline{\zeta(s)}$, the zeros are also symmetric across the real axis:
$$ \rho \leftrightarrow \bar{\rho} $$

**Crucial Distinction:**
The functional equation *only* enforces vertical/boundary symmetry ($\rho \leftrightarrow 1-\bar{\rho}$). It implies that if $\rho = \sigma + it$ is a zero, then $1-\sigma - it$ is a zero. It does **not** enforce horizontal localization ($\sigma = 1/2$). Horizontal localization requires an independent rigidity principle.
