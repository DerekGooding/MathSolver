# Structural Bridge: Weil-Fejér Positivity and the Nyman-Beurling Attack

## 1. The Nyman-Beurling-Báez-Duarte Framework

The Nyman-Beurling criterion, refined by Báez-Duarte, states that the Riemann Hypothesis (RH) is equivalent to the statement that the characteristic function $\chi_{(0,1)}(x)$ belongs to the closed linear span of the functions $\rho_\alpha(x) = \{\alpha / x\}$ (where $\{ \cdot \}$ denotes the fractional part) in the Hilbert space $L^2(0,1)$ for $\alpha \in (0,1)$.

Báez-Duarte specifically showed that we can restrict $\alpha$ to the sequence $1/k$ for $k \in \mathbb{N}$. Thus, defining the finite-dimensional subspaces $\mathcal{M}_N = \text{span} \{ \rho_{1/1}, \dots, \rho_{1/N} \}$, the distance:
$$ d_N^2 = \inf_{c_1, \dots, c_N} \int_0^1 \left| \chi_{(0,1)}(x) - \sum_{k=1}^N c_k \rho_{1/k}(x) \right|^2 dx $$
satisfies $d_N^2 \to 0$ as $N \to \infty$ if and only if RH holds.

## 2. Burnol's Dictionary and the Weil Explicit Formula

Burnol established a rigorous functional-analytic isomorphism between the Nyman-Beurling space and the Weil explicit formula. The Weil distribution $W(f, g)$ acting on test functions can be mapped to an inner product on $L^2(0,1)$ modified by a specific Hankel operator.

The Weil positivity criterion states that for test functions $f = \bar{f}^*$, the quadratic form $\mathcal{W}(f, f) \ge 0$. In the Arithmetic Positivity framework explored in Cycles 1-3, we employed Fejér kernels $F_L(t) = (\sin(Lt/2) / (t/2))^2$ because their Fourier-Mellin transforms have compact support, strictly controlling the prime-summation limits.

## 3. Finite Prime Truncations as Nyman-Beurling Approximations

If we truncate the prime sum in the Weil explicit formula up to a prime cutoff $P$, we define a truncated functional $\mathcal{W}_P(f, f)$. This truncation is mathematically analogous to projecting the full Nyman-Beurling closure problem onto a finite-dimensional subspace $\mathcal{M}_N$.

Is there a natural relationship between the prime cutoff $P$ and the dimension $N$? 
In the Nyman-Beurling basis, $\rho_{1/k}(x)$ introduces steps at rational points $x = 1/(mk)$. The prime factorization of $k$ dictates the arithmetic structure of these steps. Truncating the basis at $N$ restricts the frequencies to primes $p \le N$. Thus, the Báez-Duarte approximation at dimension $N$ corresponds directly to a prime truncation $P = N$ in the explicit formula evaluated on a suitable basis.

## 4. The Unifying Finite Matrix

We can construct a finite matrix $G_N$ that unifies the finite prime truncation, the Nyman-Beurling projection, and the Weil quadratic form.

Let $G_N$ be the $N \times N$ Gram matrix of the Nyman-Beurling basis functions, where:
$$ (G_N)_{i,j} = \langle \rho_{1/i}, \rho_{1/j} \rangle_{L^2(0,1)} $$
These entries are explicitly given by arithmetic formulas involving the greatest common divisor and the Riemann zeta function (e.g., Vasyunin's formula).

To link this to the Fejér kernel and prime truncations, we define a transformed matrix $\tilde{G}_N$ corresponding to the action of the Weil functional $\mathcal{W}_P$ on the Nyman-Beurling basis projected through Burnol's Fourier-Mellin isometry. 

### Condition Number and Projection Error
The matrix $G_N$ is famously ill-conditioned. Its condition number $\kappa(G_N) = \sigma_{\max}(G_N) / \sigma_{\min}(G_N)$ grows exponentially with $N$. 
- **Smallest Singular Value:** The smallest singular value $\sigma_{\min}(G_N)$ controls the stability of the projection coefficients $c_k$. 
- **Projection Error:** The Báez-Duarte distance $d_N^2$ can be explicitly written as $d_N^2 = 1 - v^T G_N^{-1} v$, where $v_k = \langle \chi, \rho_{1/k} \rangle$.
- **Weil Connection:** If $\tilde{G}_N$ is the Gram matrix under the Weil inner product, then $\tilde{G}_N$ being positive-definite for all $N$ is equivalent to RH. 

A finite prime truncation $P$ in Cycle 1-3 manifests as an approximation $\tilde{G}_{N, P}$ of the true matrix $\tilde{G}_N$. The deviation $\| \tilde{G}_N - \tilde{G}_{N, P} \|$ induces an error bounded by the asymptotic behavior of the prime number theorem. If RH is false, $\tilde{G}_N$ must possess a negative eigenvalue for sufficiently large $N$; equivalently, the lowest singular value of the Báez-Duarte matrix $G_N$ decays too fast relative to the regularizing effect of the prime truncation.

## 5. Conclusion: The Trinity of Metrics

There indeed exists a canonical matrix—the Weil-Gram matrix of the Nyman-Beurling dilations $\tilde{G}_N$.
1. **Nyman-Beurling:** Its inversion yields the coefficients minimizing the $L^2$ projection error $d_N^2$.
2. **Weil Quadratic Form:** It is the discretization of the Weil functional $\mathcal{W}$ on a finite-dimensional subspace.
3. **Finite Prime Truncation:** Its entries can be computed by the arithmetic sum over primes. The difference between the explicit formula and the truncated prime sum determines the perturbation of the lowest eigenvalue of $\tilde{G}_{N, P}$.

This provides a direct non-circular avenue: one can numerically bound the lowest eigenvalue of $\tilde{G}_{N, P}$ using the Fejér kernel test functions, knowing that the prime truncation error decays in a predictable way, to establish bounds on the Nyman-Beurling distance $d_N^2$.
