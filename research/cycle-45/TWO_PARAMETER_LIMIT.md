# TWO_PARAMETER_LIMIT.md

## Phase 7: Two-Parameter Limit and N(λ) Scaling

The paper implies that taking $N, \lambda \to \infty$ together is the necessary step to reach RH.

### The Scaling Path
If one takes $N \to \infty$ too slowly relative to $\lambda \to \infty$, the finite dimensional space $E_N$ cannot resolve the increasingly sharp features of the ground state $\xi$.
Specifically, the explicit formula distribution has delta-function singularities at the prime powers $\log p^m$. 
To resolve a delta singularity on an interval of length $L = 2\log \lambda$, the Fourier dimension $N$ must grow significantly faster than the number of active prime powers.
Since the number of primes $p \le \lambda^2$ is $\pi(\lambda^2) \sim \frac{\lambda^2}{2 \log \lambda}$, the dimension $N(\lambda)$ must grow at least as fast as $\lambda^2 / \log \lambda$. 

### Independence of Path
Does taking a specific rapid path $N = N(\lambda) \gg \lambda^2$ help escape the circularity found in `LAMBDA_LIMIT.md`?
No. The exact same variational bound applies. If global Weil positivity is false, the true ground state is negative. A larger $N$ only allows the finite dimensional matrix $QW_\lambda^N$ to approximate this negative state *more accurately*. 
Thus, a highly refined finite approximation will confidently and stably converge to the *wrong* real-rooted function $F_{false}(z)$.

**Verdict:** Two-parameter limit scaling dictates how fast the numerical approximant converges, but it has zero impact on the target of the convergence. The target of convergence is decided entirely by global Weil positivity.
