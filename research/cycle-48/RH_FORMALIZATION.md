# RH_FORMALIZATION.md

## Phase 1: Formalize RH Inside Weak Arithmetic

To audit independence claims, we must formalize the Riemann Hypothesis (RH) as a strict syntactic object.

### The Lagarias Criterion
Lagarias (2002) proved that RH is logically equivalent to the elementary statement:
$$ \forall n \ge 1, \quad H_n + e^{H_n} \log(H_n) \ge \sigma(n) $$
where $H_n = \sum_{k=1}^n \frac{1}{k}$ is the $n$-th harmonic number, and $\sigma(n)$ is the sum of divisors function. 
(Strictly, the inequality requires minor analytic bounding for $e^x \log x$, which can be replaced by strict rational bounds, making the evaluation purely finite).

### $\Pi^0_1$ Arithmetic Sentence
Let $P_{RH}(n)$ be the bounded, decidable predicate checking this rational inequality for a specific $n$. The formal sentence is:
$$ RH_{arith} \equiv \forall n P_{RH}(n) $$

### The Weakest Required Theory
Because $P_{RH}(n)$ is a bounded computation involving only addition, multiplication, and bounded quantification (for divisors), it is primitive recursive. 
- Evaluating $P_{RH}(C)$ for a specific constant $C$ requires only **Primitive Recursive Arithmetic (PRA)** or bounded arithmetic ($I\Delta_0$).
- Proving the equivalence $RH_{analytic} \leftrightarrow RH_{arith}$ requires complex analysis, which can be formalized in $Z_2$ (Second-Order Arithmetic) or $ACA_0$ via Reverse Mathematics.
- Regardless of the equivalence proof's strength, the final statement $RH_{arith}$ itself lives at the bottom of the arithmetical hierarchy ($\Pi^0_1$).

**Verdict:** RH can be rigorously reduced to a $\Pi^0_1$ sentence. Any foundational argument regarding RH must address this specific quantifier complexity.
