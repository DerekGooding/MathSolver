# CYCLE68_LARGE_VALUES.md

## Large-Value Distribution Scaling (Phase 6 & 11)

### Guth-Maynard Revisited
The Guth-Maynard 2026 bound on the level sets $E_X(V) = \{\tau: P_X(\tau) > V\}$ implies that the prime polynomial is rarely large. 
By integrating the layer-cake representation $\int \Gamma_L(m_X(V)) dV$, we confirmed that the theoretical maximum of the weighted integral $\eta_X(L)$ decays. 

### The Asymptotic Scaling Limits
If we vary the relationship $X = e^{cL}$ (Phase 11):
1. **Regime A (Weil Scaling):** $X = e^{2L}$. The ratio $R \sim 1/L$.
2. **Regime B (Small Primes):** $X$ fixed, $L \to \infty$. The ratio $R \to 1$. Because $L$ is huge, the test function bandwidth is tiny ($1/L$), and the spatial interval is vast. The shifts $\log n$ are negligible compared to $L$, so the overlap is $1 - \frac{\log n}{2L} \to 1$.
3. **Regime C (Massive Primes):** $X \gg e^{2L}$. For primes where $\log p > 2L$, the overlap is exactly zero. The ratio drops sharply to $0$.

The Guth-Maynard bound perfectly predicts the $1/L$ penalty because the dominant contribution to the integral comes from the "bulk" of primes near $X$, where the large values are exponentially rare and the spatial overlap is vanishingly small.
