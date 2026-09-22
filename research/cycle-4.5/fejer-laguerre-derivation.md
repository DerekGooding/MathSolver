# Fejér-Kernel Expansion in the Bombieri-Lagarias Laguerre Basis

## 1. The Bombieri-Lagarias Laguerre Basis
In their arithmetic reformulation of the Weil explicit formula, Bombieri and Lagarias (1999) introduced a specific function space. The fundamental basis for this space is constructed from the Laguerre polynomials $L_n(x)$, typically defined via:
$g_n(x) = L_n(x) e^{-x/2}$ for $x \in (0, \infty)$, where $L_n(x) = \sum_{j=0}^n \binom{n}{j} \frac{(-x)^j}{j!}$.
The functions $g_n(x)$ form a complete orthogonal basis for $L^2(0, \infty)$.

## 2. The Fejér-Kernel Test Functions
A standard Fejér-like kernel used in zero-free region studies is $F_L(x) = \left( \frac{\sin(Lx/2)}{x/2} \right)^2$.
When applying the Weil criterion, we map the multiplicative group $\mathbb{R}_+^\times$ to the additive group $\mathbb{R}$ via $x = e^u$. The associated test functions $f_L(u)$ on $\mathbb{R}$ correspond to the Fourier transform of the Fejér kernel. Specifically, $f_L(u) = (L - |u|)^+$ for $|u| \le L$.
Restricted to $\mathbb{R}_+$, this is $f_L(u) = (L - u)$ for $0 \le u \le L$.

## 3. Expansion Coefficients
We project $f_L(x)$ onto the basis $\{g_n(x)\}_{n=0}^\infty$:
$f_L(x) = \sum_{n=0}^\infty c_n(L) g_n(x)$
The coefficients $c_n(L)$ are given by the inner product in $L^2(0, \infty)$:
$c_n(L) = \langle f_L, g_n \rangle = \int_0^L (L - x) L_n(x) e^{-x/2} \, dx$

Using the generating function or recurrence relations for Laguerre polynomials, one can integrate this exactly. For example, using the integral of $L_n(x) e^{-x/2}$, we find that $c_n(L)$ is a finite combination of Laguerre polynomials evaluated at $L$.

## 4. Mode of Convergence
- **$L^2$-convergence**: Since $f_L(x) \in L^2(0, \infty)$ and $g_n$ is a complete orthogonal basis, the series converges unconditionally in $L^2$-norm.
- **Pointwise and Uniform convergence**: Because $f_L(x)$ is continuous and piecewise smooth on $[0, L]$ and zero outside, classical results on Laguerre expansions guarantee pointwise convergence almost everywhere, and uniform convergence on compact subsets of $(0, \infty)$.
- **Distributional convergence**: The $L^2$-convergence implies convergence in the sense of tempered distributions $\mathcal{S}'(0, \infty)$.

The expansion is **NOT exact** for finite $N$; it is an infinite series because $f_L(x)$ has compact support whereas $g_n(x)$ do not.
