# REVERSE_MATHEMATICS.md

## Reverse Mathematics Audit of RH

Reverse mathematics seeks to classify theorems by the minimal axiomatic subsystem of Second-Order Arithmetic ($Z_2$) required to prove them. The standard "Big Five" subsystems are $\text{RCA}_0$, $\text{WKL}_0$, $\text{ACA}_0$, $\text{ATR}_0$, and $\Pi^1_1\text{-CA}_0$.

### The Prime Number Theorem (PNT)
- The PNT is deeply related to the zero-free region of $\zeta(s)$. 
- *Status:* It has been formalized in systems as weak as $V^0 + \text{EXP}$ (a bounded arithmetic system). In the standard Big Five, it is provable in $\text{WKL}_0$, and elementary proofs (Selberg-Erdős) exist inside $\text{RCA}_0$ (with some care regarding exponentiation).

### Complex Analysis and RH
- The traditional continuous statement of RH ("zeros in the critical strip lie on the critical line") requires formalizing continuous functions of a complex variable, analytic continuation, and Cauchy's integral formula. 
- *Status:* Basic complex analysis can be carried out in $\text{ACA}_0$ (Arithmetical Comprehension Axiom), and often in $\text{WKL}_0$. 

### The Discrete Arithmetic Criteria (Lagarias / Robin)
- The formulation $\forall n, \sigma(n) \le H_n + e^{H_n} \log H_n$ uses only finite summation and basic rational approximations of logarithms/exponentials.
- *Status:* This can be stated in extremely weak systems, such as $I\Delta_0 + \text{EXP}$ or even Primitive Recursive Arithmetic (PRA). 

### Is RH Equivalent to a Subsystem?
- There is **no known result** stating that RH is equivalent over $\text{RCA}_0$ to $\text{ACA}_0$ or any other standard system. 
- Because RH is a specific $\Pi_1^0$ statement (like Goldbach's Conjecture or the Twin Prime Conjecture), it is mathematically "too specific" to capture a broad comprehension axiom. It does not imply the existence of new sets. Therefore, it is highly unlikely to be *equivalent* to a standard reverse-mathematics subsystem.

**Conclusion:** The reverse-mathematics literature confirms that RH can be formally *stated* in very weak systems (PRA) and its standard analytic proofs could be *formalized* in $\text{ACA}_0$. There is no known reverse-mathematics classification that suggests RH requires strong set-theoretic axioms (like large cardinals).
