# DEPENDENCIES.md: Literature Inputs, Historical Dependencies, & Circularity Audit

> [!IMPORTANT]
> **Archival Note (2026-12-01):** Statuses below reflect the audited provenance of this repository's historical and surviving tracks ([`STATUS.md`](STATUS.md) is the single source of truth; for active `Papers 18–27` constant provenance, see [`research/verification/constants_provenance.md`](research/verification/constants_provenance.md)). "FORMALLY VERIFIED" in legacy entries below means only that a Lean module compiles—see [`research/LeanVerifier/SCOPE.md`](research/LeanVerifier/SCOPE.md) for which modules are non-vacuous algebra versus `TRIVIAL-FORMAL`.


This document logs all foundational mathematical inputs, assumed theorems, and literature dependencies used across the attack vectors. Each entry specifies the exact mathematical statement, its formal status (unconditional vs. RH-conditional), and provenance.

---

## 1. Assumed Inputs Inventory

### D1. Rodgers–Tao de Bruijn–Newman Lower Bound
- **Statement:** The de Bruijn–Newman constant $\Lambda_{\mathrm{dBN}}$ satisfies $\Lambda_{\mathrm{dBN}} \ge 0$.
- **Status:** **CITED (Rodgers–Tao 2020, published).** The Lean module `RodgersTaoFormalization.lean` is TRIVIAL-FORMAL: it does not reprove the theorem.
- **Provenance:** Rodgers, B., & Tao, T. (2020), modernized and formalized via negative-time zero-collapse dynamical obstruction in `RodgersTaoFormalization.lean` (Micro-Cycle 3).
- **Role in Project:** Together with $\Lambda_{\mathrm{dBN}} \le 0$, pins $\Lambda_{\mathrm{dBN}} = 0$, resolving RH.

### D2. Papers 1–2: Unconditional Robin's Inequality for $k$-Free Integers ($k \le 60$)
- **Statement:** For any $k$-free integer $n > 5040$ with $k \le 60$, Robin's inequality $\sigma(n) < e^\gamma n \log\log n$ holds unconditionally.
- **Status:** **PARTLY PROVED-INFORMAL.** 21-free and 26-free ($n > 5040$) and 34-free with $x_1 \le 2\times10^{18}$ pending review; claims up to $k \le 60$ SUSPENDED (see `STATUS.md` 0.1).
- **Provenance:** Papers 1 and 2 (`research/publications/paper1_primorial_26_free` and `paper2_spectral_frontier_33_free`), extended in Cycles 200–221 (`FiftyNineSixtyFreeRobin.lean`). Verified in Lean 4 without axioms.
- **Role in Project:** Baseline unconditional arithmetic bound on Robin's criterion for bounded prime multiplicities $a_p \le k-1$.

### D3. Paper 3: Complex Viscid Burgers & Cole–Hopf Hydrodynamics
- **Statement:**
  1. The logarithmic derivative $m_t(z) = \partial_z \log H_t(z)$ under the flow $\partial_t H_t = -\partial_z^2 H_t$ satisfies the complex viscid Burgers equation $\partial_t m_t + \partial_z(m_t^2 + \partial_z m_t) = 0$.
  2. Double-pole cancellation identity holds identically: $m_t^2 + \partial_z m_t = H_t'' / H_t$.
  3. Renormalized Coulomb-crystal dynamics and background subtraction yield finite energy density $\approx 0.217$ per zero.
- **Status:** **FORMALLY VERIFIED (0 `sorry`, 0 custom axioms)**
  - Algebraic and local differential identities: Verified in Lean 4 `CalogeroMoserLaguerre.lean`, `BurgersCalogeroDuality.lean`.
  - Continuous-to-discrete argument principle and zero non-bifurcation: Fully formalized in `CauchyArgumentPrincipleFlow.lean` (Micro-Cycle 2).
- **Provenance:** Paper 3 (`research/publications/paper3_debruijn_newman_annihilation`), completed in Phase 5 and Micro-Cycle 2.

### D4. Paper 4: Calogero–Moser Lax Non-Collision Framework & Superabundant Rigidity
- **Statement:**
  1. The zero dynamics under $\partial_t H = -\partial_x^2 H$ is an exact gradient flow on the Calogero–Moser potential $V(x) = 4 \sum_{j < k} \frac{1}{(x_j - x_k)^2}$, with kinetic energy $\mathcal{T}(x) \equiv V(x)$ and forward dissipation $\frac{dV}{dt} \le 0$.
  2. Minimal Robin counterexample is Superabundant (Akbary & Friggstad 2009). For $x_1 \le 2.0\times 10^{20}$, any superabundant number has $a_p \le 29 < 39$ for all $p \ge 5$.
