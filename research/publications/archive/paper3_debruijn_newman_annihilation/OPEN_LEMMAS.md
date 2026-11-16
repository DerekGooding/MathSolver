# Open Analytical Lemmas Required for Full Deduction of $\Lambda_{\mathrm{dBN}} = 0$

This document precisely specifies the four analytical open lemmas that separate the proven hydrodynamic and multi-zero algebraic identities of Paper 3 from an unconditional proof of the Riemann Hypothesis ($\Lambda_{\mathrm{dBN}} \le 0$).

---

## The Four Open Lemmas

```mermaid
flowchart TD
    L1["Lemma L1: Local Crystal Coulomb Bound<br>(S_real >= 6.72 near every off-line zero)"]
    L2["Lemma L2: Backward Collision Preclusion<br>(No collisions in backward heat flow from t=0.20 to t=0)"]
    L3["Lemma L3: Global Pointwise Laguerre Positivity<br>(W(0, x) > 0 for all x in R)"]
    L4["Lemma L4: Sub-Equilibrium Gap Repulsion<br>(Gaps with alpha < 1 do not collapse under backward flow)"]

    L1 --> RH["Riemann Hypothesis (Lambda_dBN = 0)"]
    L2 --> RH
    L3 --> RH
    L4 --> RH
```

---

### Lemma L1: Local Crystal Coulomb Bound Near Every Off-Line Zero
- **Required Statement:** For every hypothetical off-line zero $z_j = x_j + i y_j$ of $H_0(z) = \Xi(z/2)$ with $y_j > 0$ at height $T$, the surrounding critical-line zeros exert a Coulomb tension:
  $$S_{\mathrm{real}}(T, y_j) := \sum_{k} \frac{1}{(x_j - 2\gamma_k)^2 + y_j^2} \ge 6.7220.$$
- **Why It Remains Open:**
  Conrey's (1989) critical-line density theorem proves that at least $\kappa \ge 40.88\%$ of zeros lie on the critical line *in the mean*. In our rigorous evaluation (`unconditional_closure_barrier_cert.py`), Conrey's global bound unconditionally proves only:
  $$S_{\mathrm{real}}(T_0) \ge 0.8859 > 0 \implies t^* \le 0.2832 > 0.20.$$
  A global density theorem does not preclude local "gaps" or zero clustering on the scale of an individual off-line zero. Establishing $S_{\mathrm{real}} \ge 6.7220$ unconditionally requires uniform microscopic zero spacing, which is not currently provable without RH.

---

### Lemma L2: Backward Collision Preclusion on $[0, 0.20]$
- **Required Statement:** Under the backward heat equation $\partial_t H_t = -\partial_z^2 H_t$ running from $t = 0.20$ to $t = 0$, no two real zeros of $H_t$ collide to form a multiple real root.
- **Why It Remains Open:**
  Platt & Trudgian (2021) proved that all zeros of $H_{0.20}$ are real and simple. In forward time ($t \to +\infty$), the heat equation is parabolic, smoothing, and dissipative: off-line zeros contract downward, and close zeros repel. However, deducing $\Lambda_{\mathrm{dBN}} \le 0$ requires running the heat flow *backward* in time from $t = 0.20$ to $t = 0$. Backward parabolic flow is ill-posed and anti-dissipative. The identity proved in Lean 4:
  $$\partial_t W = \partial_x^2 W = (H'')^2 = W_{H'} \ge 0$$
  establishes that $W$ increases *forward* in time, meaning $W$ *decreases* going backward. This is completely consistent with zeros colliding in backward time and does not rule them out.

---

### Lemma L3: Global Pointwise Laguerre Positivity on All of $\mathbb{R}$
- **Required Statement:** The Laguerre function $W(t, x) = (H_t'(x))^2 - H_t(x) H_t''(x) > 0$ pointwise for all $x \in \mathbb{R}$ at $t = 0$.
- **Why It Remains Open:**
  A classical theorem of Csordas & Varga (1990) establishes that $W(0, x) > 0$ for all $x \in \mathbb{R}$ is **logically equivalent to the Riemann Hypothesis**. Our computational verification establishes:
  1. $W(t, x) > 0$ on the finite window $x \in [0, 40]$ with Lipschitz enclosure.
  2. The Global Plancherel Integrated Dissipation Ratio $\mathcal{E}(t) = \int_\mathbb{R} W(t, x)\,dx$ is positive and decays by $\le 0.71\%$.
  However, an integral $L^1$ positivity bound $\int_\mathbb{R} W\,dx > 0$ does not preclude local negative wells ($W(x) < 0$), as shown by explicit counterexamples (`paper3_falsification_tests.py`).

---

### Lemma L4: Sub-Equilibrium Gap Repulsion Barrier
- **Required Statement:** Neighboring real zeros with normalized spacing $\alpha < 1$ cannot be driven together to collide under backward flow.
- **Why It Remains Open:**
  Our Red-Team Attack 2 demonstrated that in the single-gap Digamma tension model:
  $$\dot{\alpha} = \frac{4(2 - K(\alpha))}{d(T)^2 \alpha},$$
  $\alpha = 1$ is an exact stationary fixed point ($K(1) = 2$). A gap with $\alpha < 1$ cannot reach or cross $\alpha = 1$ in finite forward time. Furthermore, empirical analysis of the first 200 Riemann zeros shows that **$55.8\%$ of all real gaps have $\alpha < 1$**. For any gap with $\alpha < 1$, the backward drift $-8 + 4K(\alpha)$ is strictly negative (contractive toward collision).
