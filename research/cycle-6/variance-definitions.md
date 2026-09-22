# Rigorous Definitions of Variance in the Zeros of the Riemann Zeta Function

This document rigorously defines variance and related statistical measures for the zeros of the Riemann zeta function $\zeta(s)$. Let the non-trivial zeros of $\zeta(s)$ be denoted by $\rho = \beta + i\gamma$. Assuming the Riemann Hypothesis, $\beta = 1/2$. We focus on the ordinates $\gamma$.

## 1. The Probability Space
To apply statistical mechanics and probability to the deterministic sequence of zeros $\gamma$, one standardizes a probability space. 
- **Probability Space $(\Omega, \mathcal{F}, \mathbb{P})$:** Let $\Omega = [T, 2T]$, endowed with the Borel $\sigma$-algebra $\mathcal{F}$, and the uniform probability measure $\mathbb{P}(A) = \frac{1}{T} \int_A \mathbf{1}_{[T, 2T]}(t) \, dt$ for $A \in \mathcal{F}$. 
- **Random Variable $t$:** We draw $t$ uniformly from $[T, 2T]$. Expectations of a function $F(t)$ are given by $\mathbb{E}[F] = \frac{1}{T} \int_T^{2T} F(t) \, dt$. As $T \to \infty$, we study the asymptotic behavior of these random variables.

## 2. Sliding-Window Variance $V(T, H)$
Let $N(t)$ denote the number of zeros $\rho = \beta + i\gamma$ with $0 < \gamma \le t$. 
The number of zeros in a sliding window of length $\frac{2\pi H}{\log T}$ (which contains exactly $H$ zeros on average) is:
$$ \Delta_H(t) = N\left(t + \frac{2\pi H}{\log T}\right) - N(t) $$
The **Sliding-window Variance** $V(T, H)$ is the variance of this quantity over our probability space:
$$ V(T, H) = \frac{1}{T} \int_T^{2T} \left( \Delta_H(t) - H \right)^2 dt $$

**Unconditional Status:** 
- Fujii (1974) proved unconditionally that $V(T, H) \ll H$ for bounded $H$.
- Unconditionally, we do not know the exact asymptotic $V(T,H) \sim \frac{1}{\pi^2} \log H$, which is predicted by Montgomery's Pair Correlation Conjecture (GUE model) and requires assuming the Riemann Hypothesis and strong assumptions on pair correlation.

## 3. Weighted Linear Statistics $X_f(t)$
Instead of a sharp indicator function (which leads to $\Delta_H(t)$), we use a smooth test function $f: \mathbb{R} \to \mathbb{R}$ (typically Schwartz class). 
The **Weighted Linear Statistic** is defined as:
$$ X_f(t) = \sum_{\gamma} f \left( (\gamma - t) \frac{\log T}{2\pi} \right) $$
The expected value is $\mathbb{E}[X_f] \sim \int_{-\infty}^\infty f(x) dx$. 
The variance is $\text{Var}(X_f) = \frac{1}{T} \int_T^{2T} \left( X_f(t) - \mathbb{E}[X_f] \right)^2 dt$.

**Unconditional Status:**
- Unconditionally, one can express the variance in terms of the form factor of the zeros. For test functions $f$ whose Fourier transforms $\hat{f}$ are supported in $[-1, 1]$, Montgomery's theorem on the form factor evaluates $\text{Var}(X_f)$ unconditionally as $T \to \infty$, matching the GUE prediction.

## 4. Smoothed Zero Counts
Smoothed zero counts are a continuous analogue of $N(t)$. They are defined by taking the imaginary part of the logarithm of $\zeta(s)$ and smoothing it, typically studying $S(t) = \frac{1}{\pi} \arg \zeta\left(\frac{1}{2} + it\right)$. 
The variance of $S(t)$ over $[T, 2T]$ is:
$$ \frac{1}{T} \int_T^{2T} |S(t)|^2 dt $$
**Unconditional Status:** 
- Selberg (1946) proved unconditionally that the variance of $S(t)$ is asymptotically $\frac{1}{2\pi^2} \log \log T$, and that appropriately normalized, $S(t)$ follows a standard normal distribution.

## 5. Pair-Correlation
The pair-correlation function studies the distribution of differences between pairs of zeros. 
For a suitable test function $f$, we define the sum:
$$ R_2(f, T) = \frac{1}{N(T)} \sum_{0 < \gamma, \gamma' \le T, \gamma \neq \gamma'} f\left((\gamma - \gamma') \frac{\log T}{2\pi}\right) $$

**Unconditional Status:**
- **Montgomery's Theorem (1973):** Unconditionally, if the Fourier transform $\hat{f}(u)$ is supported in $(-1, 1)$, Montgomery evaluated the limit of $R_2(f, T)$ as $T \to \infty$. 
- It matches the GUE prediction unconditionally for this restricted class of test functions. Extending the support of $\hat{f}$ beyond $[-1, 1]$ remains an open problem and relies on the generalized Twin Prime Conjecture (Hardy-Littlewood).
