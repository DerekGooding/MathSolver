# Function-Field Analogy

## Weil Proof Reconstruction
The Weil proof of the Riemann hypothesis for curves over finite fields relies heavily on the construction of the intersection pairing on the surface $C \times C$. The key ingredients are:
1. The Frobenius endomorphism $\pi$.
2. The Castelnuovo-Severi inequality, which provides a positivity condition on the intersection pairing of divisors on the product surface.
3. The algebraic structure of the endomorphism ring of the Jacobian, equipped with the Rosati involution.

## Dictionary
- Number field $K$ $\leftrightarrow$ Function field of a curve $C/\mathbb{F}_q$
- Primes $\mathfrak{p}$ $\leftrightarrow$ Points $P \in C$
- Absolute value at infinity $\leftrightarrow$ (Missing, requires completion in Arakelov theory)
- Zeta function $\zeta_K(s)$ $\leftrightarrow$ Zeta function $Z(C, q^{-s})$

## Transferability
Transferring the Weil proof to number fields is notoriously difficult because there is no direct analogue of the product surface $\text{Spec}(\mathcal{O}_K) \times_{\mathbb{F}_1} \text{Spec}(\mathcal{O}_K)$ with a good intersection theory that possesses the required positivity properties. The Frobenius endomorphism is also fundamentally tied to characteristic $p$.
