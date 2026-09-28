# CYCLE69_OPERATOR_DEFINITION.md

## Exact Definition of the Compressed Prime-Shift Operator

### 1. The Operator
The Weil quadratic prime penalty is formally equivalent to the maximum eigenvalue of the compressed prime-shift operator on $L^2([-L, L])$.
The exact operator $T_{X,L}: L^2[-L, L] \to L^2[-L, L]$ is defined as:
$$ T_{X,L} = \sum_{p^k \le X} \frac{\log p}{p^{k/2}} \Pi_L \left( S_{\log p^k} + S_{-\log p^k} \right) \Pi_L $$
where:
- $X = e^{2L}$ is the arithmetic cutoff defined by the explicit formula normalization.
- $S_a$ is the unitary translation operator: $(S_a f)(x) = f(x + a)$.
- $\Pi_L$ is the orthogonal projection onto $L^2[-L, L]$, acting as multiplication by the indicator function $\chi_{[-L, L]}$.

### 2. Properties
1. **Self-Adjointness:** Since $(S_a)^* = S_{-a}$ and $\Pi_L^* = \Pi_L$, each term $\Pi_L (S_a + S_{-a}) \Pi_L$ is manifestly self-adjoint. The finite sum $T_{X,L}$ is therefore self-adjoint.
2. **Boundedness:** For any finite $X$, the sum is finite, and $\|S_a\| = 1$. The operator norm is trivially bounded by $\sum \frac{2\log p}{p^{k/2}} = \|P_X\|_\infty$.
3. **Compactness:** While $S_a$ is not compact on $L^2(\mathbb{R})$, the compressed shift operator $\Pi_L S_a \Pi_L$ on $L^2[-L, L]$ can be represented as an integral operator with a distributional kernel. However, since the shifts are discrete and finite in number, $T_{X,L}$ is not a generic compact integral operator—it retains the structure of a finite difference operator with Dirichlet boundary conditions.
4. **Spectral Equivalence:** By the Rayleigh-Ritz theorem, the supremum of the quadratic form $\eta_X(L) = \sup_{\|f\|_2=1} \langle f, T_{X,L} f \rangle$ is exactly the maximum eigenvalue $\lambda_{\max}(T_{X,L})$.

### 3. Basis-Independent Formulation
The mathematical target is to determine the asymptotic scaling of:
$$ \eta_{e^{2L}}(L) = \lambda_{\max}(T_{e^{2L}, L}) $$
without relying on any specific trial function or finite basis truncation.
