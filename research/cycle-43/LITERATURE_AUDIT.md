# LITERATURE_AUDIT.md

## Phase 28: Literature Audit

We audit the major claims surrounding CA phases and equidistribution.

1. **Cycle 42 Claim (Equidistribution of CA phases):** INCORRECT. Fails because of discrete parameter sampling bias and the lack of a Diophantine linear independence theorem for $1/\log q$ (Schanuel's Conjecture gap).
2. **Vega 2026, version 13 (Explicit Window):** CORRECT. The window $n < N_k^{Y_k}$ correctly identifies the structural boundary for the counterexample. Vega explicitly states that the fractional part contribution remains uncontrolled by his Chebyshev estimates, bounding it only trivially as $0 \le F_k < \theta(P_k)$. This caution is fully vindicated by our destruction of the equidistribution claim.
3. **Zimov 2025 (Least Counterexample Band):** CORRECT. It relies only on the discrete step sizes between CA transitions, which are independent of the global sum $F_k$. 
4. **Mishra & Sarkar (Sept 2026, Finite form):** CORRECT but mathematically useless against the PNT error term. 

**Conclusion:** The formal, peer-reviewed/preprint literature (Vega, Zimov) correctly left the fractional phase sum as an open boundary problem. The Cycle 42 attempt to "close" this boundary using statistical equidistribution was mathematically flawed. Vega's identification of the phase sum as the core unresolved obstruction remains the state of the art.
