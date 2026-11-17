# Draft Cover Note for Expert Review (Paper 19)

**Manuscript:** *Canonical Scale-Free Decomposition, Path-Graph Shift Norms, and Unconditional Infinite-Dimensional Resolution of Connes' Step 1 for Restricted Weil Operators* (`weil_connes_step1.pdf`)

## Summary for Referee

This manuscript presents four self-contained theorems on the spectral theory of Weil's quadratic form $QW_x$ restricted to $L^2([-\frac{\log x}{2}, \frac{\log x}{2}])$, independently of whether RH or GRH holds as $x \to \infty$:

1. **Universal Scale-Free Logarithmic Dirichlet Operator ($\mathcal{E}_0$):** Under unitary dilation onto $[-1/2, 1/2]$ and the closed-form identity $\int_0^L (u^{-1}-\operatorname{csch}u)\,du + \log\tanh(L/2) = \log(L/2)$, we split the pure-Archimedean Weil operator into a $\log(1/(2\pi e^\gamma L))I$ shift, the $L$-independent Dirichlet operator $\mathcal{E}_0$, a bounded smooth convolution $\mathcal{K}_\phi(L)$, and the rank-1 pole projection $P_L$.
2. **Unconditional Continuum Resolution of Connes' Step 1 on $x \in (1, 2]$:** Loewner monotonicity on $L^2_{\mathrm{odd}}$ and $c_0^\perp$ plus a rank-1 $(0,0)$-entry Loewner comparison proves positivity, simplicity, and evenness (the hypotheses of Connes–van Suijlekom Theorem 6.1) for every real $x \in (1, 2]$.
3. **Path-Graph Shift Norm Theorem & Discrete Cutoffs ($x=2..5$ for $\zeta$, $x=2,3,5,7$ for $L(s,\chi_{-4})$):** Exact fiberwise bound $\|T_u\|_{\mathrm{op}} = 2\cos(\pi/(\lceil L/u\rceil + 1))$ coupled with fifth-order signed boundary-derivative tail laws and Feshbach–Schur / Courant–Fischer reductions.
4. **Beurling–Deny Morse Index 1 & Aronszajn–Krein Secular Thresholds:** Rank-1 pole decomposition explains the sharp omitted-prime positivity breakdown thresholds $x_c(S)$ and strict even-sector parity dominance.

No claim is made toward resolving RH/GRH in the asymptotic limit $x \to \infty$. All supporting Hilbert-space/SOS reductions are formally verified in Lean 4 (`WeilFormReduction.lean`, zero `sorry`, standard axioms only), and all spectral bounds reproduce in one command via `code/reproduce.py`.
