# CYCLE56_LAGARIAS.md

## The Lagarias Arithmetization and Level Hierarchy

### Phase 1 & 2: Removing the Transcendentals
The Lagarias criterion states RH is equivalent to $\sigma(n) \le H_n + e^{H_n} \log H_n$ for all $n \ge 1$.
To build a Diophantine representation without immediately falling into generic Turing compilation, we must replace the transcendental functions $e^x$ and $\log x$ with purely rational bounding functions.
Since $\sigma(n)$ is an exact integer, we only need a rational bound $R(n)$ such that $|e^{H_n} \log H_n - R(n)| < 1/n$. 
This allows us to write the strict integer relation:
$n \cdot \sigma(n) \le n \cdot H_n + \lfloor n \cdot R(n) \rfloor$.
While this preserves some arithmetic structure, the calculation of $\lfloor n \cdot R(n) \rfloor$ requires defining rational sequence limits within Diophantine logic.

### Phase 3 & 4: The Finite Witness Hierarchy
1. **Level 1:** $\exists n: \sigma(n) > H_n + e^{H_n} \log H_n$.
2. **Level 2:** $\exists n: \sigma(n) > H_n + R_k(n)$, where $R_k(n)$ is a Padé approximant.
3. **Level 3 (The Obstruction):** To Diophantine-encode $R_k(n)$, we must encode exponential growth (since $H_n$ grows logarithmically, we are effectively computing double exponentials). 

The only known purely algebraic way to encode exponential growth over $\mathbb{Z}$ is via the solutions to Pell's equation $x^2 - d y^2 = 1$. The moment we introduce Pell equations to encode the growth of $R(n)$, we introduce auxiliary variables $x, y, d$ whose geometric relationship to $\sigma(n)$ is completely synthetic. The Lagarias arithmetic structure is destroyed.
