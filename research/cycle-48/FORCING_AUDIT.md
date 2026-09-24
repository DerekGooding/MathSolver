# FORCING_AUDIT.md

## Phase 8, 9, 35, & 36: Forcing and Arithmetic Absoluteness

Can standard set-theoretic forcing prove the independence of RH?

### Forcing Invariance
Let $V$ be a model of ZFC and let $V[G]$ be a generic forcing extension. 
Standard forcing creates new sets, but it does not add new natural numbers. Therefore, the set of natural numbers in the ground model is identical to the set of natural numbers in the extension:
$$ \omega^V = \omega^{V[G]} $$
Because the sentence $RH_{arith} \equiv \forall n P_{RH}(n)$ has bounded quantifiers inside $P_{RH}(n)$, its truth value depends solely on the structure of $\omega$.
By Shoenfield Absoluteness (and simpler Levy absoluteness for $\Pi^0_1$), we have:
$$ V \models RH_{arith} \iff V[G] \models RH_{arith} $$

### The Forcing Barrier
Because forcing cannot change the truth value of RH, it is mathematically impossible to use standard set forcing to construct two models $V_1, V_2$ such that $V_1 \models RH$ and $V_2 \models \neg RH$ from the same ground model. 

**Verdict:** Forcing invariance does **not** mean RH is independent. It means forcing is structurally incapable of *proving* it is independent. To prove independence, one must construct a nonstandard model of PA inside a model of ZFC where $\omega$ is fundamentally deformed. None of the surveyed manuscripts accomplish this.
