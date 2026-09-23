# FORMAL_RH.md: Formalizing the Riemann Hypothesis

## Phase 1: Arithmetic Formalization

To study the independence of RH from formal systems like ZFC, RH must first be formalized as an arithmetic statement.

### The Lagarias Criterion
In 2002, Jeffrey Lagarias established an elementary arithmetic equivalence for the Riemann Hypothesis based on the sum-of-divisors function $\sigma(n)$.

**The Formal Formula:**
Let $H_n = \sum_{j=1}^n \frac{1}{j}$ be the $n$-th harmonic number.
The Riemann Hypothesis is equivalent to the statement that for all $n \ge 1$:
$$ \sigma(n) \le H_n + e^{H_n} \log(H_n) $$
with strict inequality for $n > 1$.

### Metamathematical Properties
1. **Quantifier Complexity:** The statement is of the form $\forall n \, \varphi(n)$. The bounded predicate $\varphi(n)$ evaluates the inequality. Because $H_n, \sigma(n),$ and the bounds can be encoded using bounded quantifiers or primitive recursive functions, the statement is strictly **$\Pi_1^0$**.
2. **Decidability of the Predicate:** The predicate $\varphi(n)$ is computationally decidable for any specific integer $n$. Evaluating it requires only finite arithmetic.
3. **Equivalence Proof:** The equivalence relies on Robin's earlier criterion ($\sigma(n) < e^\gamma n \log \log n$ for $n \ge 5041$) and analytic bounds on the error terms. 
4. **Base Theory:** The equivalence between the analytic formulation of RH and the arithmetic Lagarias criterion is provable in $ZFC$ (and much weaker subsystems of second-order arithmetic, such as $ACA_0$ or even $WKL_0$, though formalizations vary). For ZFC-independence purposes, ZFC is more than sufficient to prove the equivalence.
