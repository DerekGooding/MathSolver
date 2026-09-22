# Weil Distribution and Finite Riemann Zeros

## The Truncated Weil Distribution

The exact Weil explicit formula states that for a test function $f$:
$$ \sum_\rho \tilde{f}(\rho) = f(0) \log(4\pi) + \int_{-\infty}^\infty f(x) (e^{x/2} + e^{-x/2}) dx - \sum_{n=1}^\infty \frac{\Lambda(n)}{\sqrt{n}} (f(\log n) + f(-\log n)) $$
Wait, the archimedean term in Weil's explicit formula is slightly different.
Actually, the exact standard form of the Riemann explicit formula for a function $h(x)$ (where $h$ is even) is:
$$ \sum_\rho \tilde{h}(\gamma) = h(0) \frac{\log \pi}{2\pi} + \frac{1}{2\pi} \int_{-\infty}^\infty h(x) \frac{\Gamma'(1/4 + ix/2)}{\Gamma(1/4 + ix/2)} dx - \frac{1}{2\pi} \sum_{n=2}^\infty \frac{\Lambda(n)}{\sqrt{n}} (h(\log n) + h(-\log n)) $$
Wait, if $s = 1/2 + i\gamma$. The Fourier transform relates $x$ and $\gamma$.

Let's use the simplest possible formulation of the finite prime trace formula.
The density of Riemann zeros is roughly given by the Riemann-von Mangoldt formula:
$N(T) \approx \frac{T}{2\pi} \log \frac{T}{2\pi e}$.
The prime sum acts as a fluctuation around this average density.
If we truncate the prime sum to $P$, the distribution of "finite zeros" $\gamma_n^{(P)}$ should satisfy the truncated trace formula.

Let's define a matrix $M_P$ whose trace formula matches the truncated sum.
Wait! Connes' explicit space is $L^2(\mathbb{R}^*_+) \dots$
Actually, let's look at the distribution:
$D_P(x) = \frac{1}{2\pi} \frac{\Gamma'(1/4 + ix/2)}{\Gamma(1/4 + ix/2)} - \frac{1}{2\pi} \sum_{p \le P, m} \frac{\log p}{p^{m/2}} (\delta(x - \log p^m) + \delta(x + \log p^m))$.
The Fourier transform of this distribution gives the density of zeros!
Let $d(\gamma) = \frac{1}{2\pi} \log \frac{\gamma}{2\pi} + \text{fluctuations}$.
By truncating the primes, the fluctuations become a finite sum of cosines!
Specifically, the density of zeros is:
$d_P(\gamma) = \frac{1}{2\pi} \log \frac{\gamma}{2\pi} - \frac{1}{\pi} \sum_{p \le P} \sum_{m=1}^\infty \frac{\log p}{p^{m/2}} \cos(\gamma m \log p)$.
THIS IS IT!
The "finite Riemann zeros" are simply the roots of the integrated density function, or the points where the quantum density of states is concentrated.
More precisely, the counting function for the finite system is:
$N_P(T) = \bar{N}(T) + S_P(T)$,
where $\bar{N}(T) = \frac{T}{2\pi} \log \frac{T}{2\pi e} + \frac{7}{8}$
and the finite prime fluctuation is:
$S_P(T) = - \frac{1}{\pi} \sum_{p \le P} \sum_{m=1}^\infty \frac{1}{m p^{m/2}} \sin(T m \log p)$.

Let's compute the roots of $N_P(T) = n - \frac{1}{2}$ to find the "finite Riemann zeros" $\gamma_n^{(P)}$!
This is the semiclassical quantization (Bohr-Sommerfeld) of the finite prime system.
According to the prompt, these finite systems exhibit remarkable approximations.
We can compute $\gamma_n^{(P)}$ for $P=10, 100, 1000$ and compare them to the actual Riemann zeros.
