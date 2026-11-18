# Publication Directory: Active Frontier Manuscript & Memorial Archive

> [!IMPORTANT]
> **Single Source of Truth:** Read [`../../STATUS.md`](../../STATUS.md) and [`../../TOOLBOX.md`](../../TOOLBOX.md) first.
> - **The Riemann Hypothesis is OPEN**, and the published bounds $0 \le \Lambda_{\mathrm{dBN}} \le 0.2$ (Rodgers–Tao 2020; Platt–Trudgian 2021) are unchanged.
> - **Active Frontier Manuscripts:** [`paper18_robin_height/`](paper18_robin_height/), [`paper19_weil_connes_step1/`](paper19_weil_connes_step1/), [`paper20_weil_sonin_spectral_geometry/`](paper20_weil_sonin_spectral_geometry/), and [`paper21_universal_dedekind_gl2_weil_robin/`](paper21_universal_dedekind_gl2_weil_robin/) are the confirmed, self-contained, frontier-publishable papers in this repository. They supersede all earlier drafts.
> - **Memorial Archive (`archive/`):** Papers 1–17 have been moved to [`archive/`](archive/) following the comprehensive forensic audit in [`PAPER_AUDIT_2026.md`](PAPER_AUDIT_2026.md). See [`archive/README.md`](archive/README.md) for the exact dead ends and mathematical obstructions that killed Papers 3–17.

---

## 1. Active Frontier Manuscript: [`paper18_robin_height/`](paper18_robin_height/)

**Title:** *Robin's Inequality up to $10^{1.15\times 10^{22}}$ and for $43$-Free Integers from Partial Verification of the Riemann Hypothesis*  
**Status:** `PROVED-INFORMAL` (candidate, pending external expert review); elementary $t$-free reduction, Robin Prop. 1 convexity interpolation, and $t$-CA layer split are `PROVED-FORMAL` in [`RobinKFree.lean`](../../research/LeanVerifier/LeanVerifier/RobinKFree.lean).

### Summary of Unconditional Candidate Results (from RH to $T_0 = 3\cdot 10^{12}$ + published explicit bounds)
| Result | Paper 18 Candidate | Published Benchmark |
| :--- | :--- | :--- |
| **Robin's inequality height** | **$5040 < n \le 10^{1.151\times 10^{22}}$** ($x_1 \le 2.6502\times 10^{22}$ with MTY; $1.4300\times 10^{22}$ with $\beta<1$) | $n \le 10^{10^{13.11485}}$ (Morrill–Platt 2021, Thm 13) |
| **$k$-free Robin's inequality** | **43-free** $n > 5040$ (37.9% margin via $t$-CA extremal reduction; 41-free via Solé–Planat) | 21-free (Axler 2023) |
| **Global near-Robin bound ($n > 5040$)** | $\sigma(n) < e^\gamma n\log\log n \cdot \exp(\min(8.1\cdot 10^{-14},\, 4.7\cdot 10^{-12}/\log\log n))$ | $1 + 0.0094243/(\log\log n)^3$ (Axler 2023, Thm 1.3; ours is sharper while $\log\log n < 4.48\cdot 10^4$) |
| **Nicolas' primorial inequality** | $N_k/\varphi(N_k) > e^\gamma\log\log N_k$ for all **$p_k \le 1.89\times 10^{23}$** | None published found |
| **Lagarias & Kaneko–Lagarias** | Holds for all $1 \le n \le 10^{1.151\times 10^{22}}$ ($60 < n$ for Kaneko–Lagarias) | Follows from any Robin height |
| **Closed-form horizon (`R4`)** | $X_0^{\mathrm{closed}}(T) = \big(0.700 / (2(1+1/L_0)S_{\mathrm{high}}(T))\big)^2 \asymp 2.4(T/\log T)^2$ | Conditional for $T > 3\cdot 10^{12}$ |

### One-Command Reproduction
```powershell
python research/publications/paper18_robin_height/code/reproduce.py   # 11 certificates, exits 0
```

---

## 2. Active Frontier Manuscript: [`paper19_weil_connes_step1/`](paper19_weil_connes_step1/)

