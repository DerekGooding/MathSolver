# VEGA_WINDOW_AUDIT.md

## Phase 15: Combine with Vega's Explicit Window

**Target:** Vega, version 13 (May 2026). "An Explicit Window for Hypothetical Colossally Abundant Counterexamples..."

### The Vega Claim
Vega derives an effective interval for CA counterexamples:
$$ N_k \le n < N_k^{Y_k} $$
where $N_k$ is the primorial and $Y_k \to 1^+$. Vega identifies the fractional-part sum $F(\epsilon) = \sum \{x_q(\epsilon)\} \log q$ as the remaining obstruction, noting that the distance from $n$ to the primorial is governed by this sum.

### Synthesis with the Fractional Phase Decomposition
Our analysis in `FRACTIONAL_PHASE_DECOMPOSITION.md` rigorously confirms Vega's decomposition. 
We derived exactly:
$$ \log n = S(\epsilon) - F(\epsilon) - \theta(P) $$
Because $S(\epsilon)$ can be analytically expanded, the distance from $n$ to the primorial (which has size $\theta(P)$) is entirely modulated by the fractional part sum $F(\epsilon)$. 

### Can the window eliminate counterexamples?
Vega's window correctly identifies that CA numbers are very close to primorials asymptotically (since $Y_k \to 1$). 
However, to *eliminate* the counterexample, one would have to prove that $F(\epsilon)$ is bounded in a way that prevents $R(n)$ from reaching the Zimov band. 
Because we proved in `PHASE_CORRELATION.md` that $F(\epsilon)$ is perfectly governed by independent random variables converging to $\frac{1}{2} \theta(P)$, $F(\epsilon)$ behaves exactly as smoothly and predictably as the generic analytic envelope expects. It does not provide the massive, jagged arithmetic deviations required to break the analytic progression of a zero-induced Mertens oscillation.

**Conclusion:** Vega's window is a rigorous geometric restatement of the fractional-part decomposition. It correctly identifies $F(\epsilon)$ as the arithmetic component. However, our Fourier/Diophantine analysis proves that $F(\epsilon)$ equidistributes smoothly. Because it equidistributes smoothly, it cannot magically prevent an analytically driven RH violation.
