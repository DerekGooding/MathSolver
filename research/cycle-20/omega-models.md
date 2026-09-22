# Omega-Models and Non-Standard Arithmetic

To understand the unprovability of arithmetic statements, we must look beyond standard models.

## $\omega$-Models

An $\omega$-model is a model of a theory (often second-order arithmetic or set theory) whose natural numbers are isomorphic to the standard natural numbers $\mathbb{N}$.

- In an $\omega$-model, all standard arithmetical facts hold.
- A $\Pi_1^0$ statement (like RH) is true in an $\omega$-model if and only if it is true in the real world.

## Non-Standard Models

If a $\Pi_1^0$ statement $S$ is unprovable in Peano Arithmetic (PA) or ZFC, it means there exists a model of PA (or ZFC) where $S$ is false.
- Since $S$ asserts $\forall n P(n)$, its falsity implies $\exists n \neg P(n)$.
- If $S$ is true in reality, this $n$ cannot be a standard integer.
- Therefore, any model where $S$ is false must be a **non-standard model**, possessing elements that are "larger" than any standard integer.

### Relevance to Unprovability

Testing for unprovability of RH in a system $T$ involves attempting to construct a non-standard model of $T$ where the Lagarias inequality fails for some non-standard integer $n$.
