# FORCING_ABSOLUTENESS.md: The Forcing Barrier

## Phase 5: Forcing and Arithmetic Absoluteness

To prove a statement $S$ independent of ZFC, set theorists typically use the method of **forcing** to construct two models: one where $S$ holds, and one where $\neg S$ holds.

### The Limits of Forcing
Forcing expands the universe of sets (e.g., adding new real numbers, changing the continuum). However, forcing does **not** add new natural numbers. The set of natural numbers $\omega$ in a forcing extension $V[G]$ is identical to the set $\omega$ in the ground model $V$.

### Shoenfield Absoluteness
The Shoenfield Absoluteness Theorem states that the truth value of any $\Sigma_2^1$ or $\Pi_2^1$ sentence is **absolute** between models of ZFC that share the same ordinals (which includes all forcing extensions and canonical inner models like $L$). 

Because RH is $\Pi_1^0$ (which is far lower in complexity than $\Pi_2^1$), its truth value is strictly absolute between a ground model $V$ and any forcing extension $V[G]$.

**Mechanism:** 
$$ V \models RH \iff V[G] \models RH $$
$$ V \models \neg RH \iff V[G] \models \neg RH $$

### Conclusion
**Forcing cannot be used to prove the independence of RH.** 
You cannot start with a model of ZFC + RH and force to obtain a model of ZFC + $\neg RH$, nor vice versa. 

**Anti-Overclaim Check:** This does *not* mean RH is not independent of ZFC. It simply means that if RH is independent, the standard set-theoretic tool of forcing is powerless to demonstrate it. Forcing independence $\neq$ ZFC independence.
