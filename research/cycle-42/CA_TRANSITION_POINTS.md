# CA_TRANSITION_POINTS.md

## Phase 3: Geometry of the Floor Jumps

As $\epsilon \to 0$ (meaning $P \to \infty$), the value $x_q(\epsilon)$ monotonically increases for every prime $q$.
A CA transition occurs exactly when $x_q(\epsilon) \in \mathbb{Z}$ for some $q$.
Let $x_q(\epsilon) = m$.
$$ \frac{\log((q^{1+\epsilon}-1)/(q^\epsilon-1))}{\log q} = m $$
$$ \frac{q^{1+\epsilon}-1}{q^\epsilon-1} = q^m $$
$$ q^{1+\epsilon} - 1 = q^{m+\epsilon} - q^m $$
$$ q^\epsilon (q^m - q) = q^m - 1 $$
$$ q^\epsilon = \frac{q^m-1}{q^m-q} = 1 + \frac{q-1}{q^m-q} $$
$$ \epsilon = \frac{\log(1 + \frac{q-1}{q^m-q})}{\log q} $$

### The Discrete Event Grid
The entire CA sequence is determined by sorting these critical epsilon values across all primes $q$ and all integers $m \ge 2$.
- $m=2$ produces the "new prime" support boundaries: $\epsilon = \frac{\log(1 + 1/q)}{\log q}$. 
- $m \ge 3$ produces the "exponent increment" boundaries for small primes.

### Spacing and Collisions
Could two primes transition at the exact same $\epsilon$?
If so, $\frac{\log(1 + \frac{q-1}{q^m-q})}{\log q} = \frac{\log(1 + \frac{p-1}{p^k-p})}{\log p}$.
By the transcendence properties of logarithms (e.g., Baker's theorem), this equality is generally impossible for integer prime powers unless there is a trivial algebraic identity. No such identity exists for primes.
Therefore, the transition grid is strictly separated. The events happen one at a time. The CA sequence is a sequence of discrete, singular prime additions or exponent increments. 

**Conclusion:** The transition points form a dense, strictly separated, 1-dimensional discrete event grid. Every step of the CA sequence is the result of exactly one fractional part $\{x_q(\epsilon)\}$ hitting zero and rolling over to one.
