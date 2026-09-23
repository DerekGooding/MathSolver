# COMPUTATIONAL_LOG.md

## Phase 15: Finite-Field Control

To verify the mathematical inputs to the Grothendieck-Deligne framework, a script was executed to compute the Frobenius eigenvalues of an explicit elliptic curve over a finite field.

**Script:** `experiments/cycle33/finite_field_curve.py`
**Object:** Curve $E: y^2 = x^3 + 2x + 3$ over $\mathbb{F}_{97}$.

### Execution Output
```text
=== COMPUTATIONAL EXPERIMENT: FINITE FIELD CONTROL ===
Goal: Compute Frobenius eigenvalues for an explicit curve over F_q and verify the Riemann Hypothesis (Purity) for it.
Curve E: y^2 = x^3 + 2x + 3 over F_97
Number of rational points N_p = 100
Trace of Frobenius a_p = -2
Hasse-Weil Bound: 2*sqrt(p) = 19.6977
Is |a_p| <= 2*sqrt(p)? True
Discriminant of characteristic polynomial: -384
Frobenius Eigenvalue 1 (alpha): (-1+9.797958971132712j)
Frobenius Eigenvalue 2 (beta):  (-1-9.797958971132712j)

Magnitude of alpha: 9.84885780
Magnitude of beta:  9.84885780
Expected sqrt(p):   9.84885780

Result: PURITY VERIFIED. |alpha_i| = sqrt(q). The Riemann Hypothesis for this curve is true.
```

### Interpretation
Over a finite field, the trace of Frobenius $a_p$ dictates the polynomial characteristic. Because $a_p$ is bounded by $2\sqrt{q}$ (a direct consequence of the Castelnuovo-Severi intersection inequality on $E \times E$), the roots of the polynomial are forced into a complex conjugate pair whose magnitude is strictly $\sqrt{q}$. 

This confirms that intersection-theoretic positivity is the strict, rigorous mechanism forcing the exact magnitude of the roots. Translating this to $\operatorname{Spec}\mathbb{Z}$ inherently demands an independent positivity proof for an analogous 2D arithmetic intersection pairing.
