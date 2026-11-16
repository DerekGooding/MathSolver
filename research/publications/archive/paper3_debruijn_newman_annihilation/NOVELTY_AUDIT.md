# Paper 3: Novelty, Prior Literature, and Attribution Audit

This document provides a line-by-line attribution audit for all mathematical concepts, differential equations, and particle dynamics appearing in **Paper 3** (*Exact Hydrodynamic Identities, Multi-Zero Calogero--Moser Dynamics, and a Conditional Framework for the de Bruijn--Newman Flow*).

---

## 1. Mathematical Attribution Matrix

| Result / Concept | Prior Literature & Attribution | Assessment in Paper 3 |
| :--- | :--- | :--- |
| **Burgers PDE $\partial_t m + \partial_z(m^2 + \partial_z m) = 0$** | **Classical (Cole 1951, Hopf 1950)**<br>The Cole--Hopf transformation $m = (\log H)' = H'/H$ classically maps the linear heat diffusion equation $\partial_t H = -\partial_z^2 H$ to the viscous/viscid Burgers equation. | Re-attributed to Cole & Hopf; stated as an exact algebraic proposition verified in Lean 4 (`burgers_double_pole_cancellation`). |
| **Double-Pole Cancellation $m^2 + m_z = H''/H$** | **Elementary / Riccati identity**<br>Standard identity for logarithmic derivatives of analytic functions: $(H'/H)' + (H'/H)^2 = H''/H$. | Retained as a lemma; second-order Laurent singularity cancellation is machine-checked in Lean 4. |
| **Zero Dynamics $\dot{z}_j = 2\sum_{k \ne j} \frac{1}{z_j - z_k}$** | **Csordas, Smith, & Varga (1994), Rodgers & Tao (2020)**<br>First derived in the context of the de Bruijn--Newman flow by Csordas, Smith, and Varga (1994, Lemma 2.1) and utilized extensively by Rodgers & Tao (2020, §2). | Fully cited to Csordas et al. (1994) and Rodgers & Tao (2020). |
| **Isolated Zero Pair Horizon $t^* \le y_0^2/2$** | **de Bruijn (1950), Newman (1976)**<br>de Bruijn proved that an isolated complex conjugate pair at height $y_0$ annihilates into the real line under heat flow in time $t \le y_0^2/2$. | Cited to de Bruijn (1950) as the baseline isolated contraction rate. |
| **Crystal Acceleration $-2 - 4y^2 S_{\mathrm{real}}$** | **Polymath (2019), Rodgers & Tao (2020)**<br>The Coulomb attraction from critical-line zeros accelerating downward drift was studied in Polymath (2019) and Rodgers--Tao (2020). | Stated with explicit attribution; evaluated with the Mossinghoff--Trudgian--Yang (2024) explicit zero-free ceiling. |
| **Renormalized Coulomb Potential with $O(1/|k-j|^2)$ decay** | **Novel Contribution**<br>Subtracting smooth Riemann--von Mangoldt quantiles $\bar{x}_j$ to regularize the divergent 1D Coulomb sum and proving $O(1/|k-j|^2)$ dipole decay and thermodynamic convergence. | **New mathematical formulation**; machine-checked in Lean 4 (`renormalized_coulomb_dipole_cancellation`). |
| **Digamma Lattice Tension Law $K(\alpha) = 2\alpha(\psi(1+\alpha)+\gamma)$** | **Lattice Model Contribution**<br>The series identity $\sum_{m=1}^\infty \frac{1}{m(m+\alpha)} = \frac{\psi(1+\alpha)+\gamma}{\alpha}$ is classical, but applying it to evaluate exact stationary equilibrium ($K(1) = 2$) and Lehmer near-collision tension ($K(0^+) = \pi^2/3$) in zero crystals is a clear model calculation. | Labeled as a **Uniform-Lattice Model** calculation with explicit discussion of empirical GUE deviations. |
| **Multi-Zero Variance Symmetrization** | **Novel Algebraic Identity**<br>Symmetrization of conjugate pairs $\sum y_j \dot{y}_j \le -M - 2S_{\min}\sum y_j^2$ proving that mutual off-line repulsion strictly accelerates vertical descent. | **New algebraic theorem**; machine-checked in Lean 4 (`max_offline_zero_vertical_contraction`). |
| **Curvature Identity $\partial_t W = \partial_x^2 W = (H'')^2 = W_{H'} \ge 0$** | **Novel Algebraic Theorem**<br>At candidate double roots ($H = H' = 0$), the time derivative, spatial curvature, and Laguerre invariant of $H'$ are identically equal to $(H'')^2 \ge 0$. | **New algebraic identity**; machine-checked in Lean 4 (`double_root_curvature_and_drift_identity`). |

---

## 2. Fundamental Methodological Limitation

**The Nature of Forward Heat Flow Machinery:**
- All forward-in-time arguments (isolated zero contraction, crystal-accelerated horizons, multi-zero ensemble variance descent) analyze the *annihilation* of hypothetical off-line zeros as $t$ increases.
- If an off-line zero exists at $t = 0$ with vertical coordinate $y_0 > 0$, it annihilates at some positive time $t^* > 0$.
- Consequently, forward contraction theorems establish **upper bounds on $\Lambda_{\mathrm{dBN}}$** of the form:
  $$\Lambda_{\mathrm{dBN}} \le t^*.$$
- Bounding $t^* \le 0$ via this mechanism would require $y_0 = 0$ initially, which is **logically equivalent to assuming the Riemann Hypothesis from the outset**.
- Therefore, forward heat flow methods **structurally cannot prove $\Lambda_{\mathrm{dBN}} \le 0$** without independent arithmetic input precluding off-line zeros at $t = 0$.
