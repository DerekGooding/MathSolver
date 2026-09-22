# Entire-Function Zero Stability

What does Hurwitz/Rouche actually guarantee for $f_n \to f$?

Hurwitz's theorem states that if a sequence of analytic functions $\{f_n\}$ converges uniformly on compact subsets of a region $G$ to a function $f$ (which is not identically zero), then if $z_0$ is a zero of $f$ of multiplicity $m$, for sufficiently large $n$, $f_n$ has exactly $m$ zeros in a small neighborhood of $z_0$.

## The Obstruction

If $f_n = P_N$ (the finite Euler products), $f_n$ has NO zeros. But we know $f = \zeta$ has zeros in the critical strip. 
By Hurwitz's theorem, this implies that $f_n$ CANNOT converge uniformly to $\zeta(s)$ on any compact set containing a zero of $\zeta(s)$. 

## Failure Modes
Constructing failure modes involves looking at regions where uniform convergence fails.
If we force a sequence of entire functions $E_n \to \xi$ where $E_n$ has real zeros, the zeros of $E_n$ must "migrate" to the zeros of $\xi$. But if $E_n$ are constructed purely from finite Euler products without a functional equation, they simply don't have zeros, forcing the convergence to diverge in the critical strip.
