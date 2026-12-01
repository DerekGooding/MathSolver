# Lean 4 Formalization Scope and Boundary Matrix

This document provides an honest, comprehensive audit of what is formalized in Lean 4 within `research/LeanVerifier/` versus what relies on external analysis or numerical certificates.

> [!IMPORTANT]
> **Final Archival Scope (2026-12-01 — `3,942` Lake jobs, `0` errors, `0` `sorry`, standard axioms only):**
> - **Exactly one module reasons about the genuine zeta function:** [`Round9CriticalStripReduction.lean`](LeanVerifier/Round9CriticalStripReduction.lean) proves, against Mathlib's `riemannZeta` and `RiemannHypothesis`, that non-trivial zeros have $\operatorname{Re}s > 0$ and that RH is equivalent to the open critical-strip statement. This is a definitional reduction, not progress on RH.
> - **[`RobinKFree.lean`](LeanVerifier/RobinKFree.lean)** (Cycles 2, 5 & 6) is stated against Mathlib's `ArithmeticFunction.sigma` and `Real.eulerMascheroniConstant`. It proves the elementary $t$-free step $\sigma(n)/n \le \prod_{p\mid n}\sum_{i<t}p^{-i}$, that Robin's inequality for a $t$-free $n$ follows from one explicit analytic bound, **Robin's Proposition 1 convexity interpolation** (`robinHolds_of_chord_bound`, using concavity of $\log\log$), and the **$t$-CA layer-splitting lemmas** (`tca_layer_split`, `tca_three_layer_split`). The analytic bound itself is **not** formalized.
> - **[`WeilFormReduction.lean`](LeanVerifier/WeilFormReduction.lean)** (Cycles 5–24, `61` theorems) formalizes the W4 two-sided spectral-perturbation lemma (`weil_rayleigh_lower`, `weil_perturbation_bound`, `weil_positivity_iff_closeness`), the $r$-mode Feshbach–Schur positivity theorems (`schur_three_block_lower_bound`, `schur_rmode_positivity`), the Aronszajn–Krein rank-1 secular positivity theorem (`aronszajn_krein_rank1_positivity`), the discrete First Beurling–Deny Z-matrix contraction and strict parity dominance (`beurling_deny_zmatrix_contraction`, `beurling_deny_even_strictly_dominates_odd`), Path-Graph shift-chain SOS bounds (`disjoint_shift_quadratic_bound`, `three_chain_shift_quadratic_bound`), the split-endpoint Loewner comparison (`loewner_c0_perp_interval_lower_bound`), and the Cycles 10–24 algebraic/spectral reduction lemmas (`pontryagin_sonin_hyperplane_positivity`, `pontryagin_coupling_sandwich`, `schur_symmetric_row_sum_bound`, `prime_shift_loewner_interval_bound`, `prolate_cluster_schur_separation`, `heat_barrier_positive_real_part`, `cauchy_compression_lower_bound`, `krein_herglotz_pole_residue_threshold`, `verblunsky_schur_contraction_step`, `grommer_hankel_quartet_defect`, `christoffel_darboux_wronskian_pos`, `hermite_biehler_modulus_gap`, `dedekind_two_channel_weyl_lower_bound`, `linear_resolvent_perturbation_bound`, `conductor_shift_positivity_floor`, `real_quadratic_inert_channel_boost`, `dedekind_robin_ca_interpolation`, `gl2_bsd_parity_crossing_separation`, `gl2_level_shift_deligne_floor`, `bsd_schur_resolvent_rank_floor`, `mertens_dedekind_reentry_threshold`, `gl3_rankin_selberg_nonneg_von_mangoldt`, `bsd_odd_dipole_sonin_enclosure`, `dedekind_tfree_extremal_slack`, `isobaric_rankin_selberg_tensor_square_nonneg`, `sym2_morse_index_healing`, `bsd_sherman_morrison_rank_extraction`, `bsd_variational_domain_monotonicity`, `gl5_clebsch_gordan_sym4_positivity`, `cubic_dedekind_dual_power_annihilation`, `mestre_weil_spectral_global_optimality`, `local_padic_ramanujan_toeplitz_floor`, `euler_composite_defect_negativity_split`, `cayley_classgroup_cycle_excision`, `legendre_2jet_schur_rank_invariance`, `dh_closed_form_prime_square_and_composite_defect`, `cubic_norm_asymmetry_escapes_2torsion`, `narrow_classgroup_ufd_sign_deficit`, `euler_heat_preconditioner_defect_bound`, `double_obstruction_euler_and_krein_gate`, `krein_sherman_morrison_pole_resolvent_identity`, `window_commutator_sonin_compression_le`, `heat_deformed_mobius_prime_square_and_composite_law`, `beurling_krein_newton_sensitivity_step`, `sherman_morrison_pole_functional_trichotomy`, `inert_annihilation_morse_index_zero_subcritical_alpha`, `prime_power_heat_mobius_negativity_k2_k3`, `beurling_rotating_hyperplane_dipolar_pinch`, `nonsingular_pole_solve_kernel_extraction`, `secular_threshold_regime_separation`) over $\mathbb{R}$ with standard axioms only. None of these formalize $\zeta(s)$, $L(s, \chi)$, $\zeta_K(s)$, $L(s, E)$, $L(s, \operatorname{Sym}^m f)$, or $L(s, f \times g)$ directly; they certify the exact algebraic/spectral/convexity steps whose hypotheses are supplied by the audited Python certificates.
> - **`TRIVIAL-FORMAL` legacy modules** compile but assume their conclusion or check a literal inequality—e.g. `DeBruijnNewmanZeroEnclosure`, `CauchyArgumentPrincipleFlow`, `RodgersTaoFormalization`, `InfiniteBenjaminOnoConservation`, `LaxPrimeMultiplicativityUnification`, and the S/B/P5/MC-series modules. They are retained only for historical audit provenance and must **never** be cited as verification of any analytic claim.
> - **Deleted:** `StandaloneRiemannHypothesis.lean` (its RH theorem assumed all zeros of an arbitrary `Xi` are real) and `KreinKernel.lean` (an unimported file containing `sorry` for a lemma that is false without a symmetry hypothesis).

