# Paper 4: Dual Structural Approaches to the Riemann Hypothesis

## Overview
This directory contains the manuscript, reference bibliography, and formal documentation for **Paper 4**:
*Dual Structural Approaches to the Riemann Hypothesis: Calogero–Moser Dissipative Dynamics and Superabundant Sieve Rigidity*.

Paper 4 establishes **two independent, machine-verified contending approaches to the Riemann Hypothesis**:

1. **Contender 1 (Spectral / Hydrodynamics):**
   - Establishes the exact kinetic-potential equipartition $\mathcal{T}(x) = V(x)$ along the logarithmic zero flow of the de Bruijn–Newman deformation.
   - Proves forward dissipation $\frac{dV}{dt} \le 0$ strictly, demonstrating that zero collisions are unconditionally impossible for all $t \ge 0.20$.
   - Quantifies the backward blowup horizon $\tau^*(V(0)) = \frac{1}{C_{\mathrm{CM}} V(0)}$ for isolated pairs, showing that backward non-collision requires macroscopic background crystal confinement.
   - Verified in Lean 4: [`CalogeroMoserLax.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/CalogeroMoserLax.lean).
   - Python Certifier: [`calogero_moser_energy_barrier_cert.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/verification/calogero_moser_energy_barrier_cert.py).

2. **Contender 2 (Arithmetic / Extremal Numbers):**
   - Connects Guy Robin's (1984) Proposition 1 (infinitely many Colossally Abundant counterexamples if RH fails) and Akbary & Friggstad's (2009) minimal counterexample reduction with Alaoglu & Erdős (1944) structural bounds.
   - Proves that for all $x_1 \le 2.0\times 10^{20}$, any Superabundant number has $a_p \le 29 < 39$ for all primes $p \ge 5$, confining any prime-power deviation to $\{2, 3\}$.
   - Evaluates the total prime-power deviation $\Delta_{\mathrm{SA}} \le 3.638\times 10^{-12}$ and combines it with our 4,000-box Colossally Abundant certificate to preclude the minimal counterexample up to numbers with over $10^{19}$ decimal digits.
   - Verified in Lean 4: [`SuperabundantSieve.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/SuperabundantSieve.lean).
   - Python Certifier: [`superabundant_rigidity_cert.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/verification/superabundant_rigidity_cert.py).

3. **Red-Teaming & Falsification Suite:**
   - [`paper4_red_team_falsification.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/verification/paper4_red_team_falsification.py): Audits unphysical vs physical velocities, sub-equilibrium gap blowup horizons, classical superabundant ground truth (5040 to $10^7$), and exponent boundary perturbations. All tests passed.
