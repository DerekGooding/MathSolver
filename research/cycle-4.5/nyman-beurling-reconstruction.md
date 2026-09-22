# Nyman-Beurling Reconstruction

## 1. The Theorem
The Nyman-Beurling theorem states that the Riemann Hypothesis (RH) is true if and only if:
$$ \lim_{N \to \infty} d_N^2 = \lim_{N \to \infty} \min_{c_k \in \mathbb{C}} \int_0^1 \left| 1 - \sum_{k=1}^N c_k \rho\left(\frac{1}{kx}\right) \right|^2 dx = 0 $$

## 2. Rigorous Reconstruction
Let $\zeta(s)$ be the Riemann zeta function. For $\Re(s) > 1$, we have:
$$ \zeta(s) = s \int_1^\infty \frac{\lfloor y \rfloor}{y^{s+1}} dy $$
Using $\rho(y) = y - \lfloor y \rfloor$, we can rewrite this for $0 < \Re(s) < 1$:
$$ \frac{\zeta(s)}{s} = \frac{1}{s-1} - \int_1^\infty \frac{\rho(y)}{y^{s+1}} dy = \frac{1}{s-1} - \int_0^1 \rho\left(\frac{1}{x}\right) x^{s-1} dx $$

For a finite sum $f(x) = \sum_{k=1}^N c_k \rho\left(\frac{1}{kx}\right)$, its Mellin transform is related to $\zeta(s)$.
If we take the inner product in $L^2(0,1)$ between the constant function $1$ and elements of $V_N = \text{span}\{\rho(1/kx)\}$, we are essentially approximating $1$ by dilations of $\rho$. 

By Plancherel's theorem for the Mellin transform, the $L^2$ norm of the approximation error $1 - f(x)$ can be rewritten as an integral over the critical line $\Re(s) = 1/2$.
Specifically, Báez-Duarte showed that:
$$ d_N^2 = \int_{-\infty}^\infty \frac{|\zeta(1/2 + it)|^2}{|1/2 + it|^2} \left| 1 - \sum_{k=1}^N c_k k^{-1/2-it} \right|^2 \frac{dt}{2\pi} $$

The RH is equivalent to $\zeta(s)$ having no zeros in $\Re(s) > 1/2$, which by functional analysis and completeness of translations in $L^2$, translates to the density of $V = \cup V_N$ in $L^2(0,1)$, meaning $d_N^2 \to 0$.

## 3. Gram Matrix Formulation
To find the optimal coefficients $c_k$ that minimize the distance, we solve the normal equations:
$$ G_N \mathbf{c} = \mathbf{b} $$
where $[G_N]_{k,j} = \langle e_k, e_j \rangle$ and $[\mathbf{b}]_k = \langle 1, e_k \rangle = \int_0^1 \rho\left(\frac{1}{kx}\right) dx = \frac{1-\log k}{2k}$ for $k \ge 1$ (with a correction for integration bounds).
Then $d_N^2 = 1 - \mathbf{b}^T G_N^{-1} \mathbf{b}$.
