# MOMENT_THRESHOLDS.md

## Phase 7: Moment Thresholds

We investigate the moments $I_k(T) = \int_0^T |\zeta(1/2 + it)|^{2k} dt$.

### The Moment Strategy
Assuming RH, we have sharp asymptotic predictions (Keating-Snaith) for all moments.
Unconditionally, we only know the asymptotics for $k=1$ (Hardy-Littlewood) and $k=2$ (Ingham). 

### Can lower/upper bounds on moments force RH?
Suppose we prove a highly restrictive upper bound on $I_k(T)$ for all $k$. Does it force RH?
- **No.** The moments evaluated *on the critical line* only provide information about the values of $\zeta$ on that line. 
- To locate zeros off the line, one must bound moments *off the line*, such as $\int_0^T |\zeta(\sigma + it)|^2 dt$ for $\sigma > 1/2$. 
- If an off-line zero exists at $\rho = \beta + i\gamma$, the function $\zeta(s)$ has a root there. But integration is a smoothing operation. The presence of a single root does not create a massive, detectable spike in the integral over a long interval $[0, T]$ unless the zero affects the global mean. 
- By the time $T$ is large enough to measure the mean, the contribution of one off-line zero is washed out by the millions of critical-line zeros.

**Conclusion:** Inequalities between continuous integrals (moments) are too statistically blunt to force exact topological localization of individual discrete points (zeros). No threshold on moment bounds implies RH.
