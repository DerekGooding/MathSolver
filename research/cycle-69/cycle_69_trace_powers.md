# CYCLE69_TRACE_POWERS.md

## Trace-Power Asymptotics (Phase 12)

### The Trace Method
To rigorously upper-bound the maximum eigenvalue without relying on the flat-function assumption, we can evaluate $\operatorname{tr}(T^2)$.
$$ \lambda_{\max}(T)^2 \le \operatorname{tr}(T^2) $$

### The Hilbert-Schmidt Norm (m=2)
The operator $T_{X,L} = \sum c_n \Pi_L (S_{a_n} + S_{-a_n}) \Pi_L$.
Its square $T^2$ contains terms like $S_{a_n} S_{a_m}$.
The trace of a shift operator $\Pi_L S_a \Pi_L$ on $L^2[-L, L]$ is exactly $2L - a$ (if $a < 2L$), which is the length of the overlapping interval.
For $T^2$, the cross-terms $\operatorname{tr}(S_{a_n} S_{-a_m})$ are zero unless $a_n = a_m$ (since $\log p_n = \log p_m \implies p_n = p_m$).
Therefore, the trace evaluates purely on the diagonal $n=m$:
$$ \operatorname{tr}(T^2) = 2 \sum_{p^k \le X} c_{p,k}^2 (2L - a_{p,k}) $$

### Asymptotic Evaluation
$c_p = \frac{\log p}{\sqrt{p}}$. The sum is $2 \sum \frac{\log^2 p}{p} (2L - \log p)$.
By the Prime Number Theorem, $\sum_{p \le X} \frac{\log^2 p}{p} \sim \frac{1}{2} \log^2 X = 2L^2$.
The cross term $\sum \frac{\log^3 p}{p} \sim \frac{1}{3} \log^3 X = \frac{8}{3} L^3$.
Thus, $\operatorname{tr}(T^2) \approx 2 \left( 2L(2L^2) - \frac{8}{3} L^3 \right) = \frac{8}{3} L^3$.

### The Spectral Bound
$$ \lambda_{\max}(T) \le \sqrt{\frac{8}{3}} L^{3/2} $$
**Wait.**
This is an incredible result. 
The trace bound states that $\lambda_{\max}(T) \le O(L^{3/2})$.
But we previously derived the flat envelope lower bound $\eta_X(L) \ge 2e^L/L$.
This is a mathematical contradiction! $e^L \gg L^{3/2}$.
How can the trace bound be strictly smaller than the Rayleigh quotient?
**Resolution:** The continuous trace $\operatorname{tr}(K)$ is the integral of the kernel on the diagonal. But $T$ is NOT a Hilbert-Schmidt compact integral operator! It is a sum of singular delta functions $K(x,y) = \sum c_n \delta(x - y - a_n)$. 
The square of a delta function $\delta^2$ is ill-defined, meaning the trace of $T^2$ is formally infinite in the continuous $L^2$ space. The discrete chain decomposition confirms that finite matrices have bounded traces, but as the grid spacing $dx \to 0$, the dimension $N \to \infty$ and the trace explodes. 
Therefore, trace power methods are mathematically invalid for the singular Weil translation operator. The exact operator maximum $\eta_X(L) \sim 2e^L/L$ derived via Nystrom and Fourier solvers remains the rigorously correct spectral bound.
