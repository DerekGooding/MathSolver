# Memorial Archive: Superseded & Dead-End Manuscripts (Papers 1–17)

> [!CAUTION]
> **DO NOT SUBMIT OR CITE UNCONDITIONALLY.**
> Every manuscript in this directory (`paper1` through `paper17`) is permanently archived.
> - **Papers 1, 2, 11** are **superseded** by the active manuscript [`../paper18_robin_height/`](../paper18_robin_height/).
> - **Papers 3–10 and 12–17** are **retracted / broken dead ends** preserved here as a permanent memorial of failed RH attack mechanisms so future work never repeats them.
>
> See [`../../../STATUS.md`](../../../STATUS.md) (single source of truth), [`../../../NEGATIVE_RESULTS.md`](../../../NEGATIVE_RESULTS.md), and [`../PAPER_AUDIT_2026.md`](../PAPER_AUDIT_2026.md).

---

## Catalog of Dead Ends & Why Each Failed

### Group A: Superseded Robin's Inequality Drafts (Absorbed into Paper 18)

| Archived Folder | Original Claim | Why Archived |
| :--- | :--- | :--- |
| [`paper1_primorial_26_free/`](paper1_primorial_26_free/) | Robin's inequality for 26-free $n > 5040$ and CA $x_1 \le 10^{17}$ | Valid proof, but **strictly superseded by Paper 18** ($x_1 \le 2.65\times 10^{22}$ and **43-free**). Boundary-jump cancellation and fixed-$p_N$ sharpness under RH are preserved in [`../../../TOOLBOX.md`](../../../TOOLBOX.md). |
| [`paper2_spectral_frontier_33_free/`](paper2_spectral_frontier_33_free/) | 33/34-free ($x_1 \le 2\times 10^{18}$), un-smoothing barrier at $4.7\times 10^{18}$, Weil Gram eigenvalues | Robin bounds **superseded by Paper 18**; the "barrier at $4.7\times 10^{18}$" was an artefact of pointwise un-smoothing (Paper 18 reaches $2.65\times 10^{22}$ without un-smoothing); missing `.bib`/`.tex` refs. Quartet Gram eigenvalues $\lambda_\pm$ preserved in [`../../../TOOLBOX.md`](../../../TOOLBOX.md). |
| [`paper11_robin_crossover_sharpness/`](paper11_robin_crossover_sharpness/) | Combined 21/26/34-free + $4.7\times 10^{18}$ crossover | **Superseded by Paper 18**; contains undefined `\tail` macro, 4 corrupted BibTeX entries, and a monotonicity sign error in `lem:monotonicity`. |

---

### Group B: 1D Heat Flow, Calogero–Moser & Cauchy-vs-Coulomb Sign Bugs (Papers 3, 4, 5, 6, 9)

| Archived Folder | Attempted Mechanism | Fatal Dead End (Do Not Repeat) |
| :--- | :--- | :--- |
| [`paper3_debruijn_newman_annihilation/`](paper3_debruijn_newman_annihilation/) | Backward de Bruijn–Newman flow $\partial_t H = -\partial_x^2 H$, Laguerre subharmonic barrier, discrete minorant $\Lambda \le 0.141024$ | **1. Davenport–Heilbronn blindness (T1):** Pure 1D heat/Calogero flows apply identically to DH functions, whose real zeros *do* collide.<br>**2. Sub-equilibrium collapse:** Zero gaps $r_0 < \sqrt{6/\pi^2}d \approx 0.7797d$ collapse in finite backward time ($\tau^* \approx 0.038$).<br>**3. Kernel sign bug:** Replaced signed Stieltjes Coulomb kernel $(u^2-y^2)/(u^2+y^2)^2$ with positive Cauchy kernel $1/(u^2+4y^2)$. |
| [`paper4_rh_contenders/`](paper4_rh_contenders/) | (1) Calogero gradient dissipation; (2) Superabundant (SA) $\{2,3\}$-deviation integer programming | **(1) 1D flow killed** by T1 & finite-time collapse.<br>**(2) SA closure contradicted** by `paper4_red_team_falsification.py` (`residual_deficit > 0`), uses wrong CA exponent cutoff $\lfloor\log x_1/\log p\rfloor$, imports quarantined certs, and is redundant with Robin (1984) Prop. 1. |
| [`paper5_euler_calogero_gue_regularity/`](paper5_euler_calogero_gue_regularity/) | Montgomery GUE pair-correlation continuum regularization ($\Lambda \le 0.093969$) | **1. Circularity:** Montgomery's theorem assumes RH and bounded Fourier support.<br>**2. Kernel sign bug & failed cert:** Integrates positive Cauchy kernel; certificate (`subvacuum_fredholm_stieltjes_cert.py`) failed its own assertion and is quarantined. |
| [`paper6_paley_wiener_weil_bridge/`](paper6_paley_wiener_weil_bridge/) | Staircase minorant ($\Lambda \le 0.124791$), Burgers phase exclusion, deformed Weil matrix | **1. Double-counting & Cauchy sign bug** in staircase minorant.<br>**2. Circularity in Pillar 2:** Assumes global strip positivity $v_\sigma(t) > 0$ (which is equivalent to RH).<br>**3. Toy truncation in Pillar 3:** $21\times 21$ matrix with primes capped at $e^8$. |
| [`paper9_fundamental_antiderivative_turan_closure/`](paper9_fundamental_antiderivative_turan_closure/) | $K=50$ staircase ($\Lambda \le 0.101842$) and high-bandwidth Turán cluster scanning ($\Omega \in [250,500]$) | **1. Staircase retracted** (double-counting + Cauchy sign flaw).<br>**2. Pillar 3 code bug:** Sets $L = 10\pi/\Omega \le 0.126 < \log 2$, so the prime matrix `P` in Python is **identically zero** (`P == 0`), omitting the $O(e^{\Omega/2})$ prime comb. |

