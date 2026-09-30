# CYCLE 72: THE COMPLETE EXPLICIT-FORMULA GLM KERNEL

To build the Gelfand-Levitan-Marchenko operator without schematic ambiguity, we must write the exact distributional kernel derived from the full Riemann Explicit Formula.

## 1. The Explicit Formula
For a suitably normalized, even test function $h(x)$ and its Fourier transform $\hat{h}(E) = \int_\mathbb{R} h(x) e^{iEx} dx$, the sum over the nontrivial zeros $\rho = 1/2 + i\gamma$ satisfies:
$$ \sum_{\gamma} \hat{h}(\gamma) = W_{poles}(h) + W_{arch}(h) - W_{primes}(h) $$

We isolate the time-domain distribution $w(t)$ such that $\langle w, h \rangle = \sum \hat{h}(\gamma)$. The GLM kernel is then exactly $F(x,y) = w(x+y)$.

## 2. Component Breakdown

### A. The Nontrivial Zeros (The Spectral Measure)
The left-hand side is the trace of the spectral measure:
$$ d\mu(E) = \sum_{\gamma} \delta(E - \gamma) dE $$
If RH is true, all $\gamma \in \mathbb{R}$, making $d\mu$ a positive measure on $\mathbb{R}$.

### B. The Prime Powers
The arithmetic sum is:
$$ W_{primes}(h) = \sum_{p,k} \frac{\log p}{p^{k/2}} \left( h(\log p^k) + h(-\log p^k) \right) $$
This contributes a discrete sum of Dirac deltas to the kernel:
$$ w_{primes}(t) = -\sum_{p,k} \frac{\log p}{p^{k/2}} \left( \delta(t - \log p^k) + \delta(t + \log p^k) \right) $$

### C. The Poles ($s=0, 1$)
The poles of the zeta function at $s=0$ and $s=1$ correspond to spectral points $\gamma = \pm i/2$. Their contribution is:
$$ W_{poles}(h) = \hat{h}(i/2) + \hat{h}(-i/2) = \int_{-\infty}^\infty h(t) \left( e^{-t/2} + e^{t/2} \right) dt = 2 \int_{-\infty}^\infty h(t) \cosh(t/2) dt $$
This contributes an exponentially growing continuous background:
$$ w_{poles}(t) = 2 \cosh(t/2) $$
*Note: In some GLM formulations, this term requires the operator domain to be restricted or the background measure to be modified, as $\cosh(t/2)$ prevents $L^1(\mathbb{R})$ integrability.*

### D. The Archimedean/Gamma Factor (and Trivial Zeros)
The continuous term derives from the Gamma factor in the functional equation:
$$ W_{arch}(h) = h(0) \frac{\log \pi}{\pi} - \frac{1}{2\pi} \int_{-\infty}^\infty \hat{h}(E) \Re \frac{\Gamma'}{\Gamma}\left(\frac{1}{4} + \frac{iE}{2}\right) dE $$
The inverse Fourier transform of this Gamma logarithmic derivative is exactly known (see Burnol). The contour integration enclosing the poles of $\Gamma$ (which are exactly the trivial zeros of $\zeta(s)$ at $s = -2n$) evaluates this as a distribution. For $t \ne 0$, it is:
$$ w_{arch}(t) = - \frac{e^{-|t|/2}}{1 - e^{-2|t|}} = - \frac{1}{2 \sinh(|t|)} $$
At $t=0$, this distribution has a Principal Value singularity.

## 3. The Complete GLM Kernel
Summing these contributions, the exact, normalized time-domain distribution for the Riemann GLM kernel is:
$$ w(t) = 2 \cosh(t/2) - \frac{1}{2 \sinh(|t|)} - \sum_{p,k} \frac{\log p}{p^{k/2}} \left( \delta(t - \log p^k) + \delta(t + \log p^k) \right) $$

*(Distributional regularization is implied at $t=0$).*

## 4. Analyticity and Local Behavior
The discrete prime-comb experiment in Cycle 71 used only $w_{primes}(t)$. 
We proved that $w_{primes}(t)$ alone yields an indefinite Volterra operator with Fredholm determinant crossing zero.
Therefore, the positivity of the Riemann GLM operator relies precisely on the continuous terms $2\cosh(t/2) - \frac{1}{2\sinh(|t|)}$ providing the exact "stiffness" necessary to absorb the shock of the prime-power delta functions without the determinant collapsing.