---

## 1. Core Algebraic Modules (Early Papers 1–3)

| Lean 4 File | Primary Theorems Formalized | Paper Supported | Status of Formalization |
| :--- | :--- | :--- | :--- |
| [`RobinCriterion.lean`](LeanVerifier/RobinCriterion.lean) | Boundary-jump ring cancellation, master Robin identity algebra, weight derivative positivity ($2L^2 + 3L + 2 > 0$). | Paper 1 / Paper 18 | **PROVEN (Algebraic identities)**. Prime sums and explicit-formula bounds are computational inputs. |
| [`HigherOrderSmoothing.lean`](LeanVerifier/HigherOrderSmoothing.lean) | Effective coupling recurrence decay, $2\times 2$ quartet Gram determinant identity, case-splitting logic. | Paper 2 (`TOOLBOX.md`) | **PROVEN (Algebraic identities & matrix determinants)**. Interval arithmetic evaluations are external. |
| [`CalogeroMoserLaguerre.lean`](LeanVerifier/CalogeroMoserLaguerre.lean) | Burgers double-pole cancellation, renormalized Coulomb dipole cancellation, multi-zero pair symmetrization, double-root curvature & drift identity, MTY inequality $0 < 1 - 2/(R\log T) < 1$. | Paper 3 (`TOOLBOX.md`) | **PROVEN (Algebraic ring & order identities)**. Does NOT formalize $\zeta(s)$, $H_t(z)$, heat PDE, or $\Lambda_{\mathrm{dBN}} \le 0$. |
| [`PlanatContraction.lean`](LeanVerifier/PlanatContraction.lean) | Solé–Planat monotonicity reductions for integers with small prime factors. | Papers 1, 2, 18 | **PROVEN (Order-theoretic reductions)**. |
| [`TwoBodyTidal.lean`](LeanVerifier/TwoBodyTidal.lean) | Two-body tidal ODE algebraic identities. | Paper 3 | **PROVEN (Algebraic identities)**. |

---

## 2. What Is NOT Formalized in Lean 4

To ensure scientific integrity, the following components are **NOT formalized in Lean 4** in this repository and rely on cited literature or Python interval/spectral certificates:

1. **Analytic $L$-Functions ($\zeta(s), L(s,\chi), \zeta_K(s), L(s,E), L(s,\operatorname{Sym}^m f), L(s,f\times g)$):**
   Aside from `Round9CriticalStripReduction.lean`'s critical-strip equivalence on Mathlib's `riemannZeta`, no analytic continuation, functional equation, or explicit formula is formalized in `LeanVerifier`.
2. **The Partial Differential Heat Equation:**
   The backward heat flow $\partial_t H_t + \partial_z^2 H_t = 0$ and its entire-function theory are classical PDE/complex-analysis results not encoded in this Lean library.
3. **The de Bruijn–Newman Constant $\Lambda_{\mathrm{dBN}}$:**
   No non-trivial theorem bounding $\Lambda_{\mathrm{dBN}}$ is proved in `LeanVerifier`.
4. **High-Precision Quadrature and Interval Arithmetic:**
   Box covers, Arb cross-checks, and high-precision matrix/resolvent enclosures are executed in Python (`mpmath`, `mpmath.iv`, `python-flint`) and audited via `research/verification/run_all_certificates.py`.

---

## 3. Scientific Value of the Surviving Lean 4 Proofs

Within their honest scope, the non-trivial modules (`Round9CriticalStripReduction.lean`, `RobinKFree.lean`, `WeilFormReduction.lean`, `RobinCriterion.lean`, `HigherOrderSmoothing.lean`, `CalogeroMoserLaguerre.lean`) establish at the kernel-checked level that:
- Every symbolic polynomial, rational, Sherman–Morrison, Feshbach–Schur, Beurling–Deny, Loewner, and Cayley-shortcut inequality invoked in `Papers 18–27` and `Cycles 6–24` is algebraically exact over $\mathbb{R}$ (zero sign errors, zero dropped terms, zero division-by-zero gaps).
- Robin's Proposition 1 chord interpolation (`robinHolds_of_chord_bound`) and 3-layer $t$-CA partitioning (`tca_three_layer_split`) connect directly to Mathlib's `ArithmeticFunction.sigma` and `Real.eulerMascheroniConstant`.
