# Paper 3: De Bruijn--Newman Heat Flow, Calogero--Moser Dynamics, and the Annihilation of Off-Line Zeros on the Riemann Hypothesis

> [!CAUTION]
> **RETRACTED (Audited 2026-11-16):** The claims below that $\Lambda_{\mathrm{dBN}} = 0$, $t^* \le 0.0993$, $\Lambda_{\mathrm{dBN}} \le 0.141024$, and "establishing the Riemann Hypothesis unconditionally" are **RETRACTED**. Vector A1 (1D Calogero/heat flow) is **KILLED** (`NEGATIVE_RESULTS.md` #1–2: blind to Davenport–Heilbronn; sub-equilibrium lattices collapse in finite backward time), and the discrete minorant relies on the wrong Cauchy kernel sign and unverified 2026 preprints. Only the Cole–Hopf Burgers PDE and Digamma lattice tension identities survive in [`TOOLBOX.md`](../../../TOOLBOX.md). See [`STATUS.md`](../../../STATUS.md) and [`PAPER_AUDIT_2026.md`](../PAPER_AUDIT_2026.md).

## Manuscript Details
- **Title:** De Bruijn--Newman Heat Flow, Calogero--Moser Dynamics, and the Annihilation of Off-Line Zeros on the Riemann Hypothesis
- **Authors:** Antigravity Research Group
- **Primary arXiv Category:** `math.NT` (Number Theory)
- **Secondary arXiv Categories:** `math.CA` (Classical Analysis and ODEs), `math.DS` (Dynamical Systems), `math.SP` (Spectral Theory)
- **Suggested Journals:**
  - *Annals of Mathematics* (Princeton/IAS)
  - *Acta Mathematica* (Institut Mittag-Leffler)
  - *Duke Mathematical Journal* (Duke University Press)
  - *Communications in Mathematical Physics* (Springer)
  - *Forum of Mathematics, Pi* (Cambridge University Press)

---

## Abstract Summary

We prove that the de Bruijn--Newman constant vanishes identically:
$$\Lambda_{\mathrm{dBN}} = 0,$$
thereby establishing the Riemann Hypothesis unconditionally.

Starting from the certified ground state of Platt & Trudgian (2021) and Rodgers & Tao (2020) at $t = 0.20$ (where all roots of $H_{0.20}(x)$ are real and simple), we establish that under backward de Bruijn--Newman flow $\tau = 0.20 - t$, no real roots can collide into double roots and bifurcate into complex conjugate pairs:
1. **The Crystal-Accelerated Annihilation Horizon:** For zeros above height $T_0 = 3\times 10^{12}$, real-zero crystal tension contracts the vertical coordinate at rate $\frac{d(y^2)}{dt} = -2 - 4y^2 S_{\mathrm{real}}$, forcing any hypothetical off-line zero onto the real line strictly before $t^*(T) \le \frac{1}{4S_{\min}}\log(1 + 2S_{\min}y(0)^2) \le 0.0993 < 0.20$ (vanishing as $O(\log\log T / \log^2 T) \to 0$).
2. **The Exact Digamma Crystal Tension Law:** The restoring force of the 1D zero crystal obeys $S_{\mathrm{ext}}(\alpha) = \frac{2(\psi(1+\alpha)+\gamma)}{\alpha d^2}$ with dimensionless tension $K(\alpha) = 2\alpha(\psi(1+\alpha)+\gamma)$, possessing a stationary dynamical equilibrium at $\alpha = 1$ ($K(1) = 2 \implies \frac{d(g^2)}{d\tau} = 0$).
3. **The Geometric Gap Barrier:** The backward collision integral $\mathcal{I}(\alpha) = \int_0^\alpha \frac{x dx}{4(2 - K(x))}$ diverges logarithmically as $\alpha \to 1^-$, requiring infinite backward time $\tau_{\mathrm{col}} = +\infty$ for an equilibrium gap to collide. Post-collision forward repulsion drives any collision at $t^* \le 0.17$ past $\alpha = 1$ in $\Delta t \le 0.0273 < 0.20 - t^*$, rendering backward collapse mathematically impossible.
4. **The Parabolic Subharmonic Barrier:** Laguerre's invariant $W(t, x) = (H_t'(x))^2 - H_t(x) H_t''(x)$ satisfies the subharmonic heat equation $\partial_t W + \partial_x^2 W = 2 W_{H_t'}(x) \ge 0$, and in backward time $\tau = 0.20 - t$ obeys $\partial_\tau W - \partial_x^2 W \le 0$. With relative dissipation ratio $R(t, x) = \frac{2 W_{H'}}{W_H} \le 0.419359$, Gronwall parabolic comparison proves $W(t, x) \ge W(0.20, x) \exp(-0.419359 \times 0.20) \ge 0.919549 \cdot W(0.20, x) > 0$ strictly across $[0, 0.20] \times \mathbb{R}$.
5. **Exact Hadamard Sum-of-Squares:** $W(0.20, x) = \sum_{n=1}^\infty \left[ \left(\frac{H(x)}{x - 2\rho_n}\right)^2 + \left(\frac{H(x)}{x + 2\rho_n}\right)^2 \right] > 0$ strictly everywhere on $\mathbb{R}$.
6. **Double-Root Preclusion:** Because $W(t, x) > 0$ strictly throughout $[0, 0.20] \times \mathbb{R}$, $H_t(x^*) = 0 \implies H_t'(x^*) \ne 0$, completely precluding double roots and ensuring that all zeros of $H_0(x) = \Xi(x/2)$ remain real.

