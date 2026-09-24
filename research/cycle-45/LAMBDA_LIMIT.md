# LAMBDA_LIMIT.md

## Phase 6: The $\lambda \to \infty$ Limit

Having established the well-posed limit $\Xi_\lambda(z)$ as $N \to \infty$ for fixed $\lambda$, we now study the limit as the prime cutoff $\lambda \to \infty$.

### The True Positivity Barrier
The sequence of functions $\Xi_\lambda(z)$ are all strictly real-rooted. By Hurwitz's Theorem, if $\Xi_\lambda(z)$ converges locally uniformly to a non-zero limit function $F(z)$, then $F(z)$ must also be strictly real-rooted.
The target is to prove that $F(z) = \Xi(z)$, which would prove RH.

What dictates the limit $F(z)$?
$F(z)$ is the Fourier transform of the ground state $\xi_\infty^{(\lambda)}$ as the interval length $L \to \infty$.
If RH is true, global Weil positivity holds. The global minimum of the unshifted Weil form is exactly 0, achieved by the "delta" scaling distribution, and its Fourier transform is exactly $\Xi(z)$.
If RH is false, global Weil positivity fails. The Weil form possesses a negative infimum $\varepsilon_{\text{global}} < 0$. 
As $\lambda \to \infty$, the interval expands, and the truncated minimum $\varepsilon_\infty(\lambda)$ drops to this negative value. The ground state $\xi_\infty^{(\lambda)}$ concentrates on the negative eigenfunction. 
The Fourier transform of this negative eigenfunction will be the limit $F(z)$.
Because the sequence of shifted determinants was forced to be real-rooted by subtracting $\varepsilon_\infty(\lambda)$, $F(z)$ will have strictly real roots. But $F(z)$ will **not** be $\Xi(z)$.

**Verdict:** The $\lambda \to \infty$ limit is where the structural trap springs. The real-rooted approximants simply veer away from the Riemann $\Xi$ function if RH is false. The missing convergence theorem "$\Xi_\lambda(z) \to \Xi(z)$" is absolutely and completely equivalent to global Weil positivity.
