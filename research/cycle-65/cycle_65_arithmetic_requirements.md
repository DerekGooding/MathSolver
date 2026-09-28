# CYCLE65_ARITHMETIC_REQUIREMENTS.md

## Back-Solving the Weakest Arithmetic Requirement

### The Arithmetic Prime Side
For a test function $f$ (with $g = f*\tilde{f}$), the prime contribution is $P(g) = \sum_{p,k} \frac{\log p}{p^{k/2}} g(k\log p)$.
Weil positivity requires the Archimedean margin to dominate: $A(g) \ge P(g)$.

### What is the Weakest Estimate Needed?
If we use a basis optimized to orthogonalize against the first $N$ prime powers, the remaining penalty comes entirely from the prime tail: $p^k > X$.
The weakest arithmetic requirement is **not** an absolute bound on the prime counting function $\psi(x)$, nor is it the Prime Number Theorem $\psi(x) - x = O(x^{1/2})$.

Because the optimized test function $g$ must oscillate to maintain compact support and high margin, the requirement is an upper bound on an **oscillatory signed prime sum**:
$$ \left| \sum_{X < p < e^{2L}} a_p \frac{\log p}{\sqrt{p}} e^{i \tau \log p} \right| \le \mathcal{A}_X(L) $$

### Classification of the Requirement
* **Weaker than:** Full PNT. We do not need the sum to be universally bounded; we only need its inner product against our specific finite-bandwidth test function basis to be smaller than the margin $\mathcal{A}(L)$.
* **Equivalent to:** A uniform bound on the continuous exponential prime sum over short intervals (Vinogradov-Korobov exponential sum bounds).
* **Current Status:** Current unconditional tools (Vinogradov zero-free region exponential sums) produce bounds that are roughly $O(\exp(-c (\log x)^{3/5}))$. Unfortunately, for the specific finite window $L \approx 1.1$, this asymptotic decay has not "kicked in" yet, leaving the numerical bound strictly larger than the microscopic Archimedean margin $\sim L^{-3}$. 

**Conclusion:** The weakest requirement is a uniform short-interval exponential prime sum estimate. It is sub-PNT but currently out of reach of unconditional bounds at the exact numerical threshold $L \approx 1.1$.
