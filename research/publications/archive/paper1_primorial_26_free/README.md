# Paper 1: Boundary-Jump Cancellation, Explicit Zero Bounds, and Robin's Inequality for 26-Free Integers

## Manuscript Details
- **Title:** Boundary-Jump Cancellation, Explicit Zero Bounds, and Robin's Inequality for 26-Free Integers
- **Authors:** Antigravity Research Group
- **Primary arXiv Category:** `math.NT` (Number Theory)
- **Secondary arXiv Category:** `math.CA` (Classical Analysis and ODEs)
- **Suggested Journals:**
  - *Mathematics of Computation* (AMS)
  - *The Ramanujan Journal* (Springer)
  - *Journal of Number Theory* (Elsevier)
  - *Integers: Electronic Journal of Combinatorial Number Theory*

## Key Theoretical Results
1. **The Boundary-Jump Cancellation Principle:** Proves exact $O(1/p_N)$ cancellation between the Mertens product jump and $\log\log\vartheta(p_N)$, bypassing the $1/(2\log p_N)$ penalty.
2. **The 21-Free Theorem:** Proves Robin's inequality unconditionally for all $21$-free integers using solely the lemmas in Morrill & Platt (2021).
3. **The 26-Free Theorem:** Combines boundary-jump cancellation with $\psi_1(t)$ integration by parts to prove Robin's inequality unconditionally for all $26$-free integers $n > 5040$ ($g_B(p_N; 26) = 0.9999999983 < 1$).
4. **Exact Sharpness at $p_N$:** Proves that under RH, $R_{27}(p_N\#) > e^\gamma$, establishing that $26$-free is the exact theoretical limit of the fixed-$p_N$ pivot method.
5. **Colossally Abundant Horizon to $10^{17}$:** 5,000-box derivative certificate verifying $\log G(n_\varepsilon) < 0$ for all CA numbers up to $x_1 \le 10^{17}$ ($n \le 10^{4.34 \times 10^{16}}$ digits).

## Reproducibility Commands
To re-run the 60-digit interval arithmetic certification scripts for Paper 1:
```powershell
python research\cycle-100\audit_26_free.py
python research\cycle-100\derivative_certificate.py
python research\cycle-100\t_free_optimality.py
```

To re-verify the formal Lean 4 proofs:
```powershell
cd research\LeanVerifier
lake build
```
Theorems formalizing Paper 1:
- `RobinCriterion.lean`: `boundary_jump_cancellation_identity`, `master_robin_identity_algebra`, `w_weight_derivative_numerator_positive`, `w_weight_derivative_identity`, `sole_planat_case_b_reduction`.
