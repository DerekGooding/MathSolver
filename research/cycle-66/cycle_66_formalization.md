# CYCLE66_FORMALIZATION.md

## Formalization Notes: The Continuous Operator

### Self-Adjointness and Domain (Phase 20)
The continuous Weil operator $T_L = A_L - P_L$ is a bounded perturbation of a positive, unbounded pseudodifferential operator $A_L$.
Because $P_L$ is a finite linear combination of translation operators (for fixed $L$), it is a bounded operator on $L^2[-L, L]$.
By the Kato-Rellich theorem, $T_L$ is essentially self-adjoint on the domain of $A_L$ (which is $H^{1/2}[-L, L]$), and it shares the same domain.

### Formal Continuous Schur Theorem
**Theorem:** Let $T_L$ be partitioned into $\begin{pmatrix} T_{\text{core}} & -B \\ -B^* & C \end{pmatrix}$ over $V_N \oplus V_N^\perp$.
If $\inf \sigma(A_{L}|_{V_N^\perp}) > \|P_L\|_{L^2}$, then $C$ is uniformly positive definite.
Under this condition, $T_L \ge 0$ if and only if the finite-dimensional Schur complement $T_{\text{core}} - B C^{-1} B^* \ge 0$.

This theorem is formally provable in systems like Lean or Coq. It represents the ultimate analytic reduction of the Weil Positivity problem. The unprovable gap remains exclusively the arithmetic bound on $\|P_L\|$ or the precise phase cancellations inside $B C^{-1} B^*$.
