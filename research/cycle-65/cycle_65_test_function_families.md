# CYCLE65_TEST_FUNCTION_FAMILIES.md

## Taxonomy and Optimization of Candidate Families

To minimize the required arithmetic information for Weil Positivity, we audited candidate test-function families supported on $[-L, L]$.

### A. B-splines
* **Pros:** Compact support by definition, simple Fourier decay.
* **Cons:** Suboptimal time-frequency concentration. The Archimedean margin is wasted on high-frequency oscillations.

### B. Legendre / Chebyshev Polynomials
* **Pros:** Natural orthogonal basis for the finite interval. Used in Zhu and Liu certificates.
* **Cons:** High-order polynomials oscillate wildly near the endpoints (Runge's phenomenon / boundary layers), causing the Fourier tail to decay poorly.

### C. Prolate Spheroidal Wave Functions (PSWFs)
* **Pros:** Mathematical optimum for time-band limiting. PSWFs strictly maximize the energy in the core frequency band $[-W, W]$ for a given support $[-L, L]$. 
* **Result:** **BEST OVERALL.** Because the Archimedean margin depends entirely on preserving low-frequency energy while maintaining compact support, PSWFs extract the maximum possible $\mathcal{A}(L)$ margin, matching the Landau-Widom scaling law exactly.

### D. Piecewise Prime-Threshold Splines
* **Pros:** Knots placed exactly at $\pm \frac{1}{2}\log p$ to force $f(\log p) = 0$ for small primes.
* **Cons:** Forcing exact zeros at prime locations increases the frequency bandwidth of the function. The loss of Archimedean margin (due to pushing energy into the tail) exceeds the savings from eliminating the prime penalties. This is the mechanism behind the "Doubly Exponential Obstruction."

### E. Rank-One Corrected PSWFs
* **Pros:** Combines the optimal time-frequency concentration of PSWFs with a low-rank adjustment vector that exactly neutralizes the two largest prime penalties (e.g., $p=2, 3$).
* **Result:** This is the underlying geometry of the September 2026 Liu certificate ($L=17/16$). It represents the absolute state-of-the-art for finite matrix certifications.
