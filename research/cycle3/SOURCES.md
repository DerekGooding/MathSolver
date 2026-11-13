# Cycle 3, W0: sources for the Weil quadratic-form approximants

Read 2026-11-13 from the arXiv PDFs (text extracted locally). Everything the code in
`research/verification/weil_form_*.py` implements is taken from here.

## 1. Connes, *The Riemann Hypothesis: Past, Present and a Letter Through Time*, arXiv:2602.04022 (Feb 2026)

**Explicit formula (§4.1, eqs. (9)–(10)).** On $\mathbb R_+^*$ with $d^*x = dx/x$ and $\hat f(s) = \int_0^\infty f(x)x^{-is}d^*x$:
$$\hat f(\tfrac i2) - \sum_{\frac12+is\in Z}\hat f(s) + \hat f(-\tfrac i2) = \sum_v W_v(f),$$
$$W_p(f) = (\log p)\sum_{m\ge1}p^{-m/2}\big(f(p^m)+f(p^{-m})\big),$$
$$W_{\mathbb R}(f) = (\log4\pi+\gamma)f(1) + \int_1^\infty\big(f(x)+f(x^{-1})-2x^{-1/2}f(1)\big)\frac{x^{1/2}}{x-x^{-1}}\,d^*x.$$
Weil: RH $\iff \sum_v W_v(g*g^*)\le0$ for all $g\in C_c^\infty(\mathbb R_+^*)$ with $\hat g(\pm i/2)=0$, where $g^*(x)=\bar g(x^{-1})$. Only primes $p<$ the support bound enter.

**The Letter.** Test functions vanish outside $[1,x]$ with $x=13$, so the prime powers used are 2, 3, 4, 5, 7, 8, 9, 11, 13. One minimises $Q(\varphi)$ subject to $\int\varphi^2\,du/u=1$, with minimiser $\eta$, and takes the Mellin transform. Its zeros lie on the critical line (by Connes–van Suijlekom, under the hypothesis that the minimum is simple and even). The published table bounds $|\text{approximant}-\gamma_k|$ for $k=1..50$: $2.60\cdot10^{-55}$ at $k=1$, $4.80\cdot10^{-52}$ at $k=2$, …, $\sim10^{-3}$ at $k=50$. Footnote 14 says the computation uses a trigonometric truncation at $N=100$.

**What is missing (stated by the author).** "What we do not know is that, when we increase the upper limit … the corresponding set of zeros will converge towards the zeros of zeta." If the minimisers $\eta_x$ converge so that their transforms converge to $\Xi$ uniformly on compacta, Hurwitz gives RH.

**§6.4.** $QW_\lambda$ is the restriction of the Weil quadratic form to test functions supported in $[\lambda^{-1},\lambda]$. Its positivity for all $\lambda$ is equivalent to RH, and it is proved for small $\lambda$ (Yoshida; Connes–Consani 2021). There is a canonical self-adjoint operator $A_\lambda$ with compact resolvent and $QW_\lambda(f,f)=\langle A_\lambda f|f\rangle$. The smallest eigenvalue $\epsilon(\lambda)$, computed numerically in [25], tends to 0 exponentially in $\mu=\lambda^2$. It tracks $1-\chi_2(\lambda)$ of the prolate functions, which decays like $\exp(-4\pi e^{L}+\dots)$ with $L=2\log\lambda$, i.e. double-exponentially in $L$.

**§6.4–6.5.** The prolate guess $k_\lambda = E(h_\lambda)$ ($h_\lambda$ a combination of the prolate functions $h_{0,\lambda}, h_{4,\lambda}$ with vanishing integral) approximates the minimal eigenvector. Fact 6.4: $\hat k_\lambda\to\Xi$ uniformly on closed substrips of $|\Im z|<\frac12$, with error $c\lambda^{-1/2-\alpha}(1-2\alpha)^{-1}$ on $\Im z=\alpha$.

**§6.6, the remaining steps (verbatim in substance).**
1. Show the smallest eigenvalue of $QW_\lambda$ is simple with even eigenvector. The analogue is known for the prolate operator.
2. Show $k_\lambda$ is a sufficiently good approximation of $\theta_x$ (the recentred minimiser), $\lambda=\sqrt x$.

**Who else is on it.** [31] Connes–Consani–Moscovici, *Riemann Zeros via Weil Forms: From Prolate Functions to Cohomology*, is listed as *in preparation*. The authors are actively working on exactly the convergence step.

## 2. Connes–van Suijlekom, *Quadratic forms, real zeros and echoes of the spectral action*, arXiv:2511.23257 (Commun. Math. Phys. 406 (2025) 312)

- **Setup (§4).** $D$ is a real distribution on $[0,L]$, $\tilde D$ its even extension, and $\langle f|g\rangle_Q=\tilde D(f^**g)$ on $L^2[0,L]$ with basis $U_n(x)=L^{-1/2}e^{2\pi inx/L}$. Adding a multiple of $\delta_0$ shifts the form by a multiple of the identity.
- **Theorem 6.1.** If $Q$ defines a lower-bounded essentially self-adjoint operator whose spectral minimum is a simple, isolated eigenvalue with eigenfunction $\xi$ even under $x\mapsto L-x$, then all zeros of $\hat\xi$ are real. The finite version (Thm 5.6) holds for the truncations $Q_N$. The proof of Thm 6.1 shows that the truncated minimal eigenvectors $\xi_N\to\xi$ in norm.

## 3. How the repository implements it (`weil_form_approximants.py`)

Log coordinates $t=\log u$, support $[-L/2,L/2]$ with $L=\log x$, $F=g*\tilde g$. Then
$$QW(g)=\hat F(\tfrac i2)+\hat F(-\tfrac i2)-\sum_vW_v(F)=\sum_\gamma|\hat g(\gamma)|^2,$$
which is positive under RH. The even trigonometric basis is $c_0=L^{-1/2}$, $c_j=(2/L)^{1/2}\cos(2\pi jt/L)$. The matrix entries reduce exactly to $\sin(\omega_a u)$ and $(L-u)\cos(\omega_a u)$ terms, plus $2N+1$ archimedean quadratures and the prime powers $\le x$.

**Sign and normalisation check.** For $g=\cos^2(\pi t/L)$, $x=13$, the prime side gives $5.30471841\cdot10^{-6}$ and the sum over the first 400 zeta zeros gives $5.30471837\cdot10^{-6}$; the difference is within the tail of the truncated zero sum.

**Pitfall recorded.** Omitting the pole terms gives an eigenvalue $\approx-5.85$ whose eigenvector does not approximate the zeros (first "zero" at 14.61). With the poles included, the smallest eigenvalue is $\approx1.6\cdot10^{-39}$ ($N=20$), and the first zero agrees to $2.3\cdot10^{-35}$.
