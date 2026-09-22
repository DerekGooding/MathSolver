# Connection to Li's Criterion

## 1. Li's Criterion Overview
Li (1997) proved that the Riemann Hypothesis is true if and only if $\lambda_n > 0$ for all $n \in \mathbb{N}$, where
$\lambda_n = \sum_{\rho} \left[ 1 - \left(1 - \frac{1}{\rho}\right)^n \right]$
and the sum is over the non-trivial zeros $\rho$ of the Riemann zeta function.

Li's sequence $\lambda_n$ can be expressed via the Weil explicit formula evaluated on specific test functions. Bombieri and Lagarias showed that $\lambda_n$ arises precisely when applying the Weil explicit formula to the basis functions $g_n(x)$ after an appropriate change of variables mapping the strip to the unit disk.

## 2. The Fejér-Li Connection
In Cycle 4, the Fejér-kernel based quantity $A_L(T)$ was considered. If $A_L(T)$ evaluates the explicit formula for $f_L(x)$, we can substitute the Laguerre expansion $f_L(x) = \sum_{n=0}^\infty c_n(L) g_n(x)$.
By the linearity of the Weil functional $W[f]$, we have:
$A_L(T) = W[f_L] = \sum_{n=0}^\infty c_n(L) W[g_n]$
Since $W[g_n]$ is fundamentally related to $\lambda_n$ (in fact, it is a linear combination of $\lambda_k$ for $k \le n$), we can write:
$A_L(T) = \sum_{n=0}^\infty \tilde{c}_n(L) \lambda_n$

## 3. Exactness and Error Term
Does $A_L(T) = F(\lambda_1, \dots, \lambda_N)$ exactly for finite $N$?
**No.** Because the Laguerre expansion of the compactly supported Fejér test function requires infinitely many terms, $A_L(T)$ depends on the entire sequence $\{\lambda_n\}_{n=1}^\infty$.
For a truncation at $N$, the error term is:
$E_N(L) = \sum_{n=N+1}^\infty \tilde{c}_n(L) \lambda_n$
The decay rate of $\tilde{c}_n(L)$ as $n \to \infty$ depends on the smoothness of $f_L(x)$. Since $f_L(x)$ has a jump in its first derivative at $x=L$, $\tilde{c}_n(L)$ decays algebraically, not exponentially. Thus, $A_L(T)$ is only recovered in the limit as $N \to \infty$.

## 4. Spanning the Sufficient Function Class
Can the Fejér family span a sufficient function class to recover the complete Weil criterion via Laguerre polynomials?
**Yes.** The span of $\{f_L(x)\}_{L > 0}$ is dense in $L^1 \cap L^2$, which contains the test function space required for the Weil explicit formula (e.g., the space $\mathcal{W}$ of functions smooth enough and decaying sufficiently fast). Therefore, knowing $W[f_L]$ for all $L > 0$ is equivalent to knowing the full spectrum of zeros, meaning it fully captures the Weil criterion.