---

### Group C: Circular Operator Reformulations & Prime-Comb Omissions (Papers 7, 8, 10)

| Archived Folder | Attempted Mechanism | Fatal Dead End (Do Not Repeat) |
| :--- | :--- | :--- |
| [`paper7_hermite_biehler_phase_flow/`](paper7_hermite_biehler_phase_flow/) | Hermite–Biehler minimum principle ($v_\sigma > 0$), Paley–Wiener coercivity, Keiper–Li polynomial bound | **1. Vector A circularity:** $v_\sigma(t)$ has a $-\infty$ pole at any off-line zero $\beta_0 > 1/2$, so harmonic minimum principle assumes RH.<br>**2. Vector B prime-comb cap:** Python caps primes at $e^{12}$ while claiming $\Omega = 100$.<br>**3. Vector C circularity:** $|\mathcal{E}_n(\Lambda)| = O(n\log n)$ is equivalent to RH; without RH, alternating prime sums cancel at scale $O(e^n)$. |
| [`paper8_euler_kronecker_de_branges_unification/`](paper8_euler_kronecker_de_branges_unification/) | Infinite Bohr–Kronecker torus $L^2(\mathbb{T}^\infty)$ transition, de Branges Wronskian, universal spectral stability | **1. Measure-zero gap:** Haar-a.s. convergence on $\mathbb{T}^\infty$ for $\sigma > 1/2$ does not imply non-vanishing along the measure-zero Kronecker line $\theta_p = t\log p$.<br>**2. False single-product claim (`thm:dh_cancellation`):** Beurling prime systems have a single Euler product and off-line zeros.<br>**3. Prime-comb omission** in Set 4 ($P_{\mathrm{prime}} = 81.1/\Omega$ heuristic vs $O(e^{\Omega/2})$). |
| [`paper10_spectral_operator_theory/`](paper10_spectral_operator_theory/) | Krein difference-of-squares kernel, finite-rank $PW_\Omega$ projection, Möbius–Mellin defect $D_{\mathrm{dist}}(F)$, Cayley $\Theta_M$ | **1. Circularity & trivial infimum in §5:** Defines $\Delta_{\mathrm{NB}}(F) = \inf_{A,B>0} 4\delta_0^2/(AB) \equiv 0$, and sets $\delta_0(\zeta)=0$ (assuming RH).<br>**2. Parameter & fake-zero bug in §4:** Mixes $\Omega=(10,5)$ with $(20,10)$, omits prime comb at $T=60$, and Python uses smooth von Mangoldt approximations instead of Odlyzko zeros.<br>**3. Incomplete quadratic form in §3:** Evaluates single quartet on $w_\perp$ while dropping exterior zeros and prime comb. |

---

### Group D: Krein–Blaschke Homotopy & Turán Derivative Descent Chain (Papers 12–17)

