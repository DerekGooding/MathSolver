# Paper 26 (Cycle 22 — RH-Angled Frontier Mechanisms)

**Title:** Breaking Polymath15's $\zeta(\sigma_c)=2$ de Bruijn–Newman Barrier Floor via Non-Vanishing Euler-Heat Preconditioning, the `T1` $\times$ `T2` Double-Obstruction Weil/Krein Theorem, and the Sherman–Morrison Krein-Pole Resolvent & Prime-Commutator Laws

## Contents
- `euler_heat_double_obstruction_krein_resolvent.tex` — Standalone LaTeX manuscript.
- `code/reproduce.py` — One-command reproduction script running all three Cycle 22 certificates and the independent `[R1]`–`[R6]` adversarial red-team audit.

## Reproduction
```powershell
python research\publications\paper26_euler_heat_double_obstruction_krein\code\reproduce.py
```

## Lean 4 Formal Kernel
Appended to `research/LeanVerifier/LeanVerifier/WeilFormReduction.lean` (`53` theorems total, 0 `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]` only):
- `euler_heat_preconditioner_defect_bound`
- `double_obstruction_euler_and_krein_gate`
- `krein_sherman_morrison_pole_resolvent_identity`
- `window_commutator_sonin_compression_le`
