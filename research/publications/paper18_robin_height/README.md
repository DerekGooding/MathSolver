# Paper 18 (draft): Robin's inequality up to 10^(1.155·10²²) and for 41-free integers

Main results, all from RH verified to 3·10¹²:
- **Height:** Robin's inequality up to 10^(1.155·10²²) with the Mossinghoff–Trudgian–Yang zero-free region, or 10^(6.23·10²¹) with β < 1 alone.
- **41-free integers.**
- **Near-Robin for all n > 5040:** σ(n) < e^γ n log log n·exp(min(8.1·10⁻¹⁴, 4.7·10⁻¹²/log log n)).
- **Horizon:** X₀(T) ≈ 2.4(T/log T)² for a future verification height T.

Extensions certificate: [`robin_height_extensions.py`](../../verification/robin_height_extensions.py).

- **Status:** PROVED-INFORMAL candidate, not externally reviewed, not submitted. See `STATUS.md` §0.1 and §6.
- **Manuscript:** [`robin_height.tex`](robin_height.tex)
- **Certificates** (all run by `research/verification/run_all_certificates.py`):
  - [`robin_ca_height_cert.py`](../../verification/robin_ca_height_cert.py): main box cover for Theorem 1.
  - [`robin_ca_height_crosscheck.py`](../../verification/robin_ca_height_crosscheck.py): independent ψ-based derivation, sharing no code with the main certificate.
  - [`robin_ca_exact_control.py`](../../verification/robin_ca_exact_control.py): exact CA numbers to x₁ ≈ 10¹⁰.
  - [`robin_tfree_independent_audit.py`](../../verification/robin_tfree_independent_audit.py): t-free reduction for Theorem 2.
- **Supersedes** the height claims of Papers 1 and 2 (CA certification to 10¹⁷ and 2·10¹⁸), which lie inside this range.

## What a reviewer should check first
1. The exact decomposition log G = P + S − D, and the cancellation of Δ/L in P (Proposition 3.1).
2. The zero-sum bound for J: termwise integration, and the uniform-in-X domination.
3. The high-zero tail, the only term that limits the height: Σ_{|γ|>T₀} 1/γ² ≤ 2.96·10⁻¹² with only β < 1.
4. The box-cover monotonicity (Lemma 3.2 and the endpoint choices in the proof of Theorem 1).

## Sources checked in the original text
- Büthe 2016, Thm 2.
- Morrill–Platt Lemmas 5–7, Thm 13, Cor 14.
- Platt–Trudgian 2021 (abstract).
- Robin's Prop. 1, via Nazardonyavi–Yakubovich 2014 Prop. 20 and the text preceding it.

Not yet read in the original: Robin 1984 itself, Trudgian 2014, Ingham Thm 28. Each is classical or numerically negligible here.
