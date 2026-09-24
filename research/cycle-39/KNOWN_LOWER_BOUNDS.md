# KNOWN_LOWER_BOUNDS.md

## Phase 7: Known Proof-Complexity Lower Bounds

To understand what a genuine proof-complexity barrier looks like, we audit the known literature.

### Propositional Proof Complexity
- **Resolution:** Exponential lower bounds are known for the Pigeonhole Principle (Haken, 1985). 
- **Bounded Arithmetic ($I\Delta_0$):** We have exponential lower bounds for proving primes exist via certain restricted combinatorial circuits (e.g., Paris-Wilkie). 
- **Extended Frege:** NO known super-polynomial lower bounds exist for Extended Frege systems (which correspond roughly to bounded arithmetic with polynomial-time concepts).

### First-Order Systems (PA, ZFC)
- **Gödelian Lower Bounds:** If a theorem $T(n)$ asserts the consistency of PA up to proofs of length $n$, the shortest proof of $T(n)$ in PA grows faster than any computable function. 
- **Number Theory (Non-Gödelian):** There are **ZERO** known unconditional super-polynomial proof-length lower bounds for natural number-theoretic $\Pi_1^0$ statements in Peano Arithmetic or ZFC. 

**Conclusion:** The mathematical technology to prove that a specific natural $\Pi_1^0$ statement (like RH) *must* have a long proof in ZFC simply does not exist. All known massive lower bounds in first-order logic are achieved through unprovability (independence) or self-referential Gödelian diagonalizations. Since RH is not Gödelian, there is no mathematical basis to claim its proof must be long.
