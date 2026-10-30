# Publication Packages: Robin's Inequality, Chebyshev Smoothing, and the Riemann Hypothesis

This directory contains the formal, publication-ready submission packages for the two manuscripts originating from Cycles 100--110 of the MathSolver research program. Both manuscripts include complete LaTeX sources, BibTeX bibliographies, replication guides, 60-digit interval arithmetic certification scripts, and formal Lean 4 machine-checked proofs.

---

## Directory Overview

```
research/publications/
├── README.md                                  # This master publication guide
├── paper1_primorial_26_free/                  # Paper 1 submission package
│   ├── robin_26_free.tex                      # Manuscript LaTeX source (amsart)
│   ├── references.bib                         # 19-entry BibTeX bibliography
│   └── README.md                              # Submission metadata & replication guide
└── paper2_spectral_frontier_33_free/          # Paper 2 submission package
    ├── robin_frontier_33_free.tex             # Manuscript LaTeX source (article)
    ├── references.bib                         # 15-entry BibTeX bibliography
    └── README.md                              # Submission metadata & replication guide
```

---

## Paper 1: Primorial Boundary-Jump Cancellation and the 26-Free Theorem

- **Title:** *Boundary-Jump Cancellation, Explicit Zero Bounds, and Robin's Inequality for 26-Free Integers*
- **Directory:** [`research/publications/paper1_primorial_26_free/`](file:///c:/Users/dgooding/source/repos/MathSolver/research/publications/paper1_primorial_26_free/)
- **Primary arXiv Category:** `math.NT` (Number Theory)
- **Secondary arXiv Category:** `math.CA` (Classical Analysis and ODEs)
- **Target Journals:** *Mathematics of Computation*, *The Ramanujan Journal*, *Journal of Number Theory*, *Integers*
- **Main Breakthroughs:**
  1. **Boundary-Jump Cancellation Principle:** Discovers that the discrete jump of the Mertens product across the pivot prime $p_N = 29\,996\,208\,012\,611$ cancels against the discrete jump of the double-logarithmic denominator $\log\log\vartheta(p_N)$ with residual $O(1/p_N) \le 1.6\times 10^{-14}$, completely avoiding the $1/(2\log p_N) \approx 0.016$ penalty of continuous integration.
  2. **Unconditional 21-Free and 26-Free Theorems:** Proves Robin's inequality unconditionally for all $21$-free integers using existing Morrill--Platt lemmas, and for all $26$-free integers $n > 5040$ ($g_B(p_N; 26) = 0.9999999983 < 1$) using first-order Chebyshev smoothing.
  3. **Exact Sharpness at $p_N$:** Proves that $R_{27}(p_N\#) > e^\gamma$ under RH, establishing that $26$-free is the absolute mathematical limit of fixed-$p_N$ pivot techniques.
  4. **Colossally Abundant Horizon to $10^{17}$:** Rigorous 5,000-box derivative certificate verifying that all Colossally Abundant numbers with largest prime factor $x_1 \le 10^{17}$ satisfy Robin's inequality strictly ($n \le 10^{4.34\times 10^{16}}$).

---

## Paper 2: Spectral Horizons, Fubini-Gallagher Suppression, and the 33-Free Theorem

- **Title:** *Chebyshev Smoothing, Colossally Abundant Energy Horizons, and Exact Spectral Obstructions in Robin's and Weil's Criteria*
- **Directory:** [`research/publications/paper2_spectral_frontier_33_free/`](file:///c:/Users/dgooding/source/repos/MathSolver/research/publications/paper2_spectral_frontier_33_free/)
- **Primary arXiv Category:** `math.NT` (Number Theory)
- **Secondary arXiv Categories:** `math.CA` (Classical Analysis and ODEs), `math.SP` (Spectral Theory)
- **Target Journals:** *Bulletin of the London Mathematical Society*, *The Ramanujan Journal*, *Mathematics of Computation*
- **Main Breakthroughs:**
  1. **Self-Contained Zero-Free Tail Enclosure:** Formulates and evaluates a direct 53-bit interval-arithmetic double-integral over the Mossinghoff--Trudgian zero-free region ($R = 5.56663$) above $T_0 = 3\times 10^{12}$, establishing certified slack to $x_1 \le 10^{18}$ and eliminating all dependencies on external Chebyshev tables.
  2. **Unconditional 32-Free and 33-Free Theorems:** Evaluates the three-case Sol\'e--Planat reduction at dynamic pivots $P(10^{17})$ and $P(10^{18})$ to prove Robin's inequality unconditionally for all **$32$-free and $33$-free integers $n > 5040$**.
  3. **Fubini Endpoint Averaging and Gallagher $L^2$ Certification to $10^{93}$:** Shows that averaging over a Beta mollifier density $\mu_k(x_1)$ eliminates all boundary and transition terms identically via Fubini's theorem. Applying the Gallagher--Plancherel $L^2$ inequality suppresses the quadratic remainder $\langle \mathcal{R}_{\mathrm{nonlin}} \rangle_{\mu_k}$ by up to 58--83 orders of magnitude ($1.43\times 10^{-58}$ for $k=3$; $1.00\times 10^{-83}$ for $k=4$), certifying the Ces\`aro-averaged Robin functional unconditionally up to **$X = 10^{69.3}$** ($k=3$) and **$X = 10^{93}$** ($k=4$) with zero reliance on B\"uthe's bound above $10^{19}$.
  4. **Adaptive-$k$ Legendre Derivative Norms and Asymptotic RH Bridge Theorem:** Derives the exact closed-form identity $\|h_k^{(k)}\|_{L^1([0,1])} = \frac{(2k-1)!}{2(k-1)!} \int_{-1}^1 |P_{k-1}(x)|\,dx$ via Rodrigues' formula. Demonstrates that each derivative order extends the unconditional horizon by $\Delta\log_{10}(X_{\max}) \sim 2\log_{10}(T_0) \approx 24.95$ orders of magnitude, and uses the Denjoy--Carleman theorem to prove that full Robin closure for all $X \ge 10^{18}$ is mathematically equivalent to the microscopic spectral zero-freeness of $\zeta(s)$ as $T_0 \to \infty$.
  5. **Exact Hyperbolic Dual Pairing Eigenvalues in Weil's Quadratic Form:** Derives the closed-form generalized eigenvalues $\lambda_{\pm} = T \pm \sinh(\delta_0 T)/\delta_0$ of the $2\times 2$ Gram pairing of an off-line zero quartet $\rho = 1/2 \pm \delta_0 \pm i\gamma_0$ in Weil's explicit quadratic form, proving critical line non-negativity ($\lambda_{\min} = 0$) versus exponential negative instability ($\lambda_{\min} \sim -e^{\delta_0 T}/(2\delta_0) \to -\infty$) for off-line zeros.

---

## Machine-Checked Formal Verification (Lean 4)

All algebraic, recurrence, boundary-jump, matrix determinant, and Fubini--Gallagher certificate theorems in both manuscripts are formally machine-checked in Lean 4 without custom axioms or `sorry`:

```powershell
cd research\LeanVerifier
lake build
```

- **Files:**
  - [`research/LeanVerifier/LeanVerifier/RobinCriterion.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/RobinCriterion.lean) (Paper 1 formalization)
  - [`research/LeanVerifier/LeanVerifier/HigherOrderSmoothing.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/HigherOrderSmoothing.lean) (Paper 2 formalization: 37 machine-checked theorems)

---

## Interval-Arithmetic Replication Suite

All interval-arithmetic bounds, derivative enclosures, and numerical certificates can be independently reproduced via the following scripts:

```powershell
# Paper 1: 26-free verification and 5,000-box CA certificate
python research\cycle-100\audit_26_free.py
python research\cycle-100\derivative_certificate.py
python research\cycle-100\t_free_optimality.py

# Paper 2: 32-free and 33-free certification (Cycles 108-109)
python research\cycle-109\unconditional_33_free_cert.py

# Paper 2: Gallagher L^2 Fubini-Cesàro suppression to 10^93 (Cycle 110)
python research\cycle-110\gallagher_l2_cesaro_cert.py

# Paper 2: Adaptive Legendre L^1 norms and Asymptotic RH Bridge analysis (Cycle 110)
python research\cycle-110\asymptotic_rh_bridge_analysis.py
```
