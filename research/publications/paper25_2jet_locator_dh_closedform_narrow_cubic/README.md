# Paper 25 (Cycle 21 — Tier B Structural Mechanisms)

**Title:** $2\times 2$ Legendre-Jet Block Sherman–Morrison Invariance & Eigenvalue-Free Elliptic Zero Reconstruction, Closed-Form Davenport–Heilbronn Local/Composite Defect Laws, and Pure Cubic / Narrow Class-Group Escapes from 2-Torsion Genus-Trapping

## Contents
- `legendre_2jet_dh_closedform_narrow_cubic.tex` — Standalone LaTeX manuscript.
- `code/reproduce.py` — One-command reproduction script running all three Cycle 21 certificates and the independent `[R1]`–`[R6]` adversarial red-team audit.

## Reproduction
```powershell
python research\publications\paper25_2jet_locator_dh_closedform_narrow_cubic\code\reproduce.py
```

## Lean 4 Formal Kernel
Appended to `research/LeanVerifier/LeanVerifier/WeilFormReduction.lean` (`61` theorems total across Cycles 5–24, 0 `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]` only):
- `legendre_2jet_schur_rank_invariance`
- `dh_closed_form_prime_square_and_composite_defect`
- `cubic_norm_asymmetry_escapes_2torsion`
- `narrow_classgroup_ufd_sign_deficit`

## Post-RH Context
Nothing in this manuscript assumes or proves RH, GRH, or BSD ([`STATUS.md`](../../../STATUS.md)). All three results—eigenvalue-free elliptic first-zero reconstruction, closed-form Davenport–Heilbronn multiplicativity defect laws, and non-abelian cubic / narrow class-group Dedekind–Robin escapes—remain standalone mathematics following Alpöge's November 2026 proof of classical RH and Dirichlet GRH.
