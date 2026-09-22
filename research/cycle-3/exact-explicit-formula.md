# The Exact Explicit Formula and Arithmetic Positivity

## 1. Test Function Class in Frequency Space
The Weil explicit formula is most rigorously stated using a test function $h(r)$ that is analytic in a strip $|\operatorname{Im} r| \le 1/2 + \epsilon$ and decays as $O(|r|^{-2})$.
The Fourier transform is $\hat{h}(x) = \int_{-\infty}^\infty h(r) e^{-irx} dr$.

## 2. The Explicit Formula
For the Riemann zeta function, the sum over non-trivial zeros $\rho = 1/2 + i\gamma$ is:
$$ \sum_{\gamma} h(\gamma) = \text{Poles} + \text{Primes} + \text{Archimedean} $$

Where:
- **Poles:** $h(i/2) + h(-i/2)$
- **Primes:** $-\frac{1}{2\pi} \sum_{n=2}^\infty \frac{\Lambda(n)}{\sqrt{n}} [ \hat{h}(\log n) + \hat{h}(-\log n) ]$
- **Archimedean:** $\frac{1}{2\pi} \int_{-\infty}^\infty h(r) \left[ \frac{\Gamma'}{\Gamma}\left(\frac{1}{4} + \frac{ir}{2}\right) + \frac{\Gamma'}{\Gamma}\left(\frac{1}{4} - \frac{ir}{2}\right) \right] dr - \frac{\log \pi}{\pi} \int_{-\infty}^\infty h(r) dr$

## 3. Fejér Kernel Transformation
We define the test function:
$$ h(r) = \hat{K}_L(r - T) = L \left( \frac{\sin(L(r-T)/2)}{L(r-T)/2} \right)^2 $$
This satisfies $h(r) \ge 0$ for all real $r$.
Its Fourier transform is:
$$ \hat{h}(x) = 2\pi K_L(x) e^{-iTx} $$
where $K_L(x) = \max(0, 1 - |x|/L)$ for $|x| \le L$ and $0$ otherwise.

## 4. The Exact Arithmetic Quantity $A_L(T)$
Substituting this into the explicit formula gives the completely rigorous, exact arithmetic quantity:

$$ A_L(T) = 2 \operatorname{Re} \left[ \hat{K}_L\left(T - \frac{i}{2}\right) \right] - 2 \sum_{p^m \le e^L} \frac{\log p}{p^{m/2}} K_L(m \log p) \cos(T m \log p) + \frac{1}{\pi} \int_{-\infty}^\infty \hat{K}_L(r - T) \left[ \operatorname{Re} \frac{\Gamma'}{\Gamma}\left(\frac{1}{4} + \frac{ir}{2}\right) - \frac{1}{2} \log \pi \right] dr $$

**Proposition:** $A_L(T) \ge 0$ for all $L > 0$ and $T \ge 0$.
