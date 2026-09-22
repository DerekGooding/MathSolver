# The Riemann Hypothesis in Arithmetic Form

The Riemann Hypothesis (RH) is fundamentally a statement about the non-trivial zeros of the Riemann zeta function. However, it can be reformulated as an arithmetic statement.

## Pi_1 Formulation

It is a well-known result that the Riemann Hypothesis can be expressed as a $\Pi_1^0$ sentence in Peano Arithmetic. A $\Pi_1^0$ sentence asserts that some primitive recursive property holds for all natural numbers. 

For instance, Lagarias (2002) showed that the RH is equivalent to the statement:
For all $n \ge 1$,
$$ \sum_{d|n} d \le H_n + \exp(H_n) \log(H_n) $$
where $H_n = \sum_{j=1}^n \frac{1}{j}$ is the $n$-th harmonic number, with strict inequality for $n > 1$.

Since this is a universal statement about integers with a bounded check, its truth value is absolute across transitive models of set theory that contain all true integers.
