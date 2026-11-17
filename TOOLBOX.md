# Verified Mathematical Toolbox (Audited 2026-11-16)

> [!IMPORTANT]
> **Strict Admission Rule:** Only results that are confirmed, self-contained, and actively useful for frontier mathematical work are admitted here.
> - **Single Active Frontier Paper:** [`research/publications/paper18_robin_height/`](research/publications/paper18_robin_height/) supersedes all earlier Robin drafts.
> - **Memorial of Dead Ends:** Papers 1–17 have been permanently archived in [`research/publications/archive/`](research/publications/archive/) (see [`research/publications/archive/README.md`](research/publications/archive/README.md) and [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md) Group VIII) so their dead ends are never repeated.
> - **RH Status:** The Riemann Hypothesis remains **OPEN**, and the published bounds $0 \le \Lambda_{\mathrm{dBN}} \le 0.2$ remain unchanged ([`STATUS.md`](STATUS.md)).

---

## 1. Active Frontier Manuscript (Confirmed & Self-Contained)

| Manuscript | Source & Reproduction | Status | Verified Advances Over Published Literature |
| :--- | :--- | :--- | :--- |
| **Paper 18** | [`robin_height.tex`](research/publications/paper18_robin_height/robin_height.tex)<br>[`reproduce.py`](research/publications/paper18_robin_height/code/reproduce.py) (11/11 pass) | `PROVED-INFORMAL` (candidate, pending external review) | Unconditional RI for $5040 < n \le 10^{4.728\times 10^{22}}$ ($x_1 \le 1.08872\times 10^{23}$ with MTY; $5.75899\times 10^{22}$ with $\beta<1$; published: $10^{10^{13.11}}$); **44-free** $n>5040$ (39.5% margin via 3-layer $t$-CA; 42-free via Solé–Planat; published: 21-free); global near-Robin $\exp(\min(4.384\cdot 10^{-14}, 2.5614\cdot 10^{-12}/\log\log n))$; Nicolas' inequality to $p_k \le 7.7645\times 10^{23}$; Lagarias & Kaneko–Lagarias corollaries; closed-form horizon $X_0^{\mathrm{closed}}(T)$. |

---

## 2. Explicit Multiplicative Number Theory & Robin Tools

1. **Boundary-Jump Cancellation Principle** *(Paper 18 Prop. 3.1; [`robin_tfree_independent_audit.py`](research/publications/paper18_robin_height/code/robin_tfree_independent_audit.py); Lean [`RobinCriterion.lean`](research/LeanVerifier/LeanVerifier/RobinCriterion.lean))*:
   Writing $\Delta = (\vartheta(x)-x)/x$ and $L = \log x$, the first-order Chebyshev error $\Delta/L$ cancels identically between Mertens' product (Rosser–Schoenfeld 4.20) and $\log\log\vartheta(x)$:
   $$P(x) := \sum_{p\le x}-\log(1-1/p) - \gamma - \log\log\vartheta(x) \le f(\Delta,L) + K(x) + |J(x)|, \qquad f(D,L) = \frac{D}{L} - \log\left(1+\frac{\log(1+D)}{L}\right) = O\left(\frac{D^2}{L}\right).$$
2. **Exact CA Decomposition & Prime-Square Deficit** *(Paper 18 Prop. 4.1; [`robin_ca_height_cert.py`](research/publications/paper18_robin_height/code/robin_ca_height_cert.py), [`robin_ca_height_crosscheck.py`](research/publications/paper18_robin_height/code/robin_ca_height_crosscheck.py), [`robin_arb_crosscheck.py`](research/publications/paper18_robin_height/code/robin_arb_crosscheck.py))*:
   $$\log G(N_\varepsilon) = P(x_1) + S - D \le f(\Delta, L) + K(x_1) + |J(x_1)| - S_2 - D,$$
   where $S_2 = \sum_{x_2<p\le x_1} p^{-2} \ge E_1(\log x_2) - E_1(\log x_1) - \text{Büthe/Dusart error}$ and $D \ge \log(1 + \log(1+r)/\log\vartheta(x_1))$. Overlaps the exact enumeration of all $50{,}852{,}490$ CA numbers with $x_1 \le 10^9$ ([`robin_ca_exact_enumeration.py`](research/publications/paper18_robin_height/code/robin_ca_exact_enumeration.py)).
