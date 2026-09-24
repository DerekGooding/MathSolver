# TEMPEREDNESS_VS_PURITY.md

## Phase 12: Temperedness Versus Purity

We must formally distinguish two often-conflated concepts in the Langlands program: Temperedness and Purity.

### Temperedness (The Automorphic Theorem)
Temperedness is a condition on the local representations (the Satake parameters) of an automorphic representation. The Generalized Ramanujan Conjecture asserts that cuspidal automorphic representations are locally tempered.
- **What it controls:** It forces the eigenvalues of the local Hecke operators to have absolute value exactly 1 (suitably normalized).
- **Does it prove RH?** No. As shown for $\zeta(s)$, the local parameters can be perfectly tempered ($\alpha_p = 1$) while the global $L$-function possesses (hypothetical) off-line zeros. Temperedness is a local-to-global compatibility condition, not a global spectral bound.

### Purity (The Geometric Theorem)
Purity is a condition on the eigenvalues of the global Frobenius operator acting on the étale cohomology of a variety over a finite field.
- **What it controls:** Deligne proved that for smooth projective varieties over $\mathbb{F}_q$, the eigenvalues of the global Frobenius on $H^i$ have absolute value exactly $q^{i/2}$.
- **Does it prove RH?** Yes. Because the global $L$-function of the variety is exactly the characteristic polynomial of this global Frobenius operator, bounding its eigenvalues directly bounds the global analytic zeros.

### The Missing Number-Field Link
For number fields, the Langlands program successfully provides the analogue of Temperedness. It completely lacks the analogue of Purity. There is no known global geometric operator (no "number field Frobenius" acting on a "number field cohomology") whose characteristic polynomial is the completed Riemann zeta function.
Therefore, calling Generalized Ramanujan the "automorphic RH" is a severe category error. Ramanujan bounds the local factors, but it cannot prevent those factors from interacting analytically to produce an off-line global zero.

**Verdict:** The transfer bridge from $GL(n)$ to $GL(1)$ fails because $GL(n)$ only supplies Temperedness, whereas $\zeta(s)$ requires Purity.
