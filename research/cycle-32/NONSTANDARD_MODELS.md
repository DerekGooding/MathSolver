# NONSTANDARD_MODELS.md: The Mechanics of Independence

## Phase 7: Nonstandard Integers

Since models with standard integers cannot disagree on RH, how could RH possibly be independent of ZFC?

Independence requires the existence of a model $M \models ZFC + RH$ and a model $N \models ZFC + \neg RH$.
Because ZFC cannot prevent the existence of **nonstandard models of arithmetic**, a model can possess "integers" that do not exist in the true standard $\mathbb{N}$.

### The "RH is True but Unprovable" Scenario
Suppose RH is true in the standard model ($\mathbb{N} \models RH$). 
Because it is true, no standard integer is a counterexample.
However, if $ZFC \nvdash RH$, Gödel's Completeness Theorem guarantees there exists a model $M \models ZFC + \neg RH$.

**What does $M$ look like?**
Inside $M$, there is a witness $c \in \omega^M$ such that $M \models \neg \varphi(c)$.
Because we assumed RH is true in $\mathbb{N}$, the witness $c$ cannot be a standard integer ($1, 2, 3, \ldots$). Therefore, $c$ must be a **nonstandard integer**—an element of $M$'s integers that is larger than every standard integer.

### The Illusion of "False"
From the *external* perspective of the true universe, $M$'s witness $c$ is a fake integer, and $M$'s belief that RH is false is a delusion caused by its nonstandard arithmetic.
From the *internal* perspective of $M$, $c$ is a perfectly valid finite number, and RH is verifiably false via a finite computation. ZFC cannot tell the difference between $M$'s arithmetic and standard arithmetic.

### Conclusion
If RH is independent of ZFC, it is because ZFC is too weak to rule out the existence of nonstandard integers that act as "fake" counterexamples to the $\Pi_1^0$ formula. 
This is precisely how $\text{Con}(ZFC)$ is independent of ZFC: there exist models of ZFC that contain nonstandard integers encoding fake proofs of $0=1$.
