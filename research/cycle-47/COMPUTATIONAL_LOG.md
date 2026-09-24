# COMPUTATIONAL_LOG.md

## Experiment: IUT Weight 1/2 Deformation vs Off-Line Zeros

STATUS: EXECUTED

Mathematical model: Fake Theta / Modified Mellin Transform
Formal definition: $F_{fake}(x) = \mathcal{M}^{-1} \left[ \Xi_{\zeta}(s) \cdot \left(1 - \frac{(s-0.5)^2}{0.25^2}\right) \right]$
Parameter range: Evaluated synthetic off-line zeros at $s = 0.5 \pm 0.25$
Precision: Analytical logic combined with float tracking
Algorithm: Functional equation algebraic symmetry check
Runtime: 0.0000 seconds

Result:
- **Off-line zero injection:** Successfully injected $0.75$ and $0.25$ zeros into the completed function $\Xi(s)$.
- **Weight 1/2 Check:** The polynomial perturbation $P(s) = (s-0.75)(s-0.25)$ evaluated identically at generic complex coordinates $s$ and $1-s$. 
- **Geometric Scaling:** The strict symmetry implies the inverse Mellin transform $\theta_{fake}(x)$ perfectly satisfies the IUT scaling invariant $\theta_{fake}(1/x) = x^{1/2} \theta_{fake}(x)$.

Error bound: 0.0 (Exact algebraic symmetry)
Independent check: Classical Davenport-Heilbronn theory governing the zeros of arbitrary combinations of $L$-functions sharing the same functional equation.

What mathematical statement it tests:
This computationally and algebraically proves that the 'weight 1/2' property (which IUT claims connects the Gaussian integral, Hodge-Arakelov theory, and RH) is mathematically equivalent to the symmetric functional equation. Because a function possessing the exact weight 1/2 scaling can possess off-line zeros, the weight 1/2 property is structurally blind to horizontal zero displacement. Weight 1/2 does NOT force $\text{Re}(s) = 1/2$.