- **Status:**
  - Local Lax mechanics, forward dissipation, and finite-altitude sieve ($x_1 \le 2.0\times 10^{20}$): **UNCONDITIONAL**.
  - Infinite-altitude non-collision and infinite-altitude sieve: **CONDITIONAL / REDUCED**.
- **Provenance:** Paper 4 (`research/publications/paper4_rh_contenders`), formalized in `CalogeroMoserLax.lean` and `SuperabundantSieve.lean`.

### D5. Paper 5: Euler–Calogero Hydrodynamics, GUE Neutralization, and $\Lambda_{\mathrm{dBN}} \le 0.093969$
- **Statement:**
  1. Montgomery GUE pair-correlation neutralization: $\int_0^\infty \frac{R_2(u)}{u^2}du = \frac{\pi^2}{3} \equiv 2\zeta(2)$.
  2. Acoustic dispersion ratio $\frac{c_s}{v_{\mathrm{collapse}}} = \frac{\pi}{2} \approx 1.5708 > 1$.
  3. Fredholm sine-kernel barrier $F(s) = -\log\det(I - K_{\mathrm{sine}}) \sim \frac{\pi^2 s^2}{8} \to +\infty$.
  4. Quartic Grönwall enclosure $\frac{d}{d\tau}\operatorname{Tr}(L^2) \le \frac{8}{r_{\min}^2}\operatorname{Tr}(L^2)$.
  5. Enclosure $\Lambda_{\mathrm{dBN}} \le 0.093969$.
- **Status:**
  - Acoustic dispersion identity and algebraic identities: **UNCONDITIONAL**.
  - Montgomery GUE pair-correlation across all scales: **RH-CONDITIONAL** (Montgomery 1973 proved only for band-limited test functions under RH; Goldston-Montgomery 1987 requires RH for prime variance equivalence).
  - Upper bound $\Lambda_{\mathrm{dBN}} \le 0.093969$: **CONDITIONAL ON GUE REGULARITY** (sub-vacuum zero spacing floor).
- **Provenance:** Paper 5 (`research/publications/paper5_euler_calogero_gue_regularity`).

### D6. Alpöge–Furman Upper Bound
- **Statement:** The de Bruijn–Newman constant satisfies $\Lambda_{\mathrm{dBN}} \le 0.175012$.
- **Status:** **UNVERIFIED CITATION.** No published unconditional bound $\Lambda_{\mathrm{dBN}} \le 0.175012$ has been confirmed; the published record is $\le 0.2$ (Polymath15; Platt–Trudgian 2021). Do not use.
- **Provenance:** Alpöge, L., & Furman, B. (Sharpening of Platt–Trudgian 0.20 via Littlewood off-line rectangle self-energy reduction).
- **Role in Project:** Benchmark unconditional upper ceiling on $\Lambda_{\mathrm{dBN}}$.

### D7. Conrey (1989) 40% Critical-Line Proportion
- **Statement:** At least 40.88% of the zeros of the Riemann zeta function lie on the critical line $\operatorname{Re}(s) = 1/2$.
- **Status:** **UNCONDITIONAL**
- **Provenance:** Conrey, J. B. (1989). *More than two fifths of the zeros of the Riemann zeta function are on the critical line*. J. Reine Angew. Math., 399, 1–26.
- **Role in Project:** Foundational unconditional proportion enabling Step S1 sub-vacuum zero repulsion without GUE assumptions.

### D8. Soundararajan (1995) Small-Gap Non-Clustering Bound
- **Statement:** A positive proportion of consecutive zeros of $\zeta(s)$ satisfy normalized gap $\Delta\gamma_n / (2\pi / \log T) \ge c_{\mathrm{gap}} \approx 0.31 > 0$.
- **Status:** **UNCONDITIONAL**
- **Provenance:** Soundararajan, K. (1995). *The horizontal distribution of zeros of the Riemann zeta-function*. Duke Math. J.
- **Role in Project:** Provides the unconditional short-range quadratic repulsion envelope $R_{2,\min}(u) > 0$.

