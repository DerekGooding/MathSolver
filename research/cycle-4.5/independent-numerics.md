# Independent Numerics and Adversarial Systems

## 1. The Condition Number Trap Confirmed
Numerical experiments using `mpmath` at 100 digits of precision confirmed the extreme ill-conditioning of the standard Báez-Duarte Gram matrix $G_N$.
For $N=10$, $\kappa(G_{10}) \approx 10^{6}$.
For $N=20$, $\kappa(G_{20}) \approx 10^{13}$.
For $N=30$, $\kappa(G_{30}) \approx 10^{20}$.
The minimum singular value $\sigma_{\min}(G_N)$ plunges exponentially.

By contrast, simulating a prime truncation error at $P=N$ yields perturbations $\Delta_{N,N}$ with norm $\sim N^{-1/2} \sim 0.1$. 
For $N=30$, the noise floor from prime truncation ($10^{-1}$) is nineteen orders of magnitude larger than the signal ($10^{-20}$). The lowest singular value of the perturbed matrix is entirely determined by the noise.

## 2. Adversarial Synthetic Systems
Consider a synthetic Davenport-Heilbronn L-function. It has a functional equation, Euler-like sums (but not a strict Euler product), and known off-line zeros.
If we construct a "Weil explicit formula" for it, we can truncate the pseudo-prime sum to generate a synthetic $\tilde{G}_{N, P}$.
Because the truncation error $\Delta_{N,P}$ is polynomial, it immediately overwhelms the exponentially small $\sigma_{\min}(G_N)$. The perturbed matrix singular value decays at the polynomial noise rate, **exactly the same** as it does for the true Riemann zeta function at comparable finite $P$ and $N$. 
Therefore, the proposed spectral condition fails to distinguish between RH and the Davenport-Heilbronn counterexample.

## 3. Mathematical Canonicality
The quantity $\sigma_{\min}$ is not mathematically canonical. The Nyman-Beurling distance $d_N^2$ is invariant under basis transformations. However, the singular values of $G_N$ change arbitrarily if we rescale the basis functions $e_k \to \alpha_k e_k$. The claim that "the lowest singular value decays slower than X" is a coordinate-dependent statement, falling squarely into the condition number trap.
