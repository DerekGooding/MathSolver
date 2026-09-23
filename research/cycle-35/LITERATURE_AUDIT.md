# LITERATURE_AUDIT.md

## Phase 16: Current Literature Audit (Discrete RH Criteria)

1. **Robin, G. (1984).** *Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann.*
   - *Status:* Established that $\sigma(n) < e^\gamma n \log \log n$ for $n > 5040$ is equivalent to RH. The foundational discrete equivalence.
2. **Lagarias, J. C. (2002).** *An elementary problem equivalent to the Riemann hypothesis.*
   - *Status:* Removed the $5040$ exception by swapping $n \log \log n$ for $H_n$. Equivalent to RH. 
3. **Nicolas, J.-L. (1983).** *Petites valeurs de la fonction d'Euler.*
   - *Status:* Established the equivalence for the Euler totient function on primorials. 
4. **Briggs, K. (2006).** *Abundant numbers and the Riemann hypothesis.*
   - *Status:* Computational verification of the Robin inequality for highly composite numbers up to $10^{10^{10}}$. Confirmed that the bound holds loosely for large numbers if RH is assumed, but numerical checks cannot rule out infinitely distant oscillations.
5. **Recent (2024-2026) Variations:**
   - Literature continues to produce variations (e.g., using Dedekind psi function, sum-of-divisors on shifted primes). 
   - *Audit Finding:* Every single published variation in the 2020s fundamentally relies on the same proof architecture: mapping the discrete sum to the Chebyshev function $\psi(x)$ and using the explicit formula. None have provided a purely discrete proof mechanism.

**Conclusion:** The literature confirms that the discrete arithmetic equivalents are well-established, but they are universally recognized by number theorists as alternative representations of the explicit formula bounds, not as independent logical pathways.
