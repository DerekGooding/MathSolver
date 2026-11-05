# Paper 4: Dual Structural Approaches: Calogero–Moser Dissipative Dynamics and Superabundant Sieve Rigidity

## Overview
This directory contains the manuscript, reference bibliography, and formal documentation for **Paper 4**:
*Dual Structural Approaches: Calogero–Moser Dissipative Dynamics and Superabundant Sieve Rigidity*.

Paper 4 analyzes **two independent structural mathematical frameworks** relevant to the zero dynamics of the Riemann zeta function and extremal divisor bounds:

1. **Approach 1 (Spectral / Hydrodynamics):**
   - Establishes the exact auxiliary trace identity $\operatorname{Tr}(\mathbf{L}^2) = \sum_j \dot{x}_j^2 + \sum_{j \ne k} \frac{4}{(x_j - x_k)^2}$ along the logarithmic zero flow of the de Bruijn–Newman deformation.
   - Proves forward dissipation $\frac{d}{dt}\operatorname{Tr}(\mathbf{L}^2) \le 0$ in the isolated two-particle sector ($\frac{d}{dt}\operatorname{Tr}(\mathbf{L}^2) = -128/r^4 < 0$) and formalizes the cyclic three-body identity $\sum_{\mathrm{cyc}} \frac{1}{(x_1-x_2)(x_1-x_3)^3} \ge 0$ in Lean 4.
   - Analyzes the backward collapse horizon $\tau^*(r_0) = r_0^2/8$ for isolated pairs, and proves that backward collision cannot be precluded by one-dimensional discrete exterior lattice forces alone.
   - Verified in Lean 4: [`CalogeroMoserLax.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/CalogeroMoserLax.lean).
   - Python Certifiers: [`calogero_moser_energy_barrier_cert.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/verification/calogero_moser_energy_barrier_cert.py), [`paper4_red_team_falsification.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/verification/paper4_red_team_falsification.py).

2. **Approach 2 (Arithmetic / Extremal Numbers):**
   - Connects Guy Robin's (1984) Proposition 1 (infinitely many Colossally Abundant counterexamples if RH fails) and Akbary & Friggstad's (2009) minimal counterexample reduction with Alaoglu & Erdős (1944) structural bounds.
   - Rigorously certifies Robin's inequality for all Colossally Abundant (CA) numbers with parameter $x_1 \le 2.0\times 10^{20}$, confirming a certified negative margin $M_{\mathrm{CA}} \le -8.21227 \times 10^{-13}$.
   - **Open Problem Identification:** Evaluates the $\{2, 3\}$-exponent deviation allowance $\Delta_{\mathrm{SA}} \le 3.63798 \times 10^{-12}$. The net worst-case bound yields a positive residual margin deficit:
     $$M_{\mathrm{CA}} + \Delta_{\mathrm{SA}} = +2.81675 \times 10^{-12} > 0.$$
     Consequently, extension of the certification from CA numbers to general Superabundant (SA) numbers is identified as the open **$\{2, 3\}$-Deviation Closure Problem**.
   - Verified in Lean 4: [`SuperabundantSieve.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/SuperabundantSieve.lean).
   - Python Certifier: [`superabundant_rigidity_cert.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/verification/superabundant_rigidity_cert.py).

3. **Red-Teaming & Falsification Suite:**
   - [`paper4_red_team_falsification.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/verification/paper4_red_team_falsification.py): Audits unphysical vs physical velocities, sub-equilibrium gap blowup horizons, classical superabundant ground truth (5040 to $10^7$), exponent boundary perturbations, and the 202-particle lattice collapse simulation. All tests passed.

---

## Machine-Checked Formal Verification

All algebraic reductions and interval certifications are formalized and verified in the Lean 4 proof assistant across **2,163 verified jobs** with **0 errors, 0 `sorry`, and 0 custom axioms**.

```powershell
cd research\LeanVerifier
lake build
```
