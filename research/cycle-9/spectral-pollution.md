# Spectral Pollution Attack

## Explicit Construction of Failing Sequences

Consider a free Hamiltonian $H_0 = -\Delta$ on $L^2(\mathbb{R})$, whose spectrum is $[0, \infty)$. We wish to construct finite-dimensional self-adjoint approximations $H_n$ that exhibit spectral pollution—spurious eigenvalues appearing in the gap $(-\infty, 0)$.

Let $\{e_k\}$ be an orthonormal basis for $L^2(\mathbb{R})$. Let $P_n$ be the orthogonal projection onto $\text{span}\{e_1, \ldots, e_n\}$.
Define the Galerkin approximation $H_n = P_n H_0 P_n$. 
Because $H_0 \ge 0$, $H_n \ge 0$ as well, so we do not get negative eigenvalues simply from the free Laplacian.

However, consider an operator with a spectral gap, such as the Dirac operator $D$, which has spectrum $(-\infty, -mc^2] \cup [mc^2, \infty)$. 
If we define $D_n = P_n D P_n$ using a standard plane-wave basis, the eigenvalues of $D_n$ can easily fall into the gap $(-mc^2, mc^2)$. 
This is because a basis function $e_k$ might have components in both the positive and negative spectral subspaces of $D$, and the projection "mixes" these subspaces, creating spurious eigenvalues near 0.

Thus, for $H_n = H_n^*$, naive spectral approximation fails when the limiting operator has spectral gaps, as eigenvalues of $H_n$ can uncontrollably populate these gaps as $n \to \infty$.
