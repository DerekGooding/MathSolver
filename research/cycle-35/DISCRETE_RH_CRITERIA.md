# DISCRETE_RH_CRITERIA.md

## Audit of Major Discrete Criteria

We classify the primary discrete/elementary criteria based on their logical relationship to RH.

1. **Robin's Criterion**
   - *Statement:* $\sigma(n) < e^\gamma n \log \log n$ for $n > 5040$.
   - *Type:* **Equivalent to RH.** 
   - *Mechanism:* Derived directly by evaluating the Chebyshev function $\psi(x)$ on Colossally Abundant (CA) numbers. 

2. **Lagarias' Criterion**
   - *Statement:* $\sigma(n) \le H_n + e^{H_n} \log H_n$.
   - *Type:* **Equivalent to RH.**
   - *Mechanism:* An elementary weakening of Robin's bound that removes the $n>5040$ exception, making it universally quantified over $\mathbb{N}$.

3. **Nicolas' Criterion**
   - *Statement:* $N_k / \phi(N_k) > e^\gamma \log \log N_k$ for all primorials $N_k = 2 \cdot 3 \cdots p_k$.
   - *Type:* **Equivalent to RH.**
   - *Mechanism:* Bound on the Euler totient function $\phi(n)$ derived via Mertens' theorems and the explicit formula for $\theta(x)$.

4. **Li's Criterion**
   - *Statement:* $\lambda_n > 0$ for all $n$.
   - *Type:* **Equivalent to RH.**
   - *Mechanism:* Purely analytic (Taylor coefficients of $\xi$ in a mapped domain), evaluating identical continuous positivity.

5. **Mertens' Conjecture (Historical)**
   - *Statement:* $|M(x)| < \sqrt{x}$.
   - *Type:* **Implies RH (but False).**
   - *Mechanism:* A discrete sum whose bounded growth forces the analytic continuation of $\zeta(s)^{-1}$.

6. **Farey Sequence Criteria (Franel-Landau)**
   - *Statement:* The sum of absolute deviations of the Farey sequence of order $n$ from uniform distribution is $O(n^{1/2+\epsilon})$.
   - *Type:* **Equivalent to RH.**
   - *Mechanism:* Discrete formulation of the zero-free region via Möbius inversion.

### The Landscape Finding
Every single mathematically valid, currently known, purely discrete criterion that does not overclaim (like Mertens) is **proven to be strictly equivalent to RH**. There is no known discrete property $Q$ that implies RH unconditionally without being mathematically equivalent to RH.