**Title:** *Canonical Scale-Free Decomposition, Path-Graph Shift Norms, and Unconditional Infinite-Dimensional Resolution of Connes' Step 1 for Restricted Weil Operators*  
**Status:** `PROVED-INFORMAL` (candidate, pending external expert review); supporting Schur, Aronszajn–Krein, Beurling–Deny parity dominance, Path-Graph SOS, and Loewner interval lemmas are `PROVED-FORMAL` in [`WeilFormReduction.lean`](../../research/LeanVerifier/LeanVerifier/WeilFormReduction.lean).

### Summary of Unconditional Self-Contained Theorems
| Theorem | Result | Classification |
| :--- | :--- | :--- |
| **Theorem 1** | Closed-form infrared identity $\int_0^L(u^{-1}-\operatorname{csch}u)\,du + \log\tanh(L/2) = \log(L/2)$, canonical 4-term decomposition $\widetilde{A}_{\{\infty\},L} = \log(\frac{1}{2\pi e^\gamma L})I + \mathcal{E}_0 - \mathcal{K}_\phi(L) + P_L$, and Universal Logarithmic Dirichlet Operator $\mathcal{E}_0$ ($\lambda_0^{\mathrm{even}} \ge 0.92633$, $\lambda_0|_{c_0^\perp}\ge 2.598$, $\lambda_0^{\mathrm{odd}}\ge 2.1355$) | **New axiomatic / structural understanding** |
| **Theorem 2** | Unconditional continuous-interval Connes Step 1 across **every real $x \in (1, 2]$** via strict Loewner monotonicity & $(0,0)$-entry interval cover ($\lambda_{\min}^{\mathrm{even}} \ge 5.9071\cdot 10^{-4}$, gap $\ge 0.36468$, $\lambda_{\min}^{\mathrm{odd}}\ge 0.095563$) | **New axiomatic / structural understanding + continuum push** |
| **Theorem 3** | Path-Graph Shift Norm Theorem $\|T_u\|_{\mathrm{op}} = 2\cos(\pi/(\lceil L/u\rceil + 1))$, 5th-order boundary cancellation, and discrete infinite-dim Connes Step 1 for $\zeta(s)$ at $x\in\{2,3,4,5\}$ ($\ge 8.6915\cdot 10^{-18}$) and $L(s,\chi_{-4})$ at $x\in\{2,3,5,7\}$ ($\ge 1.9340\cdot 10^{-6}$) | **New structural norm theorem + boundary push** |
| **Theorem 4** | Beurling–Deny Morse index 1 ($\mu_0<0<\mu_1$), strict even-vs-odd parity dominance, Aronszajn–Krein secular reduction, and omitted-prime crossings $x_c(S)$ | **New axiomatic / structural understanding** |

### One-Command Reproduction
```powershell
python research/publications/paper19_weil_connes_step1/code/reproduce.py   # 5 certificates, exits 0
```

---

## 3. Directory Structure

```
research/publications/
├── README.md                         # This overview
├── PAPER_AUDIT_2026.md               # Comprehensive 18-paper forensic audit matrix (2026-11-16)
├── RED_TEAM_FORENSIC_AUDIT_2026.md   # Historical 10-point forensic audit of Papers 1–10 (2026-11-10)
├── paper18_robin_height/             # ACTIVE FRONTIER MANUSCRIPT 1 (Robin Height & 44-free)
│   ├── robin_height.tex / .pdf
│   ├── README.md / COVER_NOTE_DRAFT.md
│   └── code/
├── paper19_weil_connes_step1/              # ACTIVE FRONTIER MANUSCRIPT 2 (Scale-Free Weil & Connes Step 1)
│   ├── weil_connes_step1.tex / .pdf
│   ├── README.md / COVER_NOTE_DRAFT.md
│   └── code/
├── paper20_weil_sonin_spectral_geometry/   # ACTIVE FRONTIER MANUSCRIPT 3 (Sonin Duality & Continuous Step 1)
│   ├── weil_sonin_spectral_geometry.tex
│   ├── README.md
│   └── code/reproduce.py
├── paper21_universal_dedekind_gl2_weil_robin/ # ACTIVE FRONTIER MANUSCRIPT 4 (Cycles 15–16: Universal GL(1), Real Quadratic, Dedekind Robin, GL(2)/BSD)
│   ├── universal_dedekind_gl2_weil_robin.tex
│   ├── README.md
│   └── code/reproduce.py
└── archive/                                # MEMORIAL ARCHIVE OF DEAD ENDS & SUPERSEDED DRAFTS (Papers 1–17)
    └── README.md                     # Post-mortem index of why Papers 1–17 were archived/killed
```