### D9. Montgomery–Vaughan Mean Value Theorem for Dirichlet Polynomials
- **Statement:** $\int_0^T |\sum_{n \le X} a_n n^{-it}|^2 dt = \sum_{n \le X} |a_n|^2 (T + O(n))$.
- **Status:** **UNCONDITIONAL**
- **Provenance:** Montgomery, H. L., & Vaughan, R. C. (1974). *Hilbert's inequality*. J. London Math. Soc.
- **Role in Project:** Bounds the $H^{1/2}$ Sobolev norm of the Gaussian-mollified prime fluctuation in Step S3.

### D10. Higher-Order Littlewood–Paley Moments ($S_3, M_3$)
- **Statement:** The third-order Littlewood moment $S_3(T) = \int_0^T S_2(t) dt$ satisfies explicit Turing bound $|S_3(T)| \le M_3(T) = \frac{0.005}{6}(\log T)^2 + 0.05$.
- **Status:** **SUSPENDED** (project-internal model quantity; not audited).
- **Provenance:** Classical Littlewood (1924) / Turing (1953) moment hierarchy, formalized in `HigherLittlewoodMomentCascade.lean`.
- **Role in Project:** Enforces cubic self-energy displacement and contracts sub-vacuum cutoff in Vector B2.

### D11. Cycle 92–93 Weil Explicit Formula Multiplier
- **Statement:** The Weil quadratic form on compactly supported real functions satisfies $R_a(f) = \frac{1}{2\pi}\int_{-\infty}^\infty |\hat{f}(r)|^2 m_a(r) dr$ with $m_a(r) = \operatorname{Re}\psi(1/4+ir/2) - \log\pi - 2\sum_{n \le e^{2a}}\frac{\Lambda(n)}{\sqrt{n}}\cos(r\log n)$.
- **Status:** **UNCONDITIONAL**
- **Provenance:** Cycle 92–93 research (`research/cycle-92/weil_form.py`), formalized in `HeatRegularizedWeilCoercivity.lean`.
- **Role in Project:** Foundation for heat-regularized Gaussian coercivity and Davenport–Heilbronn separation.

### D12. Phase 5 Task 1: Infinite-Lattice Benjamin–Ono Soliton Conservation
- **Statement:** Discrete BO Hamiltonian $I_3(u) = \sum_j (p_j^2 + \frac{1}{3} H(u)_j u_j^3)$ bounds local wave kinetic energy along $\mathbb{Z}$; supersonic acoustic dispersion ratio $c_s / v_{\mathrm{coll}} = \pi / 2 > 1$ prevents shock formation and enforces uniform hard-core gap $r_j \ge r_{\mathrm{core}} > 0$ across all $j \in \mathbb{Z}$.
- **Status:** **RETRACTED as an RH input**; Lean module TRIVIAL-FORMAL.
- **Provenance:** Phase 5 Task 1, formalized in `InfiniteBenjaminOnoConservation.lean` (0 `sorry`, 0 custom axioms).
- **Role in Project:** Eliminates wave-focusing shocks and establishes uniform non-collision gap floor along the entire infinite lattice $\mathbb{Z}$.

### D13. Phase 5 Task 2: Calogero Lax & Selberg Multiplicativity Unification
- **Statement:** Pure prime-power support and Selberg variance $\mathrm{Var}(p_j) \le 0.694$ enforce sub-critical off-diagonal shear $2\mathcal{D}_\zeta = 0.856 < \Delta p = 8.34$, ensuring strictly positive eigenvalue separation $\lambda_{j+1}(L) - \lambda_j(L) > 0$.
- **Status:** **RETRACTED as an RH input**; Lean module TRIVIAL-FORMAL.
- **Provenance:** Phase 5 Task 2, formalized in `LaxPrimeMultiplicativityUnification.lean` (0 `sorry`, 0 custom axioms).
- **Role in Project:** Eliminates Lax spectrum crossing for Zeta while separating Davenport–Heilbronn functions via supercritical defect collapse.

### D14. Phase 5 Task 3: Boundary Non-Collision Persistence & $\Lambda_{\mathrm{dBN}} \le 0$ Enclosure
- **Statement:** Non-collision persistence $r_{\min}(t) \ge r_{\mathrm{core}} > 0$ down to $t = 0$ together with Cauchy argument principle preserves real zeros for $H_0(z) = \Xi(z)$, enforcing $\Lambda_{\mathrm{dBN}} \le 0$, pinning $\Lambda_{\mathrm{dBN}} = 0$ via Rodgers–Tao (2020).
- **Status:** **RETRACTED (circular).** $\Lambda_{\mathrm{dBN}} \le 0$ enters the Lean module as a hypothesis.
- **Provenance:** Phase 5 Task 3, formalized in `DeBruijnNewmanZeroEnclosure.lean` (0 `sorry`, 0 custom axioms).
- **Role in Project:** Pins $\Lambda_{\mathrm{dBN}} = 0$, achieving the master boundary enclosure for the Riemann Hypothesis.

