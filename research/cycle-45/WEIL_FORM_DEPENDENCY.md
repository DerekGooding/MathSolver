# WEIL_FORM_DEPENDENCY.md

## Phase 3: Determine the Role of Weil Positivity

The central question is whether the Zeta Spectral Triples construction genuinely avoids assuming Riemann Hypothesis (RH) logic, or whether it secretly relies on global Weil Positivity.

### The Mechanism of Finite Positivity
The global Weil positivity statement is: $Q_W(f) \ge 0$ for all test functions $f$. This is mathematically equivalent to RH.
The finite spectral triple avoids assuming this globally. Instead, it restricts $Q_W$ to a finite dimensional space $E_N$, yielding the matrix $QW_\lambda^N$.
The paper then shifts the matrix by its own smallest eigenvalue: 
$$ Q_{shifted} = QW_\lambda^N - \varepsilon_N I $$
Because $\varepsilon_N$ is the absolute minimum, $Q_{shifted}$ is unconditionally positive semi-definite.

### The Transfer of the Burden
By manually subtracting $\varepsilon_N$, the authors force the finite restricted form to be positive. This forces the determinant $\Xi_{\lambda,N}(z)$ to be real-rooted.
However, they have merely moved the entire difficulty of the Riemann Hypothesis into the value of $\varepsilon_N$ and the limit of the eigenvector $\xi_N$ as $N \to \infty$.

**Verdict:** The finite construction strictly avoids assuming Weil Positivity. It unconditionally produces real-rooted determinants by manually shifting the spectrum. However, this artificial shift means that the finite determinant $\Xi_{\lambda,N}$ is targeting a moving limit. The missing convergence theorem is exactly where Weil positivity re-enters (see `FINITE_POSITIVITY.md`).
