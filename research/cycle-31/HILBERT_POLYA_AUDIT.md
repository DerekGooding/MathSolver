# HILBERT_POLYA_AUDIT.md: Audit of Candidate Frameworks

## Summary Table

| Framework | Operator | Hilbert space | Self-adjoint? | Spectrum=ζ zeros? | Independent? |
| --------- | -------- | ------------- | ------------- | ----------------- | ------------ |
| **Berry-Keating** | $H = \frac{1}{2}(xp+px)$ | $L^2(\mathbb{R})$ or cutoff | Yes (if generic cutoff) | **No** (generic spectrum) | Yes |
| **Berry-Keating (Arithmetic)** | $H = xp$ with arithmetic BCs | Unknown / Formal | **No** (requires RH to be self-adjoint) | Yes (by definition) | **No** (circular BCs) |
| **Connes (1999)** | Generator of scaling group | Adele class space $L^2$ | **No** (absorption only) | Yes (as absorption) | Yes |
| **Connes (Emission)** | Restriction to cutoff space | Cutoff space | **Yes (assumes RH)** | Yes | **No** (Positivity = RH) |
| **Bost-Connes** | System Hamiltonian $H$ | Fock space over primes | Yes | **No** (Spect = $\log n$) | Yes |
| **Connes-Consani (Scaling)**| Dirac-type operator on $\mathbb{F}_1$ | Forms on scaling site | Formal | Trace = Explicit F. | **No** (Metric is Weil form)|
| **De Branges** | Generator on reproducing kernel space | de Branges Hilbert spaces | Yes (if space exists) | Yes (if limits hold) | **No** (Existence of space = RH) |

## Critical Assessment
A successful independent proof requires "Yes" in the final three columns. 

No entry achieves this. The fundamental trade-off is:
- If the operator and Hilbert space are defined independently of RH (e.g., naive $xp$, Bost-Connes), the spectrum does not equal the Riemann zeros.
- If the spectrum is forced to equal the Riemann zeros (Connes' emission operator, arithmetic $xp$ models, de Branges), proving the positivity of the inner product or the self-adjointness of the boundary conditions is mathematically identically equivalent to proving RH.