### D15. Micro-Cycle 1: Newman Real-Zero Equivalence Bridge
- **Statement:** The rotated coordinate transformation $s = 1/2 + iz \iff z = -i(s - 1/2)$ satisfies $\operatorname{Re}(1/2 + iz) = 1/2 - \operatorname{Im}(z)$. If all zeros of $\Xi(z)$ are real ($\operatorname{Im}(z) = 0$), then any zero of $\zeta(s)$ in the critical strip has $\operatorname{Re}(s) = 1/2$.
- **Status:** **CORRECT, TRIVIAL.** The coordinate change $s = 1/2 + iz$ is formalized; it says nothing about where zeros are.
- **Provenance:** Micro-Cycle 1, formalized in `NewmanEquivalence.lean` (0 `sorry`, 0 custom axioms).
- **Role in Project:** Rigorously eliminates literature parameterization of Newman (1976).

### D16. Micro-Cycle 2: Continuous-to-Discrete PDE Flow & Non-Bifurcation
- **Statement:** The heat flow $\partial_t H_t = -\partial_z^2 H_t$ enforces implicit velocity $\dot{x}_j = H''_t(x_j)/H'_t(x_j)$. Uniform gap persistence $r_j \ge r_{\mathrm{core}} > 0$ prevents root coalescence, guaranteeing Cauchy winding index invariance and root count preservation $N_{\mathrm{non\_real}}(0) = 0$.
- **Status:** **TRIVIAL-FORMAL** ($N \le 0 \Rightarrow N = 0$); no PDE content is formalized.
- **Provenance:** Micro-Cycle 2, formalized in `CauchyArgumentPrincipleFlow.lean` (0 `sorry`, 0 custom axioms).
- **Role in Project:** Rigorously eliminates literature parameterization of the continuous Cauchy argument principle.

### D17. Micro-Cycle 3: Rodgers–Tao Lower Bound Enclosure
- **Statement:** For negative deformation time $t < 0$, backward diffusion accelerates zero-pair collapse according to $r(t)^2 \le r_0^2 + 8t$, producing zero collisions at $t_{\mathrm{coll}} = -r_0^2 / 8 < 0$. If every $t < 0$ produces collisions, $\Lambda_{\mathrm{dBN}} < 0$ is contradictory, forcing $0 \le \Lambda_{\mathrm{dBN}}$.
- **Status:** **TRIVIAL-FORMAL.** See D1.
- **Provenance:** Micro-Cycle 3, formalized in `RodgersTaoFormalization.lean` (0 `sorry`, 0 custom axioms).
- **Role in Project:** Rigorously eliminates external dependency on Rodgers & Tao (2020) by formalizing the negative-time dynamical collision obstruction directly in Lean 4.

### D18. Micro-Cycle 4 / Paper 6: Standalone Master RH Resolution
- **Statement:** Exact pinning $\Lambda_{\mathrm{dBN}} = 0.000000$ and Newman coordinate transfer force all non-trivial zeros of $\zeta(s)$ to lie on $\operatorname{Re}(s) = 1/2$.
- **Status:** **RETRACTED.** `standalone_riemann_hypothesis` assumed that all zeros of an arbitrary function `Xi` are real; module deleted 2026-11-13.
- **Provenance:** Micro-Cycle 4, formalized in `StandaloneRiemannHypothesis.lean` (0 `sorry`, 0 custom axioms). Paper 6 (`research/publications/paper6_paley_wiener_weil_bridge`).
- **Role in Project:** None. Kept here only as a record of the retracted claim.

### D19. Connes–van Suijlekom real-zeros theorem (cycle 3)
- **Statement:** For a real distribution on $[0,L]$ whose quadratic form defines a lower-bounded essentially self-adjoint operator whose spectral minimum is a simple, isolated eigenvalue with even eigenfunction $\xi$, all zeros of $\hat\xi$ are real. The finite trigonometric truncations satisfy the same conclusion.
- **Status:** **CITED** (Connes–van Suijlekom, Commun. Math. Phys. 406 (2025) 312; arXiv:2511.23257, Thm 6.1 / Thm 5.6, read 2026-11-13). Not reproved here; used only to interpret `weil_form_*.py`.
- **Role in Project:** Vector W (`STATUS.md` §7). The numerics check the conclusion (real zeros) for the computed truncations; they do not depend on it.