| Archived Folder | Attempted Mechanism | Fatal Dead End (Do Not Repeat) |
| :--- | :--- | :--- |
| [`paper12_krein_blaschke_homotopy/`](paper12_krein_blaschke_homotopy/) | Strip-holomorphic notch filter $N_{k,L}(u)$ & boundary homotopy $D_M = M\xi + \xi'$ | **1. False off-line amplification (Thm 3.2):** $\widehat{W}_{\mathrm{notch}}(i\delta_0) \approx -1.775 < 0$ is *negative* (not amplified $>4.76\times 10^7\times$); Python Suite 2 evaluates an unrelated exponential.<br>**2. Unproved hypotheses:** Assumes simple zeros on $\sigma=1/2$ and Lehmer-free concavity $f\cdot f'' < 0$. |
| [`paper13_coincident_krein_homotopy_conservation/`](paper13_coincident_krein_homotopy_conservation/) | Coincident-pole Krein kernel $\Omega_+=\Omega_-$ and 4-sided rectangle conservation $N_{\mathrm{off}}(\xi) = N_{\mathrm{off}}(\xi') + N_{\mathrm{Lehmer}}(f)$ | **1. Broken top boundary (Prop 4.4):** Requires $\operatorname{Re}(\xi'/\xi) > 0$ on $[1/2, \sigma_R]\times\{T\}$, which vanishes identically at $\sigma=1/2$ and has no existence proof as $T\to\infty$.<br>**2. Blind to arithmetic (T1):** Holds as bookkeeping for DH functions without excluding off-line zeros. |
| [`paper14_derivative_anomalies_turan_descent/`](paper14_derivative_anomalies_turan_descent/) | Turán positivity $\Delta_1 > 0 \implies N_{\mathrm{Lehmer}}=0$, Gauss–Lucas contraction, and Ki's theorem | **1. Unproved $\Delta_1 > 0$:** Claims $\Delta_1(t) > 0$ globally without proof (checking only $t\in[10,40]$).<br>**2. Omitted off-line zeros in Thm 3.2:** Drops off-line zeros from $\operatorname{Re}(\xi'/\xi)$ when arguing $\delta_{\max}(\xi') < \delta_{\max}(\xi)$.<br>**3. Misapplication of Ki (2006):** Ki proves *all but finitely many* zeros of $\xi^{(k)}$ are real, not $N_{\mathrm{off}}(\xi^{(K)}) = 0$ globally. |
| [`paper15_hadamard_turan_quadratic_contraction/`](paper15_hadamard_turan_quadratic_contraction/) | Hadamard–Turán duality $\Delta_1/f^2 = S_{\mathrm{lat}}(0) - 2/\delta_0^2$ and finite-step horizon $K^*$ | **1. Ignores horizontal zero drift (Thm 3.2):** Solves $\operatorname{Im}(\Xi'/\Xi)(\gamma_0+i\delta_1)=0$ while ignoring $\operatorname{Re}(\Xi'/\Xi)(\gamma_0+i\delta_1)\ne 0$ ($\gamma_1 \ne \gamma_0$).<br>**2. Static lattice fallacy (Thm 4.1):** Treats $S_{\mathrm{lat}}(0)$ as constant across differentiation steps $k$. |
| [`paper16_multiplicative_turan_poisson_contraction/`](paper16_multiplicative_turan_poisson_contraction/) | Multiplicative Turán split $\Delta_1(AZ)$ and Poisson $O(\log T)$ derivative horizon | **Uniform crystalline lattice fallacy (Thm 4.1):** Replaces actual zeta zeros with uniform spacing $\gamma_m = (m-1/2)d$, which fails near Lehmer pairs where $S_{\mathrm{lat}}(y) \sim M/y^2 \gg \pi/(dy)$. |
| [`paper17_capstone_finite_horizon_homotopy_rh/`](paper17_capstone_finite_horizon_homotopy_rh/) | Stationary-phase diagonal coherence $I_{\mathrm{diag}}^{(k)}(t) \ge M_k/t > 0$ closing backward homotopy for RH | **Catastrophically false stationary-phase lower bound (Lemma 6.4):** Claims the tail $\eta \in [\frac{1}{4t}, \xi]$ has non-negative mean; in reality it cancels the $[0, \frac{1}{4t}]$ main term almost completely (even for $\Phi(u) = e^{-u^2}$). By Stirling's formula, $|\Delta_1(t)| = O(t^4 e^{-\pi t/2}) \ll M_0/t$. Suite 4 checks 8 discrete points on a toy model, not 50-digit intervals. |
