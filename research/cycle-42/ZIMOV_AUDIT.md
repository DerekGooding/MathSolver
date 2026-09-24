# ZIMOV_AUDIT.md

## Phase 14: Combine with Zimov's Least-Counterexample Band

**Target:** Bruce Zimov (2025 preprint) "Least CA counterexample band".

### The Zimov Claim
If RH is false, Robin's theorem forces the existence of infinitely many CA violations that can exceed $e^\gamma$ by macroscopic amounts proportional to the zero oscillation $\Omega(P^{-1/2+\delta})$. 
However, Zimov argues that the *first* (least) CA counterexample must lie in a narrow band just barely above $e^\gamma$.

### Synthesis with the CA Transition Jump
Our exact analysis in `FIRST_COUNTEREXAMPLE.md` independently confirms Zimov's claim and gives its exact rigorous mechanism:
The transition step size is exactly $\Delta R = O(1 / P \log^2 P)$. 
Therefore, if $m$ is the last CA number below the threshold, and $n$ is the first above, the violation $R(n) - e^\gamma$ must be strictly less than the step size $\Delta R$. 
Thus, the first counterexample must lie in the band:
$$ e^\gamma \le R(n) \le e^\gamma + O\left(\frac{1}{P \log^2 P}\right) $$

### Does this eliminate the counterexample?
No. Identifying that the first counterexample must be extremely close to the boundary does not prevent it from existing. It merely describes its required geography. If the long-term analytic trend (Mertens oscillation) pushes the values upward, they will cross the boundary, and the first one to do so will simply land inside Zimov's band.

**Conclusion:** Zimov's band is a mathematically correct corollary of the discrete continuity of CA transitions. However, it is descriptive, not preventative. It does not provide an independent mechanism to stop the crossing.