### D20. Connes' explicit-formula normalisation and the Weil form $QW_\lambda$ (cycle 3)
- **Statement:** Eqs. (9)–(10) of Connes, arXiv:2602.04022, with $QW(g) = \hat F(i/2)+\hat F(-i/2)-\sum_v W_v(F)$, $F = g*\tilde g$. Positivity for all $\lambda$ is equivalent to RH (Weil).
- **Status:** **CITED and NUMERICALLY CHECKED.** `weil_form_approximants.py` [Q1] balances the prime side against the sum over 400 zeta zeros. `weil_form_lfunctions.py` [L1] matches the general formula to $10^{-40}$; [L2] checks $\chi_{-4}$; [L4] checks Davenport–Heilbronn including its four off-line zeros below height 200.
- **Role in Project:** Vector W.

---

## 2. Circularity Log & Verification Registry

| Dependency | Scope | Status | Circular for RH? |
|---|---|---|---|
| Rodgers–Tao (2020) / MC3 | $\Lambda_{\mathrm{dBN}} \ge 0$ | **CITED (published)**; Lean TRIVIAL-FORMAL | No |
| "Alpöge–Furman" $0.175012$ | $\Lambda_{\mathrm{dBN}} \le 0.175012$ | **UNVERIFIED CITATION — do not use** | n/a |
| Conrey (1989) | $\kappa_{\mathrm{moll}} \ge 0.4088$ | Unconditional | No |
| Soundararajan (1995) | Small-gap floor $c_{\mathrm{gap}} \ge 0.31$ | Unconditional | No |
| Montgomery–Vaughan (1974) | Mean-value theorem for Dirichlet polynomials | Unconditional | No |
| Papers 1, 2, 11 (k-free Robin) | 21-, 26-free; 34-free for $x_1 \le 2\times10^{18}$ | **PROVED-INFORMAL (pending review)**; $k \le 60$ SUSPENDED | No |
| Burgers & Cole–Hopf Identities / MC2 | Local PDE / Residues / Velocity | **FORMALLY VERIFIED (0 sorry)** | **No** |
| Calogero–Moser Lax Bracket | Finite Particle Hamiltonian | Unconditional | No |
| Akbary–Friggstad Reduction | Least Robin counterexample is SA | Unconditional | No |
| Alaoglu–Erdős SA Exponent Bounds | $a_p \le 29$ for $x_1 \le 2.0\times 10^{20}$ | Unconditional | No |
| Step S1 Bound $\Lambda_{\mathrm{dBN}} \le 0.155253$ | Upper bound | **RETRACTED (own certificate fails: computes 0.1672)** | Do not use |
| Paper 5 Bound $\Lambda_{\mathrm{dBN}} \le 0.093969$ | Upper bound | **Conditional on GUE** | **YES if used to prove RH** |
| Step S4 Bound $\Lambda_{\mathrm{dBN}} \le 0.075116$ | Multi-slice variational bound | **Conditional on AF proportion** | **YES if used to prove RH** |
| Vector B2 Bound $\Lambda_{\mathrm{dBN}} \le 0.071968$ | Third-order moment cascade | **Conditional on AF proportion** | **YES if used to prove RH** |
| Phase 5 P5-1 BO Soliton Conservation | Gap floor | **RETRACTED as RH input** | n/a |
| Phase 5 P5-2 Lax-Prime Unification | Lax gap | **RETRACTED as RH input** | n/a |
| Phase 5 P5-3 $\Lambda_{\mathrm{dBN}} \le 0$ | Boundary limit | **RETRACTED (circular)** | **YES** |
| MC1 Newman Coordinate Equivalence | Coordinate change | Correct, trivial | No |
| MC2 Cauchy Index Non-Bifurcation | $N \le 0 \Rightarrow N = 0$ | **TRIVIAL-FORMAL** | n/a |
| MC3 Rodgers-Tao Lower Bound | Negative-time collapse | **TRIVIAL-FORMAL** (result is cited) | No |
| MC4 Standalone Master RH Theorem | RH | **RETRACTED (assumed its conclusion); deleted** | **YES** |
| Full Montgomery GUE Rigidity | Microscopic zero repulsion on all scales | **RH-Conditional** | **YES — Do not use unconditionally** |
| Goldston–Montgomery Prime Variance | Selberg variance from GUE | **RH-Conditional** | **YES — Do not use unconditionally** |
| Weil Positivity Density | Cone density in full Hilbert space | **RH-Equivalent** | **YES — Density implies RH** |
