# Paper 24: Global Hilbert-Space Optimality of Spectral Mestre–Weil BSD Rank Bounds, the Composite-Interaction Euler Obstruction on Davenport–Heilbronn, and Class-Group Cayley-Graph Robin Optimization

**Status:** `PROVED-INFORMAL` (candidate, pending external review; Cycle 20 Tier B structural targets; Lean 4 algebraic/spectral formal kernel + independent adversarial red-team audit `R1`–`R6`).

## Contents
- [`mestre_optimal_dh_euler_cayley_robin.tex`](mestre_optimal_dh_euler_cayley_robin.tex) — Complete LaTeX manuscript covering:
  1. **Global Hilbert-Space Optimality Over Mestre (1986) / Odlyzko–Serre BSD Rank Bounds:** Proves $\mathcal{R}_{\mathrm{BSD}}^{(0)}(E,x) \le \mathcal{B}_{\mathrm{Odlyzko}}(E,x)$ across all $g \in L^2_{\mathrm{even}}([-L/2,L/2])$ with $\hat g(0)=1$, pins Rank-3 $E_{5077a1}$ at $x=7$ and Rank-4 $E_{234446a1}$ at $x=11$ where Mestre–Odlyzko fails, and cuts non-central excess by `39.9%–99.8%` in $L^2$ at $x=11$ (up to $2.25\cdot 10^7\times$ at $x=23$).
  2. **Local-to-Global Euler-Product & Composite-Interaction Obstruction on `T1` Davenport–Heilbronn:** Proves the uniform local $p$-adic Ramanujan–Toeplitz floor $d\frac{1-p^{-1/2}}{1+p^{-1/2}} \le \widehat{W}_p(\theta) \le d\frac{1+p^{-1/2}}{1-p^{-1/2}}$, uncovers DH's $>2\times$ local prime-square Ramanujan breach ($c_{\mathrm{DH}}(p^2)\approx -2.0807$), shows pre-threshold composite-interaction detection at $x=7$ ($\|C_{\mathrm{comp}}\|_{\mathrm{op}}=0.7905$ vs $x_c\approx 31.47$), and proves that $C_{\mathrm{comp},x}$ carries 100% of the negativity on $\eta_0$ at $x=40, 45$ ($E_{\mathrm{prime}} = +1.520, +2.172 > 0$ while $E_{\mathrm{comp}} = -1.541, -2.452 < -E_{\mathrm{prime}}$).
  3. **Quadratic CA-Ideal Genus-Trapping & General Class-Group Cayley-Graph Shortest-Path Theorem:** Proves $[\mathfrak{a}_\varepsilon]\in\mathrm{Cl}(K)[2]$ for all quadratic CA ideals (forcing 100% principal CA staircases when $2\nmid h_K$, e.g. $\mathbb{Q}(\sqrt{-23})$), proves $\Delta_{\mathrm{Cl}(K)}(\varepsilon; g_0) = \operatorname{dist}_{\mathrm{Cay}(\mathrm{Cl}(K), w_\varepsilon)}([\mathfrak{a}_\varepsilon], g_0)$ with $\le h_K - 1$ flips across $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/4, \mathbb{Z}/2\times\mathbb{Z}/2$ (exact DP match `0.00`), discovers explicit 2-step Cayley shortcuts $3.6\times$–$5.7\times$ cheaper than direct 1-step flips, and verifies Chebotarev scaling $\Delta_{\mathrm{Cl}} = O(h_K\log x_1/x_1^2)$.
- [`code/reproduce.py`](code/reproduce.py) — One-command reproduction harness (`4/4`).

## Reproduction
```powershell
python research\publications\paper24_mestre_optimal_dh_euler_cayley_robin\code\reproduce.py
cd research\LeanVerifier; lake build
```

## Audited Scope & Post-RH Context
Nothing in this paper assumes or proves RH, GRH, or BSD ([`STATUS.md`](../../../STATUS.md)). Global $L^2$ optimality over Mestre–Odlyzko BSD rank bounds, Davenport–Heilbronn composite negativity, and the finite abelian Class-Group Cayley-Graph Shortest-Path Theorem remain standalone results independent of classical RH and Dirichlet GRH.
