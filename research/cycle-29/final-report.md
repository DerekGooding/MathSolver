# Final Report: Research Cycle 29

## Classification: QUANTITATIVE BARRIER IDENTIFIED (Outcome E)

---

## Answers to Mandatory Final Questions

**1. What is the verified current unconditional upper bound on $\Lambda$?**
$\Lambda \le 0.22$ (Polymath 15, 2021). Combined with Platt-Trudgian's RH verification up to $T = 3 \times 10^{12}$, this decreases to approximately $\Lambda \le 0.2$.

**2. What is the status of newer 2026 sub-0.2 claims?**
Claims such as $\Lambda \le 0.1965$ operate on the exact same Polymath machinery, merely using higher numerical $T$ values for the inner region and slightly sharper outer-tail tracking. They represent computational refinements rather than new analytic theorems.

**3. What exact inequalities produce the modern upper bounds?**
The bound $|H_t(x+iy)| \ge | \text{Leading Term}(t,x,y) | - | \text{Error}(t,x,y) | > 0$. For large $|y|$ or $|x|$, the leading term (derived from $n=1$) strictly dominates the error (derived from $n \ge 2$) due to the exponential decay provided by $e^{tu^2}\Phi(u)$.

**4. Which part of those inequalities depends specifically on the Riemann theta kernel?**
The exponential separation (spectral gap) between the $n=1$ term and the $n=2$ term. Generalized systems lack the specific $1^2 = 1$ vs $2^2 = 4$ separation required to make the error terms decay fast enough to offset the leading term at $t \le 0.22$.

**5. What information is supplied by the integer-square sequence $n^2$?**
It supplies (1) the modular functional equation, giving $\Xi$ its evenness, and (2) the exact $n^2$ scaling in $e^{-\pi n^2 e^{4u}}$, which dictates the asymptotic decay of $\Phi$ and enables the outer-region analytic bounds.

**6. Is there an unconditional LP-class property of the exact theta kernel?**
No. $\Phi(u)$ satisfies necessary local conditions (first-order Turán inequalities unconditionally), but global sufficient conditions (like being a Pólya Frequency function) are mathematically equivalent to RH.

**7. Is backward heat flow capable of transferring real-rootedness from $t>0$ to $t=0$?**
No. Backward heat flow ($e^{-t\partial_z^2}$) is an anti-diffusion operator that destroys the Laguerre-Pólya class for generic functions. Proving that $H_{0.22}$ survives backward heat flow to $t=0$ without developing complex zeros requires assuming $H_0 \in \mathcal{LP}$ to begin with.

**8. Can theta-specific positivity produce a new horizontal zero-localization theorem?**
No. The positivity of $\Phi(u)$ and its derivatives produces inequalities about the coefficients of $\Xi$ (which gives local structural information), but it cannot independently bridge the gap to global horizontal zero localization.

**9. What happens when the integer-square structure is perturbed?**
If $n^2 \to n^2 + \epsilon_n$, the functional equation breaks, the $1^2$ vs $2^2$ spectral gap shifts, and the exact balancing of terms in the outer-region asymptotic expansions is destroyed. $\Lambda$ would likely increase or become $+\infty$ (failing to ever become real-rooted).

**10. What property separates the Riemann kernel from generalized/synthetic kernels?**
Hamburger's Theorem guarantees that only the exact ordinary integer system yields a Dirichlet series with a single pole and the exact Riemann functional equation. Generalized kernels lack the $n^2$ spectral gap and thus fail the Polymath bounds.

**11. What exact inequality remains between the best known positive $t$ and $t=0$?**
The inner-region inequality: $|H_0(x+iy)| = |\Xi(x+iy)| > 0$ for all $|x| \le X_0, 0 < y \le y_0$. At $t>0$, the Gaussian suppression handles the tails, leaving a finite box to compute. At $t=0$, the Gaussian vanishes, and the "finite box" required for numerical verification expands to cover the entire critical strip.

**12. Is that inequality genuinely new, already known, or RH-equivalent?**
It is exactly RH. Bounding the inner region analytically at $t=0$ is identical to proving RH.

**13. Did the cycle produce a new theorem?**
No. It produced a rigorous mapping of the mathematical barrier preventing the theta-kernel machinery from reaching $t=0$.

**14. If not, what is the sharpest barrier discovered?**
The asymptotic spectral gap of $n^2$ perfectly controls the tails of the integral (yielding $\Lambda \le 0.2$), but the non-asymptotic "bulk" of the integral (the inner region) is wholly dependent on the actual zeros. As $t \to 0$, the asymptotically controlled region recedes to infinity, leaving the entire problem in the uncontrolled inner region. Asymptotics cannot solve a global zero location problem.

**15. What single mathematical question should Cycle 30 attack?**
We have exhausted analytic bounding of the heat flow, we have exhausted structural properties of $\Phi$, and we have exhausted generalized Euler products. If asymptotics and functional analysis fail, we must look at the *exact* primes.

**Cycle 30 Question:** Is there an "exact prime" rigidity theorem? Specifically, if one explicitly uses the finite, non-asymptotic identities of the smallest primes ($2, 3, 5, 7$), does their exact arithmetic configuration encode a horizontal zero constraint that asymptotic prime counting completely misses?
