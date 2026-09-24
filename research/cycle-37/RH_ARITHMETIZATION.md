# RH_ARITHMETIZATION.md

## Arithmetizing the Lagarias Criterion

We rewrite the inequality $\sigma(n) \le H_n + e^{H_n} \log H_n$ to exist solely in $\mathbb{Z}$.

### 1. Integer Approximation of Reals
Since we cannot evaluate $e^x \log x$ perfectly in Peano Arithmetic, we define a recursive sequence of rational bounds. Let $L(x, k)$ and $U(x, k)$ be integer-computable rational bounds such that:
$$ L(x, k) < e^x \log x < U(x, k) $$
where the gap $U(x,k) - L(x,k)$ approaches 0 as $k \to \infty$. (For instance, using Taylor expansions of $e^x$ and $\log(1+x)$ up to $k$ terms).

### 2. The Formal $\Pi_1^0$ Predicate
The inequality holds if and only if, for every $n$, there exists some precision $k$ such that the upper bound of the rational evaluation verifies it. (Or, to falsify it, there exists a precision $k$ such that the lower bound violates it).

Define the arithmetic predicate $P(n, k)$ as:
$$ \sigma(n) \le H_n + U(H_n, k) $$

To avoid existential quantifiers inside the universal (which would make it $\Pi_2^0$), we rely on the fact that if it is false, it is strictly false by some margin $\epsilon > 0$. Thus, a counterexample $n$ can be verified by computing up to $k$ terms where the lower bound $L(H_n, k)$ strictly exceeds $\sigma(n) - H_n$. 

The formal negation (RH is false) is $\Sigma_1^0$:
$$ \exists n \exists k \left( \sigma(n) > H_n + L(H_n, k) \right) $$

Therefore, RH itself is strictly $\Pi_1^0$:
$$ \forall n \forall k \left( \sigma(n) \le H_n + L(H_n, k) \right) $$

*(Note: If $\sigma(n)$ is exactly equal to the transcendental limit, the strict bound requires care, but transcendental number theory ensures $\sigma(n)$ (integer) never exactly equals $H_n + e^{H_n}\log H_n$ for $n>1$.)*