3. **Robin's Proposition 1 Convexity Interpolation & 3-Layer $t$-CA Extremal Reduction** *(Paper 18 §5; [`robin_tca_extremal_cert.py`](research/publications/paper18_robin_height/code/robin_tca_extremal_cert.py); Lean `PROVED-FORMAL` [`RobinKFree.lean`](research/LeanVerifier/LeanVerifier/RobinKFree.lean) `robinHolds_of_chord_bound`, `tca_layer_split`, `tca_three_layer_split`)*:
   - Between consecutive CA or $t$-CA numbers $N_1 < N_2$, concavity of $\log\log u$ implies $G(n) \le \max(G(N_1), G(N_2))$.
   - Three-layer partitioning of primes of $N_\varepsilon^{(t)}$ ($t \ge 4$) at $x_3 < x_2 < x_1$ preserves $-S_2 - S_3 - D$ (with BKLNW 2021 Tables 14–15 for $\log x \ge 55$) and yields:
     $$\log G(N_\varepsilon^{(t)}) \le U(x_1) - \log\zeta(t) + \frac{2}{(t-2)x_2^{t-2}}, \qquad \sup_{x_1\ge X_{\mathrm{hi}}} U(x_1) \le 3.438\times 10^{-14} < 5.684\times 10^{-14} \le \log\zeta(44).$$
4. **Second-Order Explicit-Formula High-Zero Bound (`IBP #2`), Closed-Form Horizon (R4), & Two-Zone $\sigma$-Slicing (C2)** *(Paper 18 §§3, 7; [`robin_tfree_independent_audit.py`](research/publications/paper18_robin_height/code/robin_tfree_independent_audit.py), [`robin_zero_density_sliced_cert.py`](research/publications/paper18_robin_height/code/robin_zero_density_sliced_cert.py))*:
   - Integrating by parts twice with $t^\beta g''(t) \le x^{\beta-1} t g''(t)$ eliminates the $2\times$ high-zero slack without a $(1-\beta)^{-1}$ singularity: $|c_\rho| \le \frac{x^{\beta-1}}{|\rho||\rho-1|}\left(g(x) + \frac{L^{-1}+3L^{-2}+4L^{-3}}{T_0}\right)$.
   - Closed-form horizon ($\beta < 1$ above $T \ge 3\cdot 10^{12}$):
     $$X_0^{\mathrm{closed}}(T) = \left(\frac{0.700}{\left(1 + 1/L_0 + (1+3/L_0+4/L_0^2)/T\right)\,S_{\mathrm{high}}(T)}\right)^2 \asymp \left(\frac{0.70\pi\,T}{\log(T/2\pi)+1}\right)^2.$$
   - Two-zone $\sigma$-slicing uses the trivial count $N(T)$ for $\beta \le \sigma_*$ (weighted by $x^{\sigma_*-1}$) and explicit zero-density $N(\sigma, T)$ only for $\beta > \sigma_*$ (conditional on primary-source verification of KLN 2018 Table 1).

---

## 3. Spectral, Weil Quadratic-Form & Negative-Control Tools

1. **W4 Two-Sided Spectral-Perturbation Lemma** *([`W4_REDUCTION.md`](research/cycle3/W4_REDUCTION.md); Lean `PROVED-FORMAL` [`WeilFormReduction.lean`](research/LeanVerifier/LeanVerifier/WeilFormReduction.lean))*:
   For a lower-bounded self-adjoint form $Q$ with ground eigenvalue $\epsilon < \lambda_2$ and unit guess $k = \alpha\theta + \beta w$ ($w\perp\theta$):
   $$\operatorname{dist}(k, \mathbb{C}\theta)^2 = \beta^2 \le \frac{Q(k) - \epsilon}{\lambda_2 - \epsilon}, \qquad \epsilon \le Q(k),$$
   proving Connes' approximant closeness step is equivalent in form norm to asymptotic Weil positivity.
