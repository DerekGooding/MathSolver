# PURITY.md

## Phase 6: Purity is the Riemann Hypothesis

For a curve over $\mathbb{F}_q$, the "Purity Theorem" (proven by Weil, generalized by Deligne) states that the eigenvalues $\alpha_i$ of Frobenius on $H^1$ satisfy exactly:
$$ |\alpha_i| = q^{1/2} $$

### The Arithmetic Translation
If $\zeta(s) = \det(1 - \Phi q^{-s} \mid H^1)$, then a zero of $\zeta(s)$ occurs when the determinant vanishes, meaning $q^s$ is an eigenvalue of $\Phi$.
Therefore, an arithmetic purity theorem for $\operatorname{Spec}\mathbb{Z}$ would state that the eigenvalues $\rho$ satisfy:
$$ |\text{eigenvalue}| \sim q^{\Re(\rho)} \implies \Re(\rho) = 1/2 $$

**Important Implication:** "Purity for $\operatorname{Spec}\mathbb{Z}$" is not a theorem *that would imply* RH. Purity for $\operatorname{Spec}\mathbb{Z}$ **is** literally the Riemann Hypothesis. They are identical statements translated through the dictionary $s = \log_q(\alpha)$.

### The Weight/Purity Gap
Because Purity *is* RH, asking "Does an arithmetic purity theorem exist?" is identical to asking "Is RH proven?"
To prove Purity for $\mathbb{F}_q$, Deligne used the intersection positivity on $X \times X$ (Hodge Index Theorem). To prove Purity for $\mathbb{Z}$, we would need intersection positivity on $\operatorname{Spec}\mathbb{Z} \times_{\mathbb{F}_1} \operatorname{Spec}\mathbb{Z}$. 

**Conclusion:** Arithmetic purity is currently missing. It is the exact mathematical obstacle. Stating that "an arithmetic purity theorem would prove RH" is a tautology; the actual question is whether the *geometric prerequisites* (Hodge Index Theorem) for proving purity exist independently for $\mathbb{Z}$.
