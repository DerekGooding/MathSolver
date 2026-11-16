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
| **Paper 18** | [`robin_height.tex`](research/publications/paper18_robin_height/robin_height.tex)<br>[`reproduce.py`](research/publications/paper18_robin_height/code/reproduce.py) (11/11 pass) | `PROVED-INFORMAL` (candidate, pending external review) | Unconditional RI for $5040 < n \le 10^{1.151\times 10^{22}}$ ($x_1 \le 2.6502\times 10^{22}$ with MTY; $1.4300\times 10^{22}$ with $\beta<1$; published: $10^{10^{13.11}}$); **43-free** $n>5040$ (37.9% margin via $t$-CA; 41-free via Solé–Planat; published: 21-free); global near-Robin $\exp(\min(8.1\cdot 10^{-14}, 4.7\cdot 10^{-12}/\log\log n))$; Nicolas' inequality to $p_k \le 1.89\times 10^{23}$; Lagarias & Kaneko–Lagarias corollaries; closed-form horizon $X_0^{\mathrm{closed}}(T)$. |

---

## 2. Explicit Multiplicative Number Theory & Robin Tools

1. **Boundary-Jump Cancellation Principle** *(Paper 18 Prop. 3.1; [`robin_tfree_independent_audit.py`](research/publications/paper18_robin_height/code/robin_tfree_independent_audit.py); Lean [`RobinCriterion.lean`](research/LeanVerifier/LeanVerifier/RobinCriterion.lean))*:
   Writing $\Delta = (\vartheta(x)-x)/x$ and $L = \log x$, the first-order Chebyshev error $\Delta/L$ cancels identically between Mertens' product (Rosser–Schoenfeld 4.20) and $\log\log\vartheta(x)$:
   $$P(x) := \sum_{p\le x}-\log(1-1/p) - \gamma - \log\log\vartheta(x) \le f(\Delta,L) + K(x) + |J(x)|, \qquad f(D,L) = \frac{D}{L} - \log\left(1+\frac{\log(1+D)}{L}\right) = O\left(\frac{D^2}{L}\right).$$
2. **Exact CA Decomposition & Prime-Square Deficit** *(Paper 18 Prop. 4.1; [`robin_ca_height_cert.py`](research/publications/paper18_robin_height/code/robin_ca_height_cert.py), [`robin_ca_height_crosscheck.py`](research/publications/paper18_robin_height/code/robin_ca_height_crosscheck.py), [`robin_arb_crosscheck.py`](research/publications/paper18_robin_height/code/robin_arb_crosscheck.py))*:
   $$\log G(N_\varepsilon) = P(x_1) + S - D \le f(\Delta, L) + K(x_1) + |J(x_1)| - S_2 - D,$$
   where $S_2 = \sum_{x_2<p\le x_1} p^{-2} \ge E_1(\log x_2) - E_1(\log x_1) - \text{Büthe/Dusart error}$ and $D \ge \log(1 + \log(1+r)/\log\vartheta(x_1))$. Overlaps the exact enumeration of all $50{,}852{,}490$ CA numbers with $x_1 \le 10^9$ ([`robin_ca_exact_enumeration.py`](research/publications/paper18_robin_height/code/robin_ca_exact_enumeration.py)).
3. **Robin's Proposition 1 Convexity Interpolation & $t$-CA Extremal Reduction** *(Paper 18 §5; [`robin_tca_extremal_cert.py`](research/publications/paper18_robin_height/code/robin_tca_extremal_cert.py); Lean `PROVED-FORMAL` [`RobinKFree.lean`](research/LeanVerifier/LeanVerifier/RobinKFree.lean) `robinHolds_of_chord_bound`, `tca_layer_split`)*:
   - Between consecutive CA or $t$-CA numbers $N_1 < N_2$, concavity of $\log\log u$ implies $G(n) \le \max(G(N_1), G(N_2))$.
   - Partitioning primes of $N_\varepsilon^{(t)}$ ($t \ge 3$) at $x_2(\varepsilon)$ preserves $-S_2 - D$ and yields:
     $$\log G(N_\varepsilon^{(t)}) \le U(x_1) - \log\zeta(t) + \frac{2}{(t-2)x_2^{t-2}}, \qquad \sup_{x_1\ge X_{\mathrm{hi}}} U(x_1) \le 7.064\times 10^{-14} < \log\zeta(43).$$
4. **Closed-Form Horizon Law (R4) & Two-Zone $\sigma$-Sliced Zero-Density Engine (C2)** *(Paper 18 §7; [`robin_zero_density_sliced_cert.py`](research/publications/paper18_robin_height/code/robin_zero_density_sliced_cert.py))*:
   - Closed-form horizon ($\beta < 1$ above $T \ge 3\cdot 10^{12}$):
     $$X_0^{\mathrm{closed}}(T) = \left(\frac{0.700}{2(1 + 1/\log 10^{22})\,S_{\mathrm{high}}(T)}\right)^2 \asymp \left(\frac{0.35\pi\,T}{\log(T/2\pi)+1}\right)^2.$$
   - Two-zone $\sigma$-slicing uses the trivial count $N(T)$ for $\beta \le \sigma_*$ (weighted by $x^{\sigma_*-1}$) and explicit zero-density $N(\sigma, T)$ only for $\beta > \sigma_*$, cutting the high-zero tail by $\sim 237\times$ at $x = 2.65\cdot 10^{22}$ (conditional on primary-source verification of KLN 2018 Table 1).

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

---

## 4. Verified Lean 4 Formal Kernel (`research/LeanVerifier/`)

Stated against Mathlib's genuine objects or non-vacuous algebraic/spectral lemmas (zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]` only; full boundary audit in [`SCOPE.md`](research/LeanVerifier/SCOPE.md)):
* [`Round9CriticalStripReduction.lean`](research/LeanVerifier/LeanVerifier/Round9CriticalStripReduction.lean): `RiemannHypothesis` (Mathlib) $\iff$ zeros in $0 < \operatorname{Re}s < 1$ satisfy $\operatorname{Re}s = 1/2$.
* [`RobinKFree.lean`](research/LeanVerifier/LeanVerifier/RobinKFree.lean): `sigma_div_le_of_tfree`, `robinHolds_of_tfree_bound`, `robinHolds_of_chord_bound` (Robin 1984 Prop. 1 convexity interpolation), and `tca_layer_split` against Mathlib's `ArithmeticFunction.sigma` and `Real.eulerMascheroniConstant`.
* [`WeilFormReduction.lean`](research/LeanVerifier/LeanVerifier/WeilFormReduction.lean): `weil_rayleigh_lower`, `weil_perturbation_bound`, `weil_positivity_iff_closeness`.
