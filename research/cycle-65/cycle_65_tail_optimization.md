# CYCLE65_TAIL_OPTIMIZATION.md

## Optimizing the Infinite-Dimensional Fourier Tail

### Phase 12: The Tail Bottleneck
Any numerical certificate of Weil Positivity for compactly supported functions on $[-L, L]$ must account for the infinite-dimensional Fourier tail. Truncating the test function basis at dimension $N$ leaves an un-simulated tail space $\mathcal{T}$. 
If $\mathcal{T}$ is bounded crudely via absolute norms, the required penalty grows doubly-exponentially with $N$ due to the high-frequency content of the cutoff.

### Retained Low-Rank Tail (The 17/16 Breakthrough)
Liu's September 2026 certificate at $L=17/16$ succeeded by replacing the crude norm bound with a **block-Schur complement**.
Instead of discarding the tail $\mathcal{T}$ above $N=40$, the method isolates the specific low-rank subspace within $\mathcal{T}$ that interacts with the first two prime powers ($p=2, 3$). By explicitly diagonalizing this rank-2 interaction, the method recovers a massive portion of the positive Archimedean margin that was previously "lost" to the tail bound.

### The Ultimate Analytic Target
Finite matrix approximations (even with Schur block recovery) reach a computationally intractable state at $L \approx 1.1$. The number of interacting prime powers becomes too dense, and the required rank for the tail compensation exceeds the available degrees of freedom in the Archimedean integral.
To cross $L > 1.1$, the tail operator $T(f)$ must be diagonalized **exactly** using its continuous integral kernel, bypassing finite basis truncation entirely.