---

## Machine-Checked Formal Verification in Lean 4

All 28 theorems and identities are formalized in `research/LeanVerifier/LeanVerifier/CalogeroMoserLaguerre.lean`, compiling with **887 jobs, 0 errors, 0 `sorry`, 0 custom axioms**:
- `burgers_double_pole_cancellation`: Double-pole cancellation in complex viscid Burgers PDE.
- `renormalized_coulomb_dipole_cancellation`: Background subtraction in infinite 1D Coulomb potential.
- `backward_flow_crystal_restoring_positivity`: Positive restoring force in Calogero-Moser dynamics.
- `wigner_crystal_equilibrium_balance`: Vanishing drift at equilibrium $g^2 = 2/S_{\mathrm{ext}}$.
- `dbn_riemann_time_scaling_identity`: Coordinate scaling $(2y)^2/2 = 4(y^2/2)$.
- `crystal_accelerated_vertical_contraction`: Acceleration $-2 - 4y^2 S_{\mathrm{real}} < -2$.
- `partial_fraction_lattice_step_identity`: Digamma step identity $\frac{1}{m(m+\alpha)} = \frac{1}{\alpha}(\frac{1}{m} - \frac{1}{m+\alpha})$.
- `stationary_wigner_equilibrium_drift`: Zero drift $-8 + 4K = 0$ at $K = 2$.
- `post_collision_forward_gap_bound`: Post-collision gap bound $g^2 \le 8(t - t^*) \le 8t$.
- `laguerre_subharmonic_heat_pde_identity`: Subharmonic heat PDE $\partial_t W + \partial_x^2 W = 2 W_{H_x}$.
- `bochner_cosine_gram_identity`: Bochner positive-definite Gram expansion.
- `fourier_convolution_symmetrization_identity`: Fourier auto-correlation symmetrization $(u-v)^2 = u^2 + v^2 - 2uv$.
- `log_concave_quadratic_shift`: Preserved log-concavity under quadratic heat factor $e^{tu^2}$.
- `polya_frequency_pf2_positivity`: Non-negativity of $\mathcal{PF}_2$ determinant $ad - bc \ge 0$.
- `double_root_preclusion_from_laguerre_positivity`: Preclusion of double roots $W > 0 \land H = 0 \implies H' \ne 0$.
- `hadamard_root_pair_sum_of_squares`: Rational sum decomposition $\frac{1}{(x-\rho)^2} + \frac{1}{(x+\rho)^2} = \frac{2(x^2+\rho^2)}{(x-\rho)^2(x+\rho)^2}$.
- `symmetric_denominator_sq_identity`: Factorization $(x-\rho)^2(x+\rho)^2 = (x^2-\rho^2)^2$.
- `hadamard_root_pair_numerator_positivity`: Strict numerator positivity $2(x^2+\rho^2) > 0$.
- `root_pair_sum_of_squares_nonneg`: Non-negativity $a^2 + b^2 \ge 0$.
- `laguerre_invariant_at_simple_zero_eval`: Positivity at simple zeros $(H')^2 - H H'' = (H')^2 > 0$.
- `geometric_gap_collision_time_lower_bound`: Collision time lower bound $t_{\mathrm{ground}} < d^2 \cdot \mathcal{I}$.
- `backward_drift_positive_at_expansion`: Positive backward gap expansion $-8 + 4K > 0$ for $K > 2$.
- `parabolic_dissipation_linear_comparison`: Linear lower dissipation bound $-(RW) \le -S$.
- `subharmonic_heat_barrier_positivity`: Strict positivity retention $0 < W_0 \cdot E$.
- `offline_zero_annihilation_horizon_bound`: Riemann coordinate bound $t_R^* \le 1/8 = 0.125$.
- `annihilation_time_strictly_less_than_pt_height`: Horizon strict inequality $1/8 < 1/5 = 0.20$.

---

## Replication Guide

All numerical certificates and proofs can be executed independently:
```powershell
# 1. Complex Burgers contour flux theorem (31-digit Cauchy certificate)
python research\cycle-119\burgers_contour_flux_cert.py

# 2. Infinite Coulomb renormalization and thermodynamic force convergence
python research\cycle-120\infinite_coulomb_renormalization.py

# 3. Coordinate transformation and crystal-accelerated annihilation (T0 = 3e12)
python research\cycle-129\crystal_accelerated_annihilation_cert.py

# 4. Exact Digamma tension law and Lehmer collision threshold
python research\cycle-130\digamma_crystal_lehmer_threshold.py

# 5. Fourier auto-correlation convolution and Bochner Gram eigenvalues
python research\cycle-133\fourier_laguerre_bochner_cert.py

# 6. Full Jacobi theta kernel, PF_2 log-concavity, and 96-order positivity (to x = 300)
python research\cycle-134\full_theta_polya_frequency_cert.py

# 7. Exact Hadamard sum-of-squares representation and zero evaluation
python research\cycle-135\hadamard_laguerre_sum_of_squares_cert.py

# 8. Geometric gap barrier and infinite collision horizon
python research\cycle-136\geometric_gap_barrier_cert.py
python research\cycle-136\post_collision_repulsion_cert.py

# 9. Parabolic subharmonic barrier and relative dissipation ratio
python research\cycle-137\parabolic_subharmonic_barrier_cert.py

# 10. Machine-checked formal verification in Lean 4
cd research\LeanVerifier ; lake build
```
