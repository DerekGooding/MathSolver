# FORCING_REVISITED.md

## Forcing and Absoluteness (Revisited)

In Cycle 36, we established that standard set forcing cannot change the truth of RH. We must now be exact about what this implies.

### The Theorem
**Shoenfield Absoluteness:** If $\phi$ is a $\Pi_1^0$ (or even $\Sigma_2^1$) sentence, and $V[G]$ is a forcing extension of $V$, then $V \models \phi \iff V[G] \models \phi$.

### What follows from this:
1. You cannot prove RH is independent of ZFC by starting with a model where RH is true, and forcing to create a model where RH is false. The forcing machinery explicitly preserves the integers $\omega$, so the arithmetic bounds evaluated on those integers do not change.
2. The Continuum Hypothesis (CH) can be forced because it is a statement about the *size of the power set* of $\omega$, which forcing can manipulate. RH is a statement about the *internal arithmetic structure* of $\omega$, which forcing leaves untouched.

### What DOES NOT follow from this:
1. It does **not** mean RH is decidable (provable or refutable) in ZFC. 
2. It does **not** mean ZFC cannot have two different models that disagree on RH. 
Shoenfield absoluteness only applies to *transitive models containing all standard ordinals* that share the same integers. To get independence, you don't use forcing; you use models that have *different integers* (nonstandard models).

**Conclusion:** Forcing is the wrong tool for RH independence. The independence of RH requires altering the integers themselves, moving the problem out of standard set theory and strictly into the domain of nonstandard models of arithmetic.
