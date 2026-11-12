import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.NumberTheory.LSeries.Nonvanishing
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Complex
import Mathlib.Analysis.SpecialFunctions.Gamma.Beta

set_option linter.style.header false
set_option linter.style.longLine false

/-!
# Round 9: Critical-Strip Reduction of the Riemann Hypothesis (honest replacement)

Every statement in this file is stated against Mathlib's own `riemannZeta` and
`RiemannHypothesis` definitions. Nothing about ζ is assumed as a hypothesis.

What is proved:
* `nontrivial_zero_re_pos`: every zero of ζ that is neither a trivial zero `-2(n+1)`
  nor `s = 1` has strictly positive real part (functional equation + non-vanishing on
  `Re s ≥ 1`).
* `riemannHypothesis_iff_critical_strip`: Mathlib's `RiemannHypothesis` is equivalent to
  "every zero with `0 < Re s < 1` has `Re s = 1/2`".

What is NOT proved: the Riemann Hypothesis. This file only reduces Mathlib's statement to
the classical critical-strip formulation. It replaces nothing in the analytic problem.
-/

namespace LeanVerifier.Round9

open Complex Real

/-- A zero of ζ in the closed left half-plane `Re s ≤ 0` is a trivial zero or `s = 0`;
since `ζ 0 = -1/2`, every non-trivial zero (other than `s = 1`) has `0 < Re s`. -/
theorem nontrivial_zero_re_pos {w : ℂ} (hz : riemannZeta w = 0)
    (htriv : ¬∃ n : ℕ, w = -2 * (n + 1)) (h1 : w ≠ 1) : 0 < w.re := by
  by_contra hle
  replace hle : w.re ≤ 0 := not_lt.mp hle
  -- `w ≠ 0` because `ζ 0 = -1/2`.
  have hw0 : w ≠ 0 := by
    rintro rfl
    rw [riemannZeta_zero] at hz
    norm_num at hz
  set s : ℂ := 1 - w with hs_def
  have hw : w = 1 - s := by rw [hs_def]; ring
  have hsre : 1 ≤ s.re := by
    rw [hs_def, sub_re, one_re]; linarith
  have hs_nat : ∀ n : ℕ, s ≠ -n := by
    intro n hn
    have : s.re = -(n : ℝ) := by rw [hn]; simp
    have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    linarith
  have hs1 : s ≠ 1 := by
    intro h
    apply hw0
    rw [hw, h, sub_self]
  have hFE := riemannZeta_one_sub hs_nat hs1
  rw [← hw, hz] at hFE
  have hζs : riemannZeta s ≠ 0 := riemannZeta_ne_zero_of_one_le_re hsre
  have hΓ : Gamma s ≠ 0 := Gamma_ne_zero hs_nat
  have hpow : (2 * (π : ℂ)) ^ (-s) ≠ 0 := by
    rw [Ne, cpow_eq_zero_iff]
    rintro ⟨h, -⟩
    have : (2 * (π : ℂ)) ≠ 0 := by
      have : (π : ℂ) ≠ 0 := ofReal_ne_zero.mpr Real.pi_ne_zero
      exact mul_ne_zero two_ne_zero this
    exact this h
  -- Hence the cosine factor must vanish.
  have hcos : cos (π * s / 2) = 0 := by
    rcases mul_eq_zero.mp hFE.symm with h | h
    · rcases mul_eq_zero.mp h with h | h
      · rcases mul_eq_zero.mp h with h | h
        · rcases mul_eq_zero.mp h with h | h
          · exact absurd h two_ne_zero
          · exact absurd h hpow
        · exact absurd h hΓ
      · exact h
    · exact absurd h hζs
  obtain ⟨k, hk⟩ := cos_eq_zero_iff.mp hcos
  have hπ : (π : ℂ) ≠ 0 := ofReal_ne_zero.mpr Real.pi_ne_zero
  have hsk : s = 2 * k + 1 := by
    have h2 : (π : ℂ) * s = (2 * k + 1) * π := by
      linear_combination 2 * hk
    have h3 : (π : ℂ) * s = π * (2 * k + 1) := by rw [h2]; ring
    exact mul_left_cancel₀ hπ h3
  have hwk : w = -2 * (k : ℂ) := by rw [hw, hsk]; ring
  -- Real part of `w` is `-2k ≤ 0`, so `k ≥ 0`; `k = 0` gives `w = 0`, `k ≥ 1` is trivial.
  have hkre : w.re = -2 * (k : ℝ) := by rw [hwk]; simp
  have hk0 : 0 ≤ k := by
    have : (0 : ℝ) ≤ k := by linarith
    exact_mod_cast this
  rcases lt_or_eq_of_le hk0 with hkpos | hkz
  · apply htriv
    refine ⟨(k - 1).toNat, ?_⟩
    have hcast : ((k - 1).toNat : ℤ) = k - 1 := Int.toNat_of_nonneg (by omega)
    have hcastC : (((k - 1).toNat : ℕ) : ℂ) = (k : ℂ) - 1 := by
      have := congrArg (fun z : ℤ => (z : ℂ)) hcast
      push_cast at this
      exact this
    rw [hwk, hcastC]; ring
  · apply hw0
    rw [hwk, ← hkz]; simp

/-- **Critical-strip reduction.** Mathlib's `RiemannHypothesis` holds iff every zero of ζ
in the open strip `0 < Re s < 1` lies on `Re s = 1/2`. Both sides mention the genuine
`riemannZeta`; neither side is assumed. -/
theorem riemannHypothesis_iff_critical_strip :
    RiemannHypothesis ↔
      ∀ s : ℂ, riemannZeta s = 0 → 0 < s.re → s.re < 1 → s.re = 1 / 2 := by
  constructor
  · intro hRH s hz hpos hlt1
    refine hRH s hz ?_ ?_
    · rintro ⟨n, hn⟩
      have : s.re = -2 * ((n : ℝ) + 1) := by rw [hn]; simp
      have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
      linarith
    · rintro rfl
      simp at hlt1
  · intro hstrip s hz htriv h1
    have hpos := nontrivial_zero_re_pos hz htriv h1
    by_cases hge : 1 ≤ s.re
    · exact absurd hz (riemannZeta_ne_zero_of_one_le_re hge)
    · exact hstrip s hz hpos (lt_of_not_ge hge)

end LeanVerifier.Round9

#print axioms LeanVerifier.Round9.nontrivial_zero_re_pos
#print axioms LeanVerifier.Round9.riemannHypothesis_iff_critical_strip
