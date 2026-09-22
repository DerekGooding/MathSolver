# Finite Euler Products

Finite Euler products represent the product over the first $N$ primes:
$P_N(s) = \prod_{p \le N} (1 - p^{-s})^{-1}$.

## Convergence Behavior

In the half-plane $\Re(s) > 1$, the sequence $P_N(s)$ converges uniformly to the Riemann zeta function $\zeta(s)$ as $N \to \infty$. This guarantees that $P_N(s)$ has no zeros in this region, matching the non-vanishing of $\zeta(s)$.

## Issues and Analytic Continuation

The primary issue with finite Euler products is that $P_N(s)$ is a finite product of non-zero terms (except for poles at $p^s = 1$). Therefore, $P_N(s)$ has NO zeros anywhere in the complex plane. 

When we try to study the zeros of $\zeta(s)$ in the critical strip $0 < \Re(s) < 1$ by approximating with $P_N(s)$, we hit a fundamental obstruction: a sequence of zero-free functions cannot uniformly approximate a function with zeros unless the limit function is identically zero. This tells us that the convergence of $P_N(s)$ to $\zeta(s)$ must completely break down before or at the line $\Re(s) = 1$. The analytic continuation of $\zeta(s)$ into the critical strip cannot be captured by the direct limit of $P_N(s)$.
