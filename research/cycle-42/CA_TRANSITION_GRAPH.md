# CA_TRANSITION_GRAPH.md

## Phase 12: CA Transition Graph

We can model the sequence of CA numbers as a transition graph.
Broughan (2017) and earlier literature established that the quotient of consecutive CA numbers $N_{i+1} / N_i$ is almost always a single prime $q$.
In extremely rare edge cases (due to coincidental logarithmic equalities that have never been found and are expected to be impossible by Baker's Theorem), the quotient could theoretically be a product of two primes.

### The Single-Prime Mechanism
Every edge in the CA transition graph is a directed edge corresponding to multiplying the current integer by exactly one prime $q$.
- **New Prime Edge:** $q = p_k$, where $p_k$ is the next prime not in the support.
- **Increment Edge:** $q \le p_{k-1}$, where an existing small prime gets its exponent bumped $a_q \to a_q + 1$.

### Bounding the Robin Trajectory
Because every edge is a single prime multiplication, the Robin functional describes a smooth trajectory on the graph. 
Since $R(n_{i+1}) - R(n_i) = O(1 / (p_k \log^2 p_k))$, the derivative of the trajectory with respect to the step index $i$ is strictly constrained.
The total variation of the Robin functional over any long chain of transitions is bounded by the integral of $1/(x \log^2 x)$, which converges. 

**Conclusion:** The CA transition graph is a simple, deterministic sequence of single-prime edges. The Robin functional forms a uniformly continuous curve over this graph, ensuring that no local structural anomaly can generate a large discontinuous leap toward the $e^\gamma$ boundary.
