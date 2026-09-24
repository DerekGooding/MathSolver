# FINITE_RANK_APPROXIMATION.md

## Phase 32: Finite-Rank Approximation Theory

Does standard functional analysis provide a way to pass the finite self-adjointness to the limit without triggering the Weil Positivity condition?

### Strong Resolvent Convergence
Standard theorems (like the Trotter-Kato theorem or Mosco convergence for quadratic forms) state that if a sequence of closed, positive, symmetric quadratic forms converges (in a suitable resolvent sense) to a limit form, the corresponding self-adjoint operators converge in the strong resolvent sense.
The finite shifted forms $Q_{shifted}^{(N)} = QW_\lambda^N - \varepsilon_N I$ are indeed positive and symmetric.
As $N \to \infty$, they converge to $Q_{shifted}^{(\infty)} = QW_\lambda - \varepsilon_\infty(\lambda) I$. 
By standard theory, the finite self-adjoint operators $D_{\log}^{(\lambda,N)}$ DO successfully converge in the strong resolvent sense to a self-adjoint limit $D_{\log}^{(\lambda)}$. 

### The Convergence Target
The problem is not the existence of a self-adjoint limit operator. The problem is identifying its spectrum!
Because the limit operator is built from the *shifted* quadratic form, its ground state is the eigenfunction corresponding to $\varepsilon_\infty(\lambda)$.
If $\varepsilon_\infty < 0$, the self-adjoint limit operator $D_{\log}^{(\lambda)}$ has exactly the wrong spectrum. Its regularized determinant is $F_{false}(z)$, not $\Xi(z)$. 

**Verdict:** Functional analysis completely succeeds in taking the limit of the operators. However, functional analysis cannot prevent the limit operator from having the wrong spectrum. Only Weil Positivity can guarantee that the limit operator is the correct one.
