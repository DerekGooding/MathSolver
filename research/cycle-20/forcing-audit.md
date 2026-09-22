# Forcing Audit for Arithmetic Statements

This document audits the use of forcing techniques in relation to arithmetic statements, specifically $\Pi_1^0$ statements like the Riemann Hypothesis.

## Forcing and Arithmetic

Forcing is a technique to expand models of set theory. Given a ground model $M$ and a poset $\mathbb{P} \in M$, we add a generic filter $G$ to create $M[G]$.

### Arithmetic Non-Effectiveness

1. **New Reals:** Forcing typically adds new real numbers.
2. **No New Integers:** Forcing does not add new natural numbers. The set of integers $\omega$ in $M$ is the same as in $M[G]$.
3. **Absoluteness:** Because the integers are unchanged and computation is absolute, any $\Pi_1^0$ statement true in $M$ remains true in $M[G]$.

### Audit Conclusion

Forcing is completely ineffective for altering the truth value of $\Pi_1^0$ arithmetic statements. 
To show independence of RH from ZFC, one cannot use standard forcing. One would have to construct non-standard models of arithmetic (e.g., using the compactness theorem or ultraproducts) where the standard integers $\mathbb{N}$ are not the only elements.
