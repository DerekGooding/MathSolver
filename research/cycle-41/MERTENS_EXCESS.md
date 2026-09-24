# MERTENS_EXCESS.md

## Phase 6: Mertens Excess Decomposition

We can now cleanly decompose the Robin failure condition: $R(n) \ge e^\gamma$.
Taking the logarithm:
$$ \ln I(n) - \ln \ln \ln n \ge \gamma $$

Using $I(n) = M(p_k) / C(n)$, where we assume CA numbers have contiguous support (so $M(n) = M(p_k)$):
$$ \ln M(p_k) - \ln C(n) - \ln \ln \ln n \ge \gamma $$

Define the Mertens Excess: $E(x) = \ln M(x) - \gamma - \ln \ln x$.
Substitute $\ln M(p_k) = E(p_k) + \gamma + \ln \ln p_k$:
$$ E(p_k) + \ln \ln p_k - \ln C(n) - \ln \ln \ln n \ge 0 $$

### The Exact Balance
The structural barrier reduces entirely to the sign of this term:
$$ \text{Defect} = E(p_k) - \ln C(n) + \left( \ln \ln p_k - \ln \ln \ln n \right) $$
- **$\ln C(n)$:** The CA correction factor (strictly positive, but approaches 0 asymptotically).
- **Logarithmic Drift:** $\ln \ln p_k - \ln \ln \ln n$. Since $\ln n \approx \theta(p_k) \approx p_k$, this drift term evaluates to $\ln \ln p_k - \ln \ln(p_k) \approx 0$. 
- **$E(p_k)$:** The Mertens oscillation.

**Conclusion:** The Robin inequality is exactly the statement that the Mertens oscillation $E(p_k)$ must be bounded above by the CA correction factor $\ln C(n)$ plus the logarithmic drift. Because $\ln C(n)$ approaches zero, $E(p_k)$ must essentially be strictly negative or bounded by microscopic decay. The problem reduces exclusively to bounding the PNT error term on the CA support sequence.
