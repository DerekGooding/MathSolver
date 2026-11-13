# Cycle 4, item 10: the approximant error is linear in ε — an attempted explanation (refuted)

## Observation (cycle 3)
For the Connes Weil-form approximants, the first approximant zero has error $\approx 10^{3.7}\,\epsilon(x)$ for $x = 7..23$ (`weil_form_convergence_study.py`). This is linear in the smallest eigenvalue $\epsilon$. The obvious bound is only quadratic: under RH, $QW(\eta)=\epsilon=2\sum_{\gamma>0}\hat\eta(\gamma)^2$ gives only $|\hat\eta(\gamma_k)|\le\sqrt{\epsilon/2}$.

## Identity (proved; elementary)
Let $E_N$ be the even trigonometric space and $\eta\in E_N$ the unit minimal eigenvector with eigenvalue $\epsilon$. For every $g\in E_N$:
1. Rayleigh–Ritz gives $QW(\eta,g)=\epsilon\langle\eta,g\rangle$.
2. The bilinear explicit formula, for real even functions and with no assumption on the zeros, gives $QW(\eta,g)=\sum_\rho\hat\eta(\gamma_\rho)\hat g(\gamma_\rho)$.

With the zeros paired $\pm\gamma$:
$$2\sum_{\gamma>0}\hat\eta(\gamma)\hat g(\gamma)=\epsilon\langle\eta,g\rangle. \tag{I}$$
Taking $g=g_k$ with $\hat g_k(\gamma_j)=\delta_{jk}$ for $j\le K$ gives
$$\hat\eta(\gamma_k)=\tfrac\epsilon2\langle\eta,g_k\rangle-\sum_{j>K}\hat\eta(\gamma_j)\hat g_k(\gamma_j). \tag{II}$$
Status: PROVED-INFORMAL (two lines). It holds for the true zero multiset whatever it is.

## Hypothesis and test
**Hypothesis (fixed before running):** the main term $\tfrac\epsilon2\langle\eta,g_k\rangle$ dominates for small $k$, which would explain the linear law with constant $\langle\eta,g_k\rangle/2$.

**Result** (`weil_form_rate_identity.py`; $x=13$, $N=100$, $K=40$, 110 digits). Both sides of the comparison are computed exactly, with no zero sums:

| k | $\hat\eta(\gamma_k)$ | main term | ratio |
|---|---|---|---|
| 1 | $8.56\cdot10^{-58}$ | $-1.79\cdot10^{-94}$ | $2\cdot10^{-37}$ |
| 2 | $-2.97\cdot10^{-56}$ | $1.38\cdot10^{-94}$ | $5\cdot10^{-39}$ |
| 3 | $2.61\cdot10^{-55}$ | $-7.26\cdot10^{-95}$ | $3\cdot10^{-40}$ |

**REFUTED.** $\eta$ is almost exactly orthogonal to the interpolating functions $g_k$. So $\hat\eta(\gamma_k)$ is carried entirely by the high-zero remainder in (II), and the linear law remains unexplained.

**Process note.** A first version of the script also tried to check (I) and (II) numerically with zero sums truncated at 250 zeros. Those checks were **vacuous**: the truncation tails are about $10^{-32}$, far above the quantities involved. They passed only because their tolerance was the tail. They have been removed; the comparison above does not need them.

## What would be next (not pursued)
The remainder in (II) couples the low zeros to the zeros above the truncation's frequency range. An explanation of the linear law would have to quantify that coupling (a "leakage" estimate for the trigonometric truncation). This is a statement about a finite truncation, so it would not bear on RH.
