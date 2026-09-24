# THETA_INTEGRATION.md

## Phase 10: Exact Prime-Counting Decomposition

We have reduced $F_k$ to the integration identity:
$$ F_k = \int_2^P \theta(t) K(t) dt - \sum_{m \ge 2} \theta(Q_m) $$
where $K(t) = -x'_t(\epsilon)$.

### Smooth vs Discrepancy Split
Write $\theta(t) = t + E_\theta(t)$.
$$ F_k = \left( \int_2^P t K(t) dt - \sum_{m \ge 2} Q_m \right) + \left( \int_2^P E_\theta(t) K(t) dt - \sum_{m \ge 2} E_\theta(Q_m) \right) $$

Let the leading geometric smooth term be $F_{smooth}$. 
As derived in `PRIME_THRESHOLD_CURVES.md`, $F_{smooth} \sim c \frac{P}{\log P}$.

The error term is $F_{error} = \int_2^P E_\theta(t) K(t) dt$.
What is the size of this error unconditionally?
Even with the worst unconditional bound $E_\theta(t) \ll t \exp(-c \sqrt{\log t})$, integration against the kernel $K(t) \approx \frac{\log P}{t \log^2 t}$ yields an error on the order of $\frac{P}{\log P} \exp(-c \sqrt{\log P})$.
This is asymptotically *smaller* than the smooth leading term $F_{smooth}$.

### The Unconditional Asymptotic
This implies that $F_k$ has an *unconditional* asymptotic:
$$ F_k = c \frac{P}{\log P} + o\left(\frac{P}{\log P}\right) $$
This completely resolves the order of magnitude of $F_k$ without requiring the Riemann Hypothesis! The exact integration identity suppresses the prime discrepancy strongly enough that generic PNT bounds are sufficient to establish the leading order of $F_k$.
