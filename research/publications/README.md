# Publication Directory: Active Frontier Manuscript & Memorial Archive

> [!IMPORTANT]
> **Single Source of Truth:** Read [`../../STATUS.md`](../../STATUS.md) and [`../../TOOLBOX.md`](../../TOOLBOX.md) first.
> - **The Riemann Hypothesis is OPEN**, and the published bounds $0 \le \Lambda_{\mathrm{dBN}} \le 0.2$ (Rodgers–Tao 2020; Platt–Trudgian 2021) are unchanged.
> - **Active Frontier Manuscript:** [`paper18_robin_height/`](paper18_robin_height/) is the **only** confirmed, self-contained, frontier-publishable paper in this repository. It supersedes all earlier Robin/$k$-free drafts.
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

## 2. Directory Structure

```
research/publications/
├── README.md                         # This overview
├── PAPER_AUDIT_2026.md               # Comprehensive 18-paper forensic audit matrix (2026-11-16)
├── RED_TEAM_FORENSIC_AUDIT_2026.md   # Historical 10-point forensic audit of Papers 1–10 (2026-11-10)
├── paper18_robin_height/             # SOLE ACTIVE FRONTIER MANUSCRIPT & REPRODUCTION SUITE
│   ├── robin_height.tex              # LaTeX manuscript source
│   ├── robin_height.pdf              # Compiled PDF
│   ├── README.md                     # Detailed verification guide
│   ├── COVER_NOTE_DRAFT.md           # Draft cover note for external expert review
│   └── code/                         # Self-contained interval-arithmetic certificates (11 scripts)
└── archive/                          # MEMORIAL ARCHIVE OF DEAD ENDS & SUPERSEDED DRAFTS (Papers 1–17)
    └── README.md                     # Post-mortem index of why Papers 1–17 were archived/killed
```
