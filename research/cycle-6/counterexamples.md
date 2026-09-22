# Adversarial Counterexamples

This document outlines theoretical attempts to construct adversarial configurations of zeros that contain an off-line zero, yet evade detection by variance-based statistics.

## 1. The "Hidden Orbit" Counterexample

**Goal:** Construct a zero configuration with an off-line orbit at $\beta = \frac{1}{2} \pm \delta$, such that the critical-line zeros remain locally GUE-like, and the proposed variance statistic remains within the expected $1\sigma$ bounds of the Riemann Hypothesis (RH) baseline.

### 1.1 Local GUE Preservation

To maintain local GUE statistics, the off-line orbit is inserted by replacing two adjacent critical-line zeros $\gamma_k, \gamma_{k+1}$ with the pairs $\frac{1}{2} \pm \delta + i\gamma_0$, where $\gamma_0 \approx \frac{\gamma_k + \gamma_{k+1}}{2}$. 
By keeping the remaining infinite set of critical-line zeros exactly distributed according to a generic GUE draw, all statistical tests (like the pair correlation or nearest-neighbor spacing) computed over a macroscopic interval $[T, 2T]$ will overwhelmingly reflect the GUE background. A single local modification is a measure-zero set in the large $T$ limit and does not shift the global statistical distributions.

### 1.2 Small Variance Preservation

The proposed variance statistic relies on the explicit formula, linking sums over zeros to sums over primes up to some cutoff $X$.
The deviation caused by the off-line orbit is:
$$ \Delta S(X) = \sum_{p < X} \frac{\log p}{p^{1/2 + i\gamma_0}} (\cosh(\delta \log p) - 1) f\left(\frac{\log p}{\log X}\right) $$
For the variance to remain small, we need $\Delta S(X)$ to be on the order of the natural fluctuations of the prime sum.

## 2. Hiding Mechanisms

### 2.1 The Symmetry Partner Trap

As noted in the synthetic tests, $\cosh(\delta \log p) - 1 \approx \frac{1}{2}\delta^2 \log^2 p$. 
If we choose $\delta \propto 1/\log T$ (the characteristic spacing of zeros), then for any fixed $X \ll T$, the term $\delta^2 \log^2 p$ is extremely small. The deviation from the symmetry partners effectively nullifies the signal for small prime cutoffs.
If the test employs a short Dirichlet polynomial (e.g., $X = T^\theta$ for small $\theta > 0$), the off-line zero is perfectly hidden because the test lacks the "resolution" to distinguish a closely spaced off-line pair from a critically aligned pair.

### 2.2 Prime Oscillation Camouflage

Even if $\delta$ is large enough that $\delta^2 \log^2 X$ is non-negligible, the adversarial configuration can exploit the oscillatory factor $p^{-i\gamma_0}$.
We can adversarially choose $\gamma_0$ such that it aligns with the destructive interference of the prime sum. Specifically, by picking $\gamma_0$ from the valleys of the quasi-periodic function $F(t) = \sum_{p < X} \frac{\log^3 p}{p^{1/2+it}}$, the resulting perturbation $\Delta S(X)$ can be made anomalously small. 

By coupling a suitably small $\delta$ with an adversarial $\gamma_0$ that minimizes the local prime sum, the excess variance introduced by the off-line zero is entirely masked by the natural variance of the GUE critical-line zeros. This constitutes a severe counterexample to the necessity of RH for bounding the proposed variance.
