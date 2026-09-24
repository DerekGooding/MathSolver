# FRACTIONAL_PHASE_DECOMPOSITION.md

## Phase 2: Exact Floor Decomposition

For a CA number, the exact sum defining its size is $\log n = \sum_{q \le P} a_q \log q$.
Substitute the exact floor formula $a_q = \lfloor x_q(\epsilon) \rfloor - 1$:
$$ \log n = \sum_{q \le P} (\lfloor x_q(\epsilon) \rfloor - 1) \log q $$
Using $\{x\} = x - \lfloor x \rfloor$, we have $\lfloor x \rfloor = x - \{x\}$.
$$ \log n = \sum_{q \le P} x_q(\epsilon) \log q - \sum_{q \le P} \{x_q(\epsilon)\} \log q - \theta(P) $$

Define the components:
$$ S(\epsilon) = \sum_{q \le P} x_q(\epsilon) \log q $$
$$ F(\epsilon) = \sum_{q \le P} \{x_q(\epsilon)\} \log q $$
Thus $\log n = S(\epsilon) - F(\epsilon) - \theta(P)$.

### Asymptotic Expansion of $x_q(\epsilon)$
To understand the smooth part $S(\epsilon)$ and the phase of the fractional part $F(\epsilon)$, we expand $x_q(\epsilon)$ asymptotically for small $\epsilon$.
$$ x_q(\epsilon) = \frac{\log((q^{1+\epsilon}-1)/(q^\epsilon-1))}{\log q} $$
For small $\epsilon$, $q^\epsilon - 1 = \epsilon \log q + \frac{1}{2}(\epsilon \log q)^2 + \dots$
$$ \frac{q^{1+\epsilon}-1}{q^\epsilon-1} = \frac{q(1 + \epsilon \log q) - 1}{\epsilon \log q} = \frac{q-1}{\epsilon \log q} + q + O(\epsilon) $$
Taking the logarithm:
$$ \log\left( \frac{q-1}{\epsilon \log q} \left( 1 + \frac{q \epsilon \log q}{q-1} \right) \right) = \log(q-1) + \log(1/\epsilon) - \log \log q + \frac{q}{q-1} \epsilon \log q $$
Thus, dividing by $\log q$, the exact parameter takes the form:
$$ x_q(\epsilon) = \frac{\log(1/\epsilon) + \log(q-1) - \log \log q}{\log q} + \epsilon \frac{q}{q-1} + O(\epsilon^2) $$

### The Fundamental Phase
The fractional part is therefore driven by the phase:
$$ f_q(\epsilon) = \left\{ \frac{\log(1/\epsilon) - \log \log q + \log(q-1)}{\log q} \right\} $$
Notice the massive structural reduction: the entire CA arithmetic has been condensed into a sequence of deterministic fractional parts driven by the relations between prime logarithms. 

**Conclusion:** The exact decomposition isolates the smooth terms $S(\epsilon)$ from the arithmetic fluctuations. The fluctuations $F(\epsilon)$ depend exclusively on the arithmetic properties of the sequence of prime logarithms under fractional evaluation.
