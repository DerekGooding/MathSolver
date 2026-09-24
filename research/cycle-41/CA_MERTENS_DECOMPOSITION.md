# CA_MERTENS_DECOMPOSITION.md

## Phase 15: Mertens Oscillation vs CA Correction

Can one prove $|E(p_k)| < C_{CA}(p_k)$?

### The Asymptotic Scales
- **The Mertens Oscillation:** $E(p_k)$ oscillates based on the zeros of $\zeta(s)$. Unconditionally, the prime number theorem error bound (e.g., Korobov-Vinogradov) ensures $E(x) = O(\exp(-c (\ln x)^{3/5} (\ln \ln x)^{-1/5}))$. If RH is false, $E(p_k)$ will oscillate with amplitude $\Omega(p_k^{-1/2+\delta})$.
- **The CA Correction:** $\ln C(n) = \sum \ln(1 - p^{-(a_p+1)})^{-1} \approx \sum p^{-(a_p+1)}$. 
For CA numbers, $p^{-(a_p+1)} \approx \epsilon / p \approx \frac{1}{p_k \ln p_k p}$. 
Summing this yields $\ln C(n) \approx \frac{1}{p_k}$. 

### The Ultimate Defeat
If RH is false, the Mertens excess oscillation $E(p_k)$ can have a positive spike of size $p_k^{-1/2+\delta}$.
The CA structural correction is bounded by $p_k^{-1}$.
Because $p_k^{-1/2+\delta} \gg p_k^{-1}$ for large $p_k$, the CA structural correction is *mathematically incapable* of suppressing a Mertens oscillation. The structural correction is asymptotically obliterated by the analytic error. 

**Conclusion:** We have definitively mapped the seam where the structural shell fails. The arithmetic information (the finite prime exponents) decays as $1/p_k$. The analytic information (the prime gaps caused by off-line zeros) decays as $1/p_k^{1/2-\delta}$. The analytic noise is larger than the arithmetic signal.
