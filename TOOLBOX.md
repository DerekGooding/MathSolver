# Verified Mathematical Toolbox (Audited 2026-11-16)

> [!IMPORTANT]
> **Strict Admission Rule:** Only results that have passed adversarial audit (zero circularity, zero kernel sign bugs, zero prime-comb omissions, and verified scripts or Lean 4 proofs) are admitted here. Claims in Papers 3–17 that rely on circular RH hypotheses, retracted $\Lambda_{\mathrm{dBN}}$ bounds, or false asymptotics are **excluded**; see [`STATUS.md`](STATUS.md) and [`PAPER_AUDIT_2026.md`](research/publications/PAPER_AUDIT_2026.md).
> **RH Status:** The Riemann Hypothesis remains **OPEN**, and the published bounds $0 \le \Lambda_{\mathrm{dBN}} \le 0.2$ remain unchanged.

---

## 1. Frontier-Publishable Paper (Confirmed & Self-Contained)

| Paper | Title & Draft | Status | Frontier Result |
| :--- | :--- | :--- | :--- |
| **Paper 18** | [*Robin's Inequality up to $10^{1.15\times 10^{22}}$ and for $43$-Free Integers from Partial Verification of the Riemann Hypothesis*](research/publications/paper18_robin_height/robin_height.tex) | `PROVED-INFORMAL` (candidate, pending external review) | Unconditional RI for $5040 < n \le 10^{1.151\times 10^{22}}$ ($x_1 \le 2.6502\times 10^{22}$ with MTY; $1.4300\times 10^{22}$ with $\beta<1$); **43-free** $n>5040$ (37.9% margin via $t$-CA; 41-free via Solé–Planat); global near-Robin $\exp(\min(8.1\cdot 10^{-14}, 4.7\cdot 10^{-12}/\log\log n))$; Nicolas' inequality to $p_k \le 1.89\times 10^{23}$; Lagarias & Kaneko–Lagarias corollaries; closed-form horizon $X_0^{\mathrm{closed}}(T)$. |

*(Papers 1–17 are either **superseded** by Paper 18, **negative/diagnostic**, or **retracted/broken** as standalone frontier submissions; their verified mathematical components are extracted below.)*

---

## 2. Explicit Multiplicative Number Theory & Robin Tools

1. **Boundary-Jump Cancellation Principle** *(Paper 1 `prop:cancellation`, Paper 18 Prop. 3.1; Lean `RobinCriterion.boundary_jump_cancellation_identity`)*:
   Writing $\Delta = (\vartheta(x)-x)/x$ and $L = \log x$, the $O(\Delta/L)$ error cancels identically between Mertens' product (Rosser–Schoenfeld 4.20) and $\log\log\vartheta(x)$:
   $$P(x) := \sum_{p\le x}-\log(1-1/p) - \gamma - \log\log\vartheta(x) \le f(\Delta,L) + K(x) + |J(x)|, \qquad f(D,L) = \frac{D}{L} - \log\left(1+\frac{\log(1+D)}{L}\right) = O\left(\frac{D^2}{L}\right).$$
2. **Exact CA Decomposition & Prime-Square Deficit** *(Paper 18 Prop. 4.1; [`robin_ca_height_cert.py`](research/publications/paper18_robin_height/code/robin_ca_height_cert.py))*:
   $$\log G(N_\varepsilon) = P(x_1) + S - D \le f(\Delta, L) + K(x_1) + |J(x_1)| - S_2 - D,$$
   where $S_2 = \sum_{x_2<p\le x_1} p^{-2} \ge E_1(\log x_2) - E_1(\log x_1) - \text{Büthe/Dusart error}$ and $D \ge \log(1 + \log(1+r)/\log\vartheta(x_1))$.
3. **Robin's Proposition 1 Convexity Interpolation & $t$-CA Extremal Reduction** *(Paper 18 §5; [`robin_tca_extremal_cert.py`](research/publications/paper18_robin_height/code/robin_tca_extremal_cert.py); Lean `PROVED-FORMAL` [`RobinKFree.lean`](research/LeanVerifier/LeanVerifier/RobinKFree.lean) `robinHolds_of_chord_bound`, `tca_layer_split`)*:
   - Between consecutive CA or $t$-CA numbers $N_1 < N_2$, concavity of $\log\log u$ implies $G(n) \le \max(G(N_1), G(N_2))$.
   - Partitioning primes of $N_\varepsilon^{(t)}$ ($t \ge 3$) at $x_2(\varepsilon)$ preserves $-S_2 - D$ and yields:
     $$\log G(N_\varepsilon^{(t)}) \le U(x_1) - \log\zeta(t) + \frac{2}{(t-2)x_2^{t-2}}, \qquad \sup_{x_1\ge X_{\mathrm{hi}}} U(x_1) \le 7.064\times 10^{-14} < \log\zeta(43).$$
4. **Fixed-$p_N$ Sharpness Under RH** *(Paper 1 `thm:sharpness`)*:
   Under RH, $R_{27}(p_N\#) > e^\gamma$ at $p_N = 29\,996\,208\,012\,611$, proving $26$-free is the exact ceiling of fixed-$p_N$ primorial methods.
5. **Closed-Form Horizon Law (R4)** *(Paper 18 §7; [`robin_zero_density_sliced_cert.py`](research/publications/paper18_robin_height/code/robin_zero_density_sliced_cert.py))*:
   RH verified to height $T \ge 3\cdot 10^{12}$ (with $\beta<1$ above $T$) implies RI for CA numbers up to:
   $$X_0^{\mathrm{closed}}(T) = \left(\frac{0.700}{2(1 + 1/\log 10^{22})\,S_{\mathrm{high}}(T)}\right)^2 \asymp \left(\frac{0.35\pi\,T}{\log(T/2\pi)+1}\right)^2.$$
6. **Higher-Order Smoothing Factorial Threshold** *(Paper 2 `thm:ek_decay`, `prop:fubini_legendre`; [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md) #10)*:
   Consecutive coupling ratio $E_{k+1}/E_k \approx (k+2)/\gamma_1 > 1$ for $k \ge 13$; Beta-mollifier $L^1$ derivative norm $\|h_k^{(k)}\|_{L^1([0,1])} = \frac{(2k-1)!}{2(k-1)!}\int_{-1}^1|P_{k-1}(x)|dx$.

---

## 3. Spectral, Operator, Krein & Calculus Identities

1. **Hyperbolic Quartet Gram Eigenvalues** *(Paper 2 `thm:gram_eig`, Paper 10 `thm:gram_eigenvalues`)*:
   For an off-line zero quartet $\rho = 1/2 \pm \delta_0 \pm i\gamma_0$ in Weil's quadratic form on $[-T, T]$ (with $F(\tau) = 2\cosh(\delta_0\tau)\cos(\gamma_0\tau)$), the $2\times 2$ Gram pairing has exact eigenvalues $\lambda_\pm = T \pm \frac{\sinh(2\delta_0 T)}{2\delta_0}$, with $\lambda_- \sim -e^{2\delta_0 T}/(4\delta_0) \to -\infty$. *(Novelty against literature unchecked.)*
2. **W4 Two-Sided Spectral-Perturbation Lemma** *([`W4_REDUCTION.md`](research/cycle3/W4_REDUCTION.md); Lean `PROVED-FORMAL` [`WeilFormReduction.lean`](research/LeanVerifier/LeanVerifier/WeilFormReduction.lean))*:
   For a lower-bounded self-adjoint form $Q$ with ground eigenvalue $\epsilon < \lambda_2$ and unit guess $k = \alpha\theta + \beta w$ ($w\perp\theta$):
   $$\operatorname{dist}(k, \mathbb{C}\theta)^2 = \beta^2 \le \frac{Q(k) - \epsilon}{\lambda_2 - \epsilon}, \qquad \epsilon \le Q(k),$$
   proving Connes' approximant closeness step is equivalent in form norm to asymptotic Weil positivity.
3. **Finite-Rank Orthogonal Projection in $PW_\Omega$** *(Paper 10 `thm:cluster_annihilation`(1))*:
   Given $M$ critical-line zeros, $w_\perp = v_{\delta_0} - \mathcal{P}_{\mathcal{V}_M}[v_{\delta_0}]$ achieves exact finite-rank coupling elimination $\langle w_\perp, u_m\rangle = 0$ ($1\le m\le M$) with $\det(\mathbf{G}_M) > 0$. *(Does not by itself exclude off-line zeros because prime comb & exterior zeros remain.)*
4. **Signed Stieltjes Coulomb Kernel Dichotomy & Non-Double-Counting Partition** *(Paper 6 [`Paper6DeformedWeilBridge.lean`](research/LeanVerifier/LeanVerifier/Paper6DeformedWeilBridge.lean), Paper 9 [`Paper9AntiderivativeTuranClosure.lean`](research/LeanVerifier/LeanVerifier/Paper9AntiderivativeTuranClosure.lean))*:
   $\operatorname{Re}(u - iy)^{-2} = \frac{u^2 - y^2}{(u^2+y^2)^2}$ is strictly negative for $0 \le u < y$ and positive for $u > y$, with exact $u$-antiderivative $-u/(u^2+y^2)$. Useful as a guardrail against Cauchy-kernel sign errors.
5. **Fundamental Antiderivative Bridge** *(Paper 9 `thm:2.1`–`thm:2.3`, Paper 10 `thm:antiderivative_bridge`)*:
   For real-zero offsets $\Delta_k = \gamma_k - t_0 \ne 0$ and $y > 0$, $\partial_y\left(\frac{y}{y^2+\Delta_k^2}\right) = \frac{\Delta_k^2 - y^2}{(y^2+\Delta_k^2)^2}$, yielding $S_{\mathrm{ext}}(y) = \partial_y v_{\mathrm{ext}}(y)$ and $\partial_y(y\,v_{\mathrm{ext}}(y)) = \sum_{k\ne 0} \frac{2y\Delta_k^2}{(y^2+\Delta_k^2)^2} > 0$.
6. **Coincident-Pole Krein Kernel & Position Dual** *(Paper 13 `thm:2.2`, `thm:3.1`–`thm:3.2`)*:
   $$\widehat{W}_\Omega(u) = \left(1+\frac{u^2}{\Omega^2}\right)^{-4} - \left(1+\frac{u^2}{\Omega^2}\right)^{-2} = -\frac{X(2+X)}{(1+X)^4} \quad (X = u^2/\Omega^2),$$
   which is $\le 0$ on $\mathbb{R}$, $> 0$ on $i(0, \Omega)$, has exact dual $W_\Omega(x) = \frac{\Omega}{96}(\Omega^3|x|^3 + 6\Omega^2 x^2 - 9\Omega|x| - 9)e^{-\Omega|x|}$, and satisfies $\int_{-\infty}^\infty W_\Omega(x)\,dx = 0$. (Also Paper 10 `thm:krein_tail` at $\Omega_+=20, \Omega_-=10, \alpha \ge 16/9$: $\widehat{W}(u) \le 0$ on $\mathbb{R}$.)
7. **Scaled de Branges–Cayley Boundary Unitarity & Wronskian Identities** *(Paper 8 `thm:wronskian_duality`, `thm:blaschke_contractivity`, `thm:schur_defect`; Paper 10 `thm:cayley_boundary`)*:
   - $K_\sigma(t,t) = \frac{|E_\sigma(t)|^2}{\pi} v_\sigma(t)$ and $\widehat{K}_\sigma(t,t) = v_\sigma(t)$.
   - $\Theta_M(s) = \frac{M\xi(s)-\xi'(s)}{M\xi(s)+\xi'(s)}$ satisfies $|\Theta_M(1/2+it)| \equiv 1$ on the critical line (whenever $M\xi(1/2+it)+\xi'(1/2+it)\ne 0$).
   - Modulus defect identity (Paper 7): $|1 - 1/(\beta+i\gamma)|^2 - 1 = \frac{1-2\beta}{\beta^2+\gamma^2}$.
8. **Multiplicative Turán Factorization & Notch Contraction** *(Paper 16 `thm:2.1`; Paper 12 `thm:2.2`; Paper 15 `thm:2.1`)*:
   - $\Delta_1(A\cdot Z) \equiv A^2\Delta_1(Z) + Z^2\Delta_1(A)$ where $\Delta_1(f) = (f')^2 - f f''$.
   - Rational notch contraction: $\left|\frac{\Delta_k^2 - u^2}{L^2 + u^2}\right|^2 \le 1$ for all $u \in \mathbb{R}$ when $|\Delta_k| \le L$.
   - Local Euler-factor confinement: $\operatorname{Re}(1 - p^{-\sigma}e^{-i\theta})^{-1} \ge (1+p^{-\sigma})^{-1} > 1/2$ for $\sigma > 0$ (Paper 8).

---

## 4. Verified Red-Team Controls & Diagnostic Obstructions

1. **Davenport–Heilbronn Negative Control Suite** *(Paper 4, Cycle 3 [`weil_form_dh_control.py`](research/verification/weil_form_dh_control.py))*:
   First four off-line zeros recomputed (first: $0.808517182 + 85.699348485i$). Weil form turns negative at $x \in [31.47, 32.23]$. Mandatory **T1 gate** for any proposed RH attack.
2. **Cole–Hopf Complex Burgers PDE & Sub-Equilibrium Collapse** *(Paper 3 `thm:burgers`, `thm:digamma`; Paper 4 `thm:equipartition`, `thm:two_body_action`; Paper 5 `thm:sub_collapse`)*:
   $\partial_t m_t + \partial_z(m_t^2 + \partial_z m_t) = 0$; Digamma tension $K(\alpha) = 2\alpha(\psi(1+\alpha)+\gamma)$; $\mathcal{T}=V$ equipartition; finite-time backward collapse at $\tau^* \approx 0.03783$ for $r_0 < \sqrt{6/\pi^2}d \approx 0.7797d$ (proving 1D particle/heat flows cannot enforce non-collision without microscopic arithmetic).
3. **Probe C1 Robin Zero-Detection Floor** *([`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md) #15)*:
   A single off-line zero at $\gamma_0$ cannot cause a Robin violation before $x_1 \gtrsim 0.036\,\gamma_0^4$.
4. **W5 Pole-Cancellation Sensitivity** *([`weil_form_semilocal_study.py`](research/verification/weil_form_semilocal_study.py), [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md) #19)*:
   Omitting any single prime $p \le x$ from Connes' pole-included form $QW_x$ makes $\lambda_{\min}(QW_{S,x})$ immediately $-O(1)$ negative for $x \ge p$.

---

## 5. Verified Lean 4 Formal Kernel (`research/LeanVerifier/`)

Only modules stated against Mathlib's genuine objects or non-vacuous algebraic/spectral lemmas (zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]` only; full audit in [`SCOPE.md`](research/LeanVerifier/SCOPE.md)):
* [`Round9CriticalStripReduction.lean`](research/LeanVerifier/LeanVerifier/Round9CriticalStripReduction.lean): `RiemannHypothesis` (Mathlib) $\iff$ zeros in $0 < \operatorname{Re}s < 1$ satisfy $\operatorname{Re}s = 1/2$.
* [`RobinKFree.lean`](research/LeanVerifier/LeanVerifier/RobinKFree.lean): `sigma_div_le_of_tfree`, `robinHolds_of_tfree_bound`, `robinHolds_of_chord_bound` (Robin 1984 Prop. 1 convexity interpolation), and `tca_layer_split` against Mathlib's `ArithmeticFunction.sigma` and `Real.eulerMascheroniConstant`.
* [`WeilFormReduction.lean`](research/LeanVerifier/LeanVerifier/WeilFormReduction.lean): `weil_rayleigh_lower`, `weil_perturbation_bound`, `weil_positivity_iff_closeness`.
* Algebraic/diagnostic modules (`RobinCriterion.lean`, `HigherOrderSmoothing.lean`, `CalogeroMoserLaguerre.lean`, `CalogeroMoserLax.lean`, `PlanatContraction.lean`, `TwoBodyTidal.lean`, `Paper6DeformedWeilBridge.lean`) for symbolic identities only. (`TRIVIAL-FORMAL` modules are excluded from the toolbox.)
