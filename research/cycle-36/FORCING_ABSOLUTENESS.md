# FORCING_ABSOLUTENESS.md

## Forcing and Shoenfield Absoluteness

To prove a statement independent of ZFC, set theorists typically use the technique of **Forcing** to construct a model $V[G]$ where the statement holds, and another where it fails. Forcing successfully proved the independence of the Continuum Hypothesis.

Could Forcing prove the independence of RH?

### Shoenfield Absoluteness
Shoenfield's Absoluteness Theorem (1961) states that any $\Sigma_2^1$ or $\Pi_2^1$ statement in descriptive set theory is **absolute** between the universe $V$ and any forcing extension $V[G]$. 

### Application to RH
The Lagarias formulation of RH is $\Pi_1^0$, which is strictly lower in complexity than the Shoenfield threshold. 
Therefore, RH is absolute.
$$ V \models RH \iff V[G] \models RH $$

**Why?**
Forcing adds new real numbers and new sets, changing the size of the continuum. However, forcing **does not add new standard integers.** The set of natural numbers $\omega$ is identical in $V$ and $V[G]$. Because the Lagarias criterion only checks a bounded arithmetic property of integers, evaluating it in $V[G]$ yields the exact same answer as in $V$.

### What this establishes
Shoenfield Absoluteness establishes that **standard set-theoretic forcing cannot be used to change the truth value of RH.** You cannot construct a forcing extension where RH is false if it is true in the ground model.

### What this DOES NOT establish
This does **not** establish that RH cannot be independent of ZFC.
It simply means that *if* RH is independent, you cannot prove its independence using standard forcing. You would have to prove its independence using **nonstandard models of arithmetic** (which alter the integers themselves), not forcing (which alters the set-theoretic universe above the integers).
