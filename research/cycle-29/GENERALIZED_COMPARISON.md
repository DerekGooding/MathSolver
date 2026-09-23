# GENERALIZED_COMPARISON.md: Riemann Kernel vs. Generalized Systems

## The Control Group
In previous cycles, we used Beurling generalized primes and Davenport-Heilbronn (DH) functions as countermodels. How do they compare to the exact Riemann theta kernel?

## 1. Davenport-Heilbronn Functions
DH functions satisfy a functional equation similar to the Riemann zeta function, but they are linear combinations of Dirichlet L-functions. 
- **Theta structure:** They possess a functional equation derived from theta functions with characters, but they do NOT have a single pole at $s=1$. 
- **Hamburger's Theorem (Cycle 26/27):** DH functions violate the Hamburger package (they are not ordinary Dirichlet series with a single pole and residue 1). 
- **Consequence:** They do not produce the exact kernel $\Phi(u)$. Their heat-flow kernels contain multiple competing theta terms that break the exact symmetry and positivity required for $\Lambda \le 1/2$. Their $\Lambda$ values can be $+\infty$ (i.e., they may never become real-rooted under forward heat flow).

## 2. Beurling Generalized Primes
A generic Beurling prime system produces an Euler product, but it does NOT satisfy a functional equation unless constructed very specifically.
- **Theta structure:** Without a functional equation, there is no theta function, no $\Phi(u)$, and no de Bruijn-Newman framework.
- If we construct a Beurling system that *does* satisfy the exact Hamburger package, Hamburger's theorem dictates it *is* the ordinary integer system.

## The Unique Rigidity of $n^2$
The exact sequence $1^2, 2^2, 3^2, \ldots$ inside $\Phi(u)$ is entirely unique to the ordinary integers (via Hamburger's theorem). 

**What does this sequence provide that generalized systems lack?**
1. **The Spectral Gap:** The difference between $1^2 = 1$ and $2^2 = 4$ creates an exponential gap in the summation of $\Phi(u)$. 
2. **Asymptotic Control:** Because $e^{-4\pi e^{4u}} \ll e^{-\pi e^{4u}}$, the $n=1$ term massively dominates the $n \ge 2$ terms for large $|y|$. 

This spectral gap is the **exact engine** of the Polymath 15 bound ($\Lambda \le 0.22$). It allows the analytic bounds in Region 1 (the outer $y$-region) to succeed. A generalized system without this precise gap would not achieve the same threshold.

## The Boundary of this Rigidity
While the $n^2$ sequence separates the Riemann kernel from generalized systems and provides the $\Lambda \le 0.22$ bound, it only operates asymptotically. The gap between $n=1$ and $n=2$ controls the tails of the integral. 

It does **not** control the inner region. The inner region depends on the bulk evaluation of the integral, where many terms of the sequence interact. This interaction dictates the exact location of the zeros, and the $n^2$ sequence's asymptotic rigidity does not translate into local zero control at $t=0$.

**Verdict:** The exact arithmetic structure separates Riemann from generalized systems and yields the sub-$0.5$ upper bound. However, it fails to close the gap to $t=0$ because asymptotic dominance cannot resolve global zero locations.
