# CA_PARAMETERIZATION.md

## Phase 1: Reconstructing CA Optimization Exactly

A Colossally Abundant (CA) number $n$ maximizes the functional:
$$ F_\epsilon(n) = \frac{\sigma(n)}{n^{1+\epsilon}} = \prod_{p^a || n} \frac{p^{a+1}-1}{p^a(p-1)} \cdot p^{-a\epsilon} $$

### Exact Local Optimization
To maximize this product globally, we independently maximize the contribution of each prime $p$. 
Let $f_p(a) = \frac{p^{a+1}-1}{p^a(p-1)} p^{-a\epsilon}$.
We transition from exponent $k-1$ to $k$ when $f_p(k) \ge f_p(k-1)$.
$$ \frac{p^{k+1}-1}{p^k(p-1)} p^{-k\epsilon} \ge \frac{p^k-1}{p^{k-1}(p-1)} p^{-(k-1)\epsilon} $$
$$ \frac{p^{k+1}-1}{p(p^k-1)} \ge p^\epsilon \implies \epsilon \le \frac{\ln\left(\frac{p^{k+1}-1}{p^{k+1}-p}\right)}{\ln p} $$

Let $F(p, k) = \frac{\ln((p^{k+1}-1)/(p^k-1))}{\ln p} - 1$. 
Wait, the standard CA epsilon parameter is:
$$ \epsilon_{p,k} = \frac{\ln((p^{k+1}-1)/(p^k-1))}{\ln p} $$
Because $a_p(\epsilon)$ is exactly the number of values $k \ge 1$ such that $\epsilon_{p,k} \ge \epsilon$.

### The Structural Ordering
Since $\epsilon_{p,k}$ is strictly decreasing in $k$ for fixed $p$, and strictly decreasing in $p$ for fixed $k$, it guarantees that:
1. $a_2 \ge a_3 \ge a_5 \dots \ge a_{p_k} \ge 1$.
2. The exponents taper down gradually in "tiers".
3. The support consists exactly of all primes $p$ where $\epsilon_{p,1} \ge \epsilon$. Since $\epsilon_{p,1} = \frac{\ln(p+1)}{\ln p} \approx \frac{1}{p \ln p}$, the largest prime $p_k \approx \exp(1/\epsilon)$. 

**Conclusion:** The CA structure is not an arbitrary choice. It is the absolute optimal prime-exponent distribution for pushing divisor sums to their theoretical maximum against a polynomial penalty $n^\epsilon$.
