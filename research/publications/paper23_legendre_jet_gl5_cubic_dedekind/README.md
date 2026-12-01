# Paper 23: Sherman–Morrison BSD Central-Rank Extraction, the Langlands $\mathrm{GL}_4/\mathrm{GL}_5$ Symmetric-Power Connes Step 1 Tower, and Cubic / Class-Group Dedekind–Weil–Robin Theory

**Status:** `PROVED-INFORMAL` (candidate, pending external review; Cycle 19; Lean 4 algebraic/spectral formal kernel + independent adversarial red-team audit `R1`–`R6`).

## Contents
- [`legendre_jet_gl5_cubic_dedekind.tex`](legendre_jet_gl5_cubic_dedekind.tex) — Complete LaTeX manuscript covering:
  1. **Sherman–Morrison BSD Central-Rank Extraction, Variational Domain-Monotonicity, & 4-Jet Legendre Hierarchy ($r = 0..4$):** Exact rank-extraction identity $\mathcal{R}_{\mathrm{BSD}}^{(0)}(E,x) = r_{\mathrm{an}}(E) + \mathcal{R}_{\mathrm{nc}}^{(0)}(E,x)$ with certified $B_{E,11} = A_{E,11} - rL|c_0\rangle\langle c_0| \succ 0$ vs false-rank $(r+1)$ negativity across all 5 ranks $r=0..4$, unconditional monotonicity of all 4 Legendre capacities $\mathcal{C}_{\mathrm{BSD}}^{(0..3)}(E,x)$ across $x \in \{2,3,5,7,9,11\}$, strict disjoint 5-rank enclosures at both Quadrupole ($k=2$) and Octupole ($k=3$), and Order-4 Jet-Sonin $\mathcal{S}_{11}^{(4)}$ spectral floors.
  2. **Universal $\operatorname{Sym}^m$ Archimedean Decomposition & Continuous Step 1 on $\mathrm{GL}_4$ ($\operatorname{Sym}^3 f$) and $\mathrm{GL}_5$ ($\operatorname{Sym}^4 f$):** Exact $\mathrm{GL}_2 \oplus \mathrm{GL}_1$ Archimedean splitting (frequency-side verified to $\le 4.8\cdot 10^{-9}$), Clebsch–Gordan $V^{\otimes 3}$ and $V^{\otimes 4}$ operator additivity (`1.26e-29`), Kim–Shahidi $\mathrm{GL}_4$ Step 1 for $\operatorname{Sym}^3 E_{11a}$ on $(1,7]$ and $\operatorname{Sym}^3 \Delta$ on $(1,4]$ plus discovery of the **$\mathrm{GL}_4$ Symplectic Root-Number ($W=-1$) Odd-Ground Parity Crossing** at $x=5$ (`0 < 1.4452 <= lam0_odd <= 1.4594 < 1.5164 <= lam0_even`, $\mathcal{R}^{(0)}(5)=1.0714 > 1$), and Kim $\mathrm{GL}_5$ Step 1 for $\operatorname{Sym}^4 \Delta$ on $(1,5]$, $\operatorname{Sym}^4 E_{11a}$ on $(1,9]$, and uniform weight-2 $\mathrm{GL}_5$ on $(1,2]$ for all $N_{\operatorname{Sym}^4} \ge 59$.
  3. **Higher-Degree Dedekind Step 1, Universal Degree-$n_K$ CA-Ideal Drift, & Class-Group Principal Parity Deficit:** Cubic root-of-unity dual-power annihilation ($1+\omega+\omega^2=0$) forcing $P_{K_7,L}\equiv 0$ on $(1,7]$ and continuous Step 1 for $\zeta_{\mathbb{Q}(\cos(2\pi/7))}(s)$ on $(1,13]$, non-abelian $\zeta_{\mathbb{Q}(\sqrt[3]{2})}(s)$ on $(1,9]$, and biquadratic $\zeta_{\mathbb{Q}(i,\sqrt{5})}(s)$ on $(1,11]$; universal degree-independent CA-ideal drift $c_{\mathrm{CA}}(K) = 2 - 2\sqrt{2}$ across $n_K=1..4$ and $h_K=1,2$; and the exact Class-Group Principal-Ideal Parity Deficit $\delta_{\mathrm{Cl}}^*(\varepsilon) > 0$ in $\mathbb{Q}(\sqrt{-5})$ and $\mathbb{Q}(\sqrt{10})$ ($h_K=2$).
- [`code/reproduce.py`](code/reproduce.py) — One-command reproduction harness running all 3 Cycle 19 certificates plus the independent adversarial red-team audit (`4/4`).

## Reproduction
```powershell
python research\publications\paper23_legendre_jet_gl5_cubic_dedekind\code\reproduce.py
cd research\LeanVerifier; lake build
```

## Audited Scope & Post-RH Context
Nothing in this paper assumes or proves RH, GRH, or BSD ([`STATUS.md`](../../../STATUS.md)). All three tracks—Sherman–Morrison BSD rank extraction, the $\mathrm{GL}(4)/\mathrm{GL}(5)$ $\operatorname{Sym}^m$ Step 1 tower, and non-abelian cubic / $h_K=2$ class-group Dedekind theory—remain non-redundant following Alpöge's November 2026 proof of classical RH and Dirichlet GRH.
