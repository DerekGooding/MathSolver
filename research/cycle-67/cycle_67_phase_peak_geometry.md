# CYCLE67_PHASE_PEAK_GEOMETRY.md

## Geometry of Phase Alignment Peaks (Phase 16)

### Alignment Physics
For $\|P_X\|_\infty$ to be realized, the term $\cos(\tau \log p)$ must be near 1 for all active primes $p \le X$. This requires $\tau \log p \equiv 0 \pmod{2\pi}$, or $\tau = k_p \frac{2\pi}{\log p}$.
By Kronecker's theorem, linearly independent frequencies will eventually align.

### The Narrowness Constraint
If $\tau$ drifts by $\delta \tau$, the phases shift by $\delta \tau \log p$.
To stay within $1-\epsilon$ of the peak for the largest prime $X$, we must have $\delta \tau \log X \approx \sqrt{2\epsilon}$.
Therefore, the "width" of the peak is $\Delta \tau \sim \frac{1}{\log X}$.
Because the Weil framework sets $X = e^{2L}$, the peak width is $\Delta \tau \sim \frac{1}{2L}$.

### The Paley-Wiener Mismatch
A test function $F \in PW_L$ has a strict "bandwidth" constraint in the $\tau$-domain because it is the Fourier transform of a function with support $L$.
By the uncertainty principle, the sharpest possible feature of $F$ has width $\sim \frac{1}{L}$.
Because $1/L$ is wider than the peak width $1/2L$, $F$ physically cannot concentrate its $L^2$ mass entirely inside the peak. It must "spill over" into regions where $P_X(\tau)$ drops off.
This geometric mismatch creates the strict $0.32$ numerical gap between the quadratic bound and the pointwise bound.
