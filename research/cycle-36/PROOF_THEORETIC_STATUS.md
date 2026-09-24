# PROOF_THEORETIC_STATUS.md

## Proof-Theoretic Strength of RH

Proof theory measures the "strength" of formal systems by their consistency strength, often quantified using proof-theoretic ordinals. 

### RH in Proof Theory
- **Is RH an axiom?** No. 
- **Does RH have a measured consistency strength?** No. 
- **Is RH independent of PA or ZFC?** Unknown.

### The bounded nature of RH
Because the Lagarias formulation of RH is a $\Pi_1^0$ statement (a universal quantifier over a computable predicate), it has no consistency strength. 
- If you add RH to PA as an axiom ($PA + RH$), the resulting system proves exactly the same $\Pi_1^0$ consequences as PA + True $\Pi_1^0$ statements. It does not allow you to prove the consistency of PA.
- By contrast, a statement like Kruskal's Tree Theorem is $\Pi_2^1$ and *does* have massive proof-theoretic strength, allowing one to prove the consistency of Peano Arithmetic.

### The Conservativity of $\Pi_1^0$
A fundamental theorem of proof theory states that adding a true $\Pi_1^0$ statement to a theory $T$ does not increase its proof-theoretic ordinal. 
Therefore, if RH is true, it is proof-theoretically "weak" in the sense that it does not unleash new large-scale induction principles. 

**Conclusion:** There are **no published results** measuring the proof-theoretic ordinal of RH, because as a $\Pi_1^0$ statement, it doesn't have one in the traditional sense. The difficulty of proving RH is a matter of *combinatorial/analytic complexity*, not *logical/axiomatic strength*.