2. **Hyperbolic Quartet Gram Eigenvalues** *([`HigherOrderSmoothing.lean`](research/LeanVerifier/LeanVerifier/HigherOrderSmoothing.lean); [`RhAttackVectors.lean`](research/LeanVerifier/LeanVerifier/RhAttackVectors.lean))*:
   For an off-line zero quartet $\rho = 1/2 \pm \delta_0 \pm i\gamma_0$ in Weil's quadratic form on $[-T, T]$, the $2\times 2$ Gram pairing has exact eigenvalues $\lambda_\pm = T \pm \frac{\sinh(2\delta_0 T)}{2\delta_0}$, with $\lambda_- \sim -e^{2\delta_0 T}/(4\delta_0) \to -\infty$.
3. **Weil-Form Approximant & Davenport–Heilbronn Control Suite (Mandatory T1 Gate)** *([`weil_form_approximants.py`](research/verification/weil_form_approximants.py), [`weil_form_dh_control.py`](research/verification/weil_form_dh_control.py), [`weil_form_semilocal_study.py`](research/verification/weil_form_semilocal_study.py))*:
   - Replicates Connes' 110-digit approximant table at $x=13, N=100$.
   - Validates $L(s, \chi_{-4})$ and Davenport–Heilbronn (first off-line zero $0.808517182 + 85.699348485i$; DH form turns negative in $x \in [31.473, 32.234]$).
   - Demonstrates that omitting any single prime $p \le x$ from Connes' pole-included form $QW_x$ makes $\lambda_{\min}(QW_{S,x})$ immediately $-O(1)$ negative for $x \ge p$.

