# CYCLE57_FOURIER.md

## The Fourier Reformulation Trap

### Phase 2 & 3: Local Moments of Möbius Fourier Polynomials
The 2026 literature (e.g., Verjovsky) highlights the local $L^q$ moments of the normalized Möbius polynomial $P_N(t) = \frac{1}{\sqrt{N}} \sum_{n \le N} \mu(n) e^{2\pi i n t}$ around the origin. Because $P_N(0) = M(N)/\sqrt{N}$, bounding the local arc moments is equivalent to bounding $M(N)$.

Does the local integral $\mathcal{M}_{q, c}(N)$ provide an *independent* combinatorial constraint?
**No.** 
To estimate the integral of $|P_N(t)|^q$ over an arc of size $1/N$, one must relate the values on the arc to the point value $P_N(0)$. This requires controlling the local variation via the derivative:
$$ P_N'(0) = \frac{2\pi i}{\sqrt{N}} \sum_{n \le N} n \mu(n) $$
By Abel summation, $\sum n \mu(n)$ is entirely determined by the fluctuations of $M(N)$. 
If RH is false (i.e., $M(N)$ scales as $N^\beta$), the derivative scales as $N^{\beta+1/2}$. The Fourier profile around $t=0$ forms an isolated, massive spike. The integral over this spike mathematically depends on the height of the spike. Attempting to bound the integral to prove the peak is small is a fundamentally circular reformulation. Local Fourier moments cannot independently force RH.
