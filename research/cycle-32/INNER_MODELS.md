# INNER_MODELS.md: Arithmetic Truth in Sub-Universes

## Phase 6: Inner Models and Absoluteness

An inner model is a transitive class containing all ordinals that satisfies the axioms of ZFC. The most famous is Gödel's Constructible Universe, $L$.

### Arithmetic Agreement
Just like forcing extensions, inner models share the exact same set of natural numbers $\omega$ as the overarching universe $V$. 
Because RH is a bounded arithmetic statement over the integers, the evaluation of the formula $\forall n \, \varphi(n)$ depends only on the structure of $\omega$ and finite arithmetic operations.

### Shoenfield Absoluteness Revisited
By Shoenfield Absoluteness, the truth value of RH is absolute between $V$ and $L$ (or any other canonical inner model).
$$ V \models RH \iff L \models RH $$

### Can Two Models with Standard Integers Disagree?
No. If two models $M$ and $N$ both possess the intended standard integers (i.e., their $\omega$ is isomorphic to the true $\mathbb{N}$), they will evaluate the bounded predicate $\varphi(n)$ identically for every $n$. Therefore, they will agree precisely on whether $\forall n \, \varphi(n)$ holds.

**Conclusion:** 
Inner model theory cannot separate RH from ZFC. You cannot have $V \models RH$ and an inner model $W \models \neg RH$. The truth of RH is locked to the structure of the standard integers.
