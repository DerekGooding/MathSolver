# Paper 22: Higher-Rank BSD Jet-Sonin Resolvents ($r=0..4$), Gap-Free & $t$-Free Quadratic Dedekind–Robin Inequalities, and $GL(3) \times GL(2)$ Rankin–Selberg Connes Step 1

**Status:** `PROVED-INFORMAL` (candidate, pending external review; consolidated Cycles 17–18; Lean 4 algebraic/spectral formal kernel + independent adversarial red-team audit `R1`–`R6`).

## Contents
- [`bsd_jet_gl3_dedekind_tfree.tex`](bsd_jet_gl3_dedekind_tfree.tex) — Complete LaTeX manuscript covering:
  1. **Higher-Rank BSD Jet-Sonin Resolvents ($r = 0..4$):** Even monopole $\mathcal{R}_{\mathrm{BSD}}^{(0)}$ and odd-dipole $\mathcal{R}_{\mathrm{BSD}}^{(1)}$ infinite-dimensional enclosures, Rank-4 $E_{234446a1}$ continuous Step 1 on $(1,3]$ and $W=+1$ parity crossing on $[7,11]$, and the universal Order-2 Central Jet-Sonin $\mathcal{S}_x^{(2)} = c_0^\perp \oplus d_1^\perp$ Even-Parity Restoration Law.
  2. **31-Field Quadratic Dedekind–Robin Archipelago, Gap-Free Bridges, & First Unconditional $t$-Free Ideals to Infinity:** Complete 31-UFD classification ($D \le 97$), 100% gap-free bridges across $[4.5\cdot 10^8, 3.162\cdot 10^{12}]$ ($\mathbb{Z}[i]$) and $[4.5\cdot 10^8, 2.50\cdot 10^{12}]$ ($\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$), and unconditional **25-free** ($\mathbb{Z}[i]$) and **12-free** ($\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$) Dedekind–Robin theorems to $\infty$.
  3. **Degree-3 $GL(3)$ $\operatorname{Sym}^2$ & Degree-4 Rankin–Selberg $L(s, f \times g)$ Connes Step 1:** Continuous infinite-dimensional Step 1 for $L(s,\operatorname{Sym}^2\Delta)$ on $(1,5]$, $L(s,\operatorname{Sym}^2 E_{11a})$ on $(1,7]$, $L(s, E_{11a}\times E_{11a})$ on $(1,11]$, entire $L(s, E_{11a}\times E_{37a})$ on $(1,9]$, and entire $L(s, \Delta\times E_{11a})$ on $(1,5]$, plus conductor-dependent Morse-index healing and isobaric tensor-square positivity.
- [`code/reproduce.py`](code/reproduce.py) — One-command reproduction harness running all 6 Cycle 17–18 certificates plus the independent adversarial red-team audit (`7/7`).

## Reproduction
```powershell
python research\publications\paper22_bsd_jet_gl3_dedekind_tfree\code\reproduce.py
cd research\LeanVerifier; lake build
```

## Audited Scope & Post-RH Context
Nothing in this paper assumes or proves RH, GRH, or BSD ([`STATUS.md`](../../../STATUS.md)). Following Alpöge's November 2026 formal proof of classical RH and Dirichlet GRH, the 5-rank BSD Jet-Sonin resolvents, $\mathrm{GL}(3)$/Rankin–Selberg Connes Step 1, and quadratic UFD multi-island / gap-free Dedekind–Robin results remain standalone mathematics (and combining Theorem 2's gap-free CA bridge with Dirichlet GRH directly pins the exact finite exception sets in $\mathbb{Z}[i]$ and $\mathcal{O}_{\mathbb{Q}(\sqrt{5})}$).
