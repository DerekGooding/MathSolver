# Paper 27 (Cycle 23 — RH-Angled Frontier Mechanisms)

**Title:** The Gaussian Heat-Deformed Philip Hall Möbius Preconditioner on $H_t(z)$, the Beurling Critical Dilation Phase Boundary $\alpha_c(x) \to 1^-$, and the Universal Sherman–Morrison Pole-Functional Trichotomy Theorem

## Contents
- `heat_mobius_beurling_phase_pole_trichotomy.tex` — Standalone LaTeX manuscript.
- `code/reproduce.py` — One-command reproduction script running all three Cycle 23 certificates and the independent `[R1]`–`[R6]` adversarial red-team audit.

## Reproduction
```powershell
python research\publications\paper27_heat_mobius_beurling_phase_trichotomy\code\reproduce.py
```

## Lean 4 Formal Kernel
Appended to `research/LeanVerifier/LeanVerifier/WeilFormReduction.lean` (`61` theorems total across Cycles 5–24, 0 `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]` only):
- `heat_deformed_mobius_prime_square_and_composite_law`
- `beurling_krein_newton_sensitivity_step`
- `sherman_morrison_pole_functional_trichotomy`
- `inert_annihilation_morse_index_zero_subcritical_alpha`

## Post-RH Context
While Alpöge's November 2026 formal proof of classical RH resolves $\Lambda_{\mathrm{dBN}} = 0$ externally ([`STATUS.md`](../../../STATUS.md)), the Gaussian heat-deformed Philip Hall Möbius function $\mu_t(m)$, the Beurling critical dilation phase boundary $\alpha_c(x) \to 1^-$, and the Universal Sherman–Morrison Pole-Functional Trichotomy Theorem remain standalone combinatorial and spectral identities (further extended in Cycle 24; see [`TOOLBOX.md`](../../../TOOLBOX.md)).