4. **Canonical Scale-Free Weil Decomposition, Continuous-Interval Connes' Step 1 (`x in (1, 2]`), & Path-Graph Shift Norm Theorem (`x = 2..5` for $\zeta$; `x = 2, 3, 5, 7` for $L(s, \chi_{-4})$)** *([`weil_continuous_interval_positivity_cert.py`](research/verification/weil_continuous_interval_positivity_cert.py), [`weil_infinite_dim_positivity_cert.py`](research/verification/weil_infinite_dim_positivity_cert.py), [`weil_chi4_infinite_dim_cert.py`](research/verification/weil_chi4_infinite_dim_cert.py); Lean `PROVED-FORMAL` [`WeilFormReduction.lean`](research/LeanVerifier/LeanVerifier/WeilFormReduction.lean) `schur_three_block_lower_bound`, `schur_rmode_positivity`, `disjoint_shift_quadratic_bound`, `three_chain_shift_quadratic_bound`, `loewner_c0_perp_interval_lower_bound`)*:
   - **Canonical 4-Term Scale-Free Decomposition (Cycle 9):** Via the exact infrared identity $\int_0^L (\frac{1}{u} - \frac{1}{\sinh u})\,du + \log\tanh(L/2) = \log(L/2)$, unitary dilation $(U_L f)(t) = L^{-1/2} f(t/L)$ maps $A_{\{\infty\}, e^L}$ onto $L^2([-1/2, 1/2])$ as
     $$\tilde{A}_{\{\infty\}, L} = \log\!\left(\frac{1}{2\pi e^\gamma L}\right) I + \mathcal{E}_0 - \mathcal{K}_\phi(L) + P_L,$$
     where $\mathcal{E}_0$ is the universal scale-free logarithmic Dirichlet operator ($\lambda_0(\mathcal{E}_0^{\mathrm{even}}) \ge 0.92633$, $\lambda_0(\mathcal{E}_0|_{c_0^\perp}) \ge 2.598$, $\lambda_0(\mathcal{E}_0^{\mathrm{odd}}) \ge 2.1355$).
   - **Continuous-Interval Connes Step 1 on ALL real $x \in (1, 2]$:** Strict Loewner operator monotonicity on $L^2_{\mathrm{odd}}$ and $c_0^\perp$ ($1/\log 2 = 1.4427 > 0.2801$) plus a rank-1 $(0,0)$-entry Loewner cover unconditionally establish $0 < \lambda_0(A_x^{\mathrm{even}}) < \min(\lambda_1(A_x^{\mathrm{even}}), \lambda_{\min}(A_x^{\mathrm{odd}}))$ for **every real $x \in (1, 2]$** ($\lambda_{\min}^{\mathrm{even}} \ge 5.9071\cdot 10^{-4}$, simplicity gap $\ge 0.36468$, $\lambda_{\min}^{\mathrm{odd}} \ge 0.095563$).
   - **Path-Graph Shift Norm Theorem & 5th-Order Boundary Cancellation:** On $L^2([-L/2, L/2])$, each compactly restricted prime-power shift $T_u$ ($u = m\log p < L$) fibers into path graphs of chain length $\le M = \lceil L/u \rceil$ with exact norm $\|T_u\|_{\mathrm{op}} = 2\cos(\pi/(M+1))$ (cutting $M=2$ shifts to $1$ and $M=3$ shifts to $\sqrt{2}$). Combined with signed 5th/6th-order even ($O(1/k^5)$) and 4th/5th-order odd ($O(1/k^4)$) boundary-derivative cancellation, this certifies discrete $\zeta(s)$ Connes Step 1 at $x=2, 3, 4, 5$ (reaching $\lambda_{\min}(A_5^{\mathrm{even}}) \ge 8.6915\cdot 10^{-18}$, $\lambda_1 \ge 4.680\cdot 10^{-12}$, $\lambda_{\mathrm{odd}} \ge 3.091\cdot 10^{-10}$) and $L(s, \chi_{-4})$ GRH Step 1 at $x=2, 3, 5, 7$ (reaching $\lambda_{\min}(A_{\chi_{-4},7}^{\mathrm{even}})\ge 1.9340\cdot 10^{-6}$, $\lambda_1 \ge 0.08583$, $\lambda_{\mathrm{odd}}\ge 7.221\cdot 10^{-4}$).
   - **Hadamard–Rellich Small-Denominator Cancellation (Week 1):** For $\zeta(s)$ across $x \in [2.2, 7.2]$, $\lambda_0(x)$ drops by $10^{24.6}$, while $C_{\mathrm{bdry}}(\eta_0)^2 / \lambda_0(x)$ remains bounded ($1.97 \to 29.14$); for Davenport–Heilbronn (`T1`), $C_{\mathrm{bdry}}^2/\lambda_0$ spikes $27.8\times$ approaching $x_{\mathrm{crit}} \approx 31.3$ before $\lambda_0$ turns negative.
5. **Beurling–Deny Z-Operator Morse Index 1, Strict Parity Dominance & Aronszajn–Krein Secular Phase Diagram (Cycles 7–9)** *([`weil_aronszajn_krein_secular_cert.py`](research/verification/weil_aronszajn_krein_secular_cert.py); Lean `PROVED-FORMAL` [`WeilFormReduction.lean`](research/LeanVerifier/LeanVerifier/WeilFormReduction.lean) `aronszajn_krein_rank1_positivity`, `beurling_deny_zmatrix_contraction`, `beurling_deny_even_strictly_dominates_odd`)*:
   - Splitting $A_x = A_{\mathrm{no\text{-}pole}, x} + 2|b\rangle\langle b|$, the pole-free operator $A_{\mathrm{no\text{-}pole}, x}$ has non-positive off-diagonal kernel ($\Lambda(n) \ge 0$), Morse index 1 ($\mu_0(x) < 0 < \mu_1(x)$), and a nodeless Perron–Frobenius vector $v_0(t) > 0$ across $x \in \{2, 3, 5, 8, 13\}$.
   - The Aronszajn–Krein secular equation $\Phi_x(\lambda) = 1 + 2\langle b, (A_{\mathrm{no\text{-}pole}, x} - \lambda I)^{-1} b\rangle = 0$ establishes a unique, simple ground eigenvalue $\lambda_0(A_x) \in (\mu_0, \mu_1)$ with $\eta_0 \propto (A_{\mathrm{no\text{-}pole}, x} - \lambda_0 I)^{-1}b$ (`||eta0-res|| <= 4.4e-36` for $x \le 8$) and $\lambda_0 > 0 \iff \Phi_x(0) < 0$. Omitting $p=3$ at $x=5$ flips $\Phi(0) = +0.00180 > 0$ and drives $\lambda_0 = -0.380 < 0$; critical secular breakdown thresholds satisfy $x_c(\emptyset)\in (2.27, 2.28)$, $x_c(\{2\})\in (3.10, 3.15)$, and $x_c(\{2,3\})\in (5.05, 5.08)$ before a Morse index $1 \to 2$ transition at $x = 5.15$.
