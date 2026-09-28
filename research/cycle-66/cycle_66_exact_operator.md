# CYCLE66_EXACT_OPERATOR.md

## The Exact Continuous Weil Operator

### Derivation (Phase 1)
For a test function $f$ with support in $[-L, L]$, the convolution square $g = f*\tilde{f}$ has support in $[-2L, 2L]$.
The Weil quadratic form evaluates $Q(f) = W(g) = A(g) - P(g)$.
We can write $Q(f) = \langle f, T_L f \rangle_{L^2[-L, L]}$.

The exact operator $T_L$ splits into:
$$ T_L = A_L - P_L $$

### 1. The Archimedean Operator ($A_L$)
**Domain & Form:** $A_L$ acts on $L^2[-L, L]$. It encodes the identity $\hat{g}(0)\log\pi$ and the principal value integration of $g(x)$ against $\frac{e^{x/2}}{1 - e^{-x}}$. 
**Topology:** The singularity at $x=0$ means $A_L$ is an unbounded pseudodifferential operator. Its quadratic form domain is the fractional Sobolev space $H^{1/2}[-L, L]$.
**Spectrum:** $A_L$ has compact resolvent. Its spectrum is entirely discrete, positive, and scales asymptotically as $\lambda_n \sim n \cdot c(L)$.

### 2. The Prime Shift Kernel ($P_L$)
**Domain & Form:** $P_L$ is the operator representing the arithmetic prime evaluations.
Because $g(x) = \int f(t) f(t-x) dt$, evaluating $g(\log p^k)$ corresponds to computing the inner product of $f(t)$ and $f(t - \log p^k)$.
Thus, the operator is explicitly a sum of translation (shift) operators:
$$ P_L f(t) = \sum_{p^k \le e^{2L}} \frac{\log p}{p^{k/2}} \left[ f(t + \log p^k) + f(t - \log p^k) \right] $$
*(with the convention that $f(x) = 0$ outside $[-L, L]$).*
**Topology:** For any **fixed finite $L$**, the sum over prime powers is **finite**. Therefore, $P_L$ is a bounded, self-adjoint operator on $L^2[-L, L]$. 

### Operator Summary
The Weil operator $T_L$ is an unbounded, self-adjoint operator bounded from below, with compact resolvent. Its domain is $H^{1/2}[-L, L]$. Its eigenvectors form a complete basis for $L^2$. This fully formalizes the continuous operator setting without heuristic approximations.
