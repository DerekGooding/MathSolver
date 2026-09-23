# PROOF_THEORETIC_STATUS.md: Reverse Mathematics and RH

## Phase 13: Proof-Theoretic Strength

Where does the Riemann Hypothesis sit in the hierarchy of logical strength?

### Subsystems of Second-Order Arithmetic
The framework of Reverse Mathematics (Simpson, Friedman) analyzes which axioms are strictly necessary to prove ordinary theorems of mathematics. The standard base theory is $RCA_0$ (Recursive Comprehension Axiom).

- Complex analysis, Cauchy's integral theorem, and the basic properties of the Riemann zeta function can be developed in very weak subsystems like $WKL_0$ or $ACA_0$.
- The equivalence between the analytic RH (zeros on the line) and the arithmetic RH (Lagarias/Robin criteria) is fully provable in $ACA_0$ (Arithmetical Comprehension Axiom). 
- Therefore, if RH is provable in ZFC, its proof can likely be formalized in a vastly weaker system like $Z_2$ (Second-order arithmetic) or even $PA$ (Peano Arithmetic), unless the proof relies on some bizarre combinatorial principle (like Paris-Harrington) that fundamentally requires set-theoretic hierarchies.

### Is RH a Set-Theoretic Problem?
No. Its formalization is $\Pi_1^0$. Its subject matter is the integers. Its analytic continuation operates on $\mathbb{C}$, which is easily encoded in second-order arithmetic. 

**Conclusion:** 
There is no evidence that RH requires genuinely set-theoretic strength. Its difficulty is universally classified as *analytic* and *arithmetic*, not *foundational*. If it is independent of ZFC, it is because ZFC is too weak to capture a specific analytic bound, not because ZFC lacks the set-theoretic infinity required to model the objects.