6. **Ground-State Parity Separation & Euler Multiplicativity Defect (Weeks 2–3)** *([`weil_krein_rutman_spectral_triple.py`](research/verification/weil_krein_rutman_spectral_triple.py), [`weil_euler_congruence_decomposition.py`](research/verification/weil_euler_congruence_decomposition.py))*:
   - **Parity & Nodelessness:** For $\zeta(s)$ ($x \in [2, 8]$) and $L(s, \chi_{-4})$ ($x \in [10.5, 33.0]$), $\lambda_0^{\mathrm{even}}$ is simple, strictly below $\lambda_0^{\mathrm{odd}}$, and its eigenfunction $\eta_0(t)$ is nodeless ($\min_{\mathrm{int}}\eta_0 > 0$). For DH at $x=33.0$, $\lambda_0^{\mathrm{even}} < 0$ and $\eta_0$ develops nodes ($\min_{\mathrm{int}}\eta_0 = -1.19 < 0$).
   - **Euler Defect:** $\Lambda_f^{\mathrm{comp}}(n) = 0$ identically for $\zeta$ and $\chi_{-4}$, whereas DH has $\|Q_{\mathrm{dh}}^{\mathrm{defect}}\|_F = 7.7507$ at $x=33.0$.

---

## 4. Verified Lean 4 Formal Kernel (`research/LeanVerifier/`)

Stated against Mathlib's genuine objects or non-vacuous algebraic/spectral lemmas (zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]` only; full boundary audit in [`SCOPE.md`](research/LeanVerifier/SCOPE.md)):
* [`Round9CriticalStripReduction.lean`](research/LeanVerifier/LeanVerifier/Round9CriticalStripReduction.lean): `RiemannHypothesis` (Mathlib) $\iff$ zeros in $0 < \operatorname{Re}s < 1$ satisfy $\operatorname{Re}s = 1/2$.
* [`RobinKFree.lean`](research/LeanVerifier/LeanVerifier/RobinKFree.lean): `sigma_div_le_of_tfree`, `robinHolds_of_tfree_bound`, `robinHolds_of_chord_bound` (Robin 1984 Prop. 1 convexity interpolation), `tca_layer_split`, and `tca_three_layer_split` against Mathlib's `ArithmeticFunction.sigma` and `Real.eulerMascheroniConstant`.
* [`WeilFormReduction.lean`](research/LeanVerifier/LeanVerifier/WeilFormReduction.lean): `weil_rayleigh_lower`, `weil_perturbation_bound`, `weil_positivity_iff_closeness`, `schur_three_block_lower_bound`, `schur_rmode_positivity`, `aronszajn_krein_rank1_positivity`, `beurling_deny_zmatrix_contraction`, `disjoint_shift_quadratic_bound`, `three_chain_shift_quadratic_bound`, `beurling_deny_even_strictly_dominates_odd`, and `loewner_c0_perp_interval_lower_bound`.
