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

## Paper 2: Chebyshev Smoothing, Unconditional 33-Free Integers, and Spectral Obstructions

- **Title:** *Chebyshev Smoothing, Unconditional 33-Free Integers, and Exact Spectral Obstructions in Robin's and Weil's Criteria*
- **Directory:** [`research/publications/paper2_spectral_frontier_33_free/`](file:///c:/Users/dgooding/source/repos/MathSolver/research/publications/paper2_spectral_frontier_33_free/)
- **Primary arXiv Category:** `math.NT` (Number Theory)
- **Secondary arXiv Categories:** `math.CA` (Classical Analysis and ODEs), `math.SP` (Spectral Theory)
- **Target Journals:** *Bulletin of the London Mathematical Society*, *The Ramanujan Journal*, *Mathematics of Computation*
- **Main Breakthroughs:**
  1. **Self-Contained Zero-Free Tail Enclosure:** Formulates and evaluates a direct 2,000-slice interval-arithmetic double-integral over the Mossinghoff--Trudgian zero-free region ($R = 5.56663$) above $T_0 = 3\times 10^{12}$, explicitly accounting for off-line attenuation $x_1^{\beta-1} = e^{-\delta(u)\log x_1}$ to establish certified pointwise slack to $x_1 \le 10^{18}$ and eliminate all dependencies on external Chebyshev tables.
  2. **Unconditional 32-Free and 33-Free Theorems:** Evaluates the three-case Sol\'e--Planat reduction at dynamic pivots $P(10^{17})$ and $P(10^{18})$ to prove Robin's inequality unconditionally for all **$32$-free and $33$-free integers $n > 5040$**, surviving a $+100\%$ degradation of $R$ or a $-40\%$ reduction of $T_0$.
  3. **Higher-Order Chebyshev Smoothing, Rodrigues--Legendre Norms, and the Un-Smoothing Obstructions:** Shows that averaging the linear oscillatory integral over a Beta mollifier density $\mu_k(x_1)$ eliminates the linear transition integral $I_{\mathrm{trans}}$ identically via Fubini's theorem and satisfies the exact Rodrigues--Legendre identity $\|h_k^{(k)}\|_{L^1([0,1])} = \frac{(2k-1)!}{2(k-1)!} \int_{-1}^1 |P_{k-1}(x)|\,dx$, while proving that higher-order endpoint averaging cannot extend pointwise Robin bounds beyond the classical $x_1 \lesssim T_0^2$ horizon due to the un-smoothed zero-frequency diagonal of the quadratic jump remainder $\Delta(x_1)^2 \ge 0$ and the $O(\tau x_1^{\beta-1}/\log x_1)$ un-smoothing penalty.
  4. **Exact Hyperbolic Dual Pairing Eigenvalues in Weil's Quadratic Form:** Derives the closed-form generalized eigenvalues $\lambda_{\pm} = T \pm \sinh(\delta_0 T)/\delta_0$ of the $2\times 2$ Gram pairing of an off-line zero quartet $\rho = 1/2 \pm \delta_0 \pm i\gamma_0$ in Weil's explicit quadratic form, proving critical line non-negativity ($\lambda_{\min} = 0$) versus exponential negative instability ($\lambda_{\min} \sim -e^{\delta_0 T}/(2\delta_0) \to -\infty$) for off-line zeros.

---

## Machine-Checked Formal Verification (Lean 4)

All algebraic, recurrence, boundary-jump, and matrix determinant identities in both manuscripts are formally machine-checked in Lean 4 without custom axioms or `sorry`:

```powershell
cd research\LeanVerifier
lake build
```

- **Files:**
  - [`research/LeanVerifier/LeanVerifier/RobinCriterion.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/RobinCriterion.lean) (Paper 1 formalization)
  - [`research/LeanVerifier/LeanVerifier/HigherOrderSmoothing.lean`](file:///c:/Users/dgooding/source/repos/MathSolver/research/LeanVerifier/LeanVerifier/HigherOrderSmoothing.lean) (Paper 2 formalization)

---

## Interval-Arithmetic Replication Suite

All interval-arithmetic bounds, derivative enclosures, and numerical certificates can be independently reproduced via the following scripts:

```powershell
# Paper 1: 26-free verification and 5,000-box CA certificate
python research\cycle-100\audit_26_free.py
python research\cycle-100\derivative_certificate.py
python research\cycle-100\t_free_optimality.py

# Paper 2: Self-contained 2,000-slice ZFR double-integral enclosure (Cycle 103)
python research\cycle-103\direct_zfr_interval_cert.py

# Paper 2: Unconditional 32-free and 33-free certification (Cycle 109)
python research\cycle-109\unconditional_33_free_cert.py
```
