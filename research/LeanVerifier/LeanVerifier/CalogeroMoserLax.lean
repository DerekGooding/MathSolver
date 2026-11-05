import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

namespace LeanVerifier

variable {F : Type*} [Field F]

/-!
# CalogeroMoserLax: Contender 1 Formal Verification (Paper 4)
This module provides machine-checked algebraic proofs for the Calogero-Moser
repulsion, cyclic identity, and potential gradient flow dissipation:
1. `two_particle_velocity_repulsion`: Relative velocity is 4 / (x2 - x1).
2. `two_particle_kinetic_potential_equality`: (1/2)(v1^2 + v2^2) = 4 / (x1 - x2)^2 == V(x1, x2).
3. `two_particle_forward_dissipation`: dV/dt = -32 / (x1 - x2)^4 for two particles.
4. `two_particle_forward_dissipation_negative`: dV/dt < 0 on ℝ for all distinct two-particle pairs.
5. `calogero_moser_action_barrier`: 4 = V * r^2.
6. `three_particle_cyclic_identity`: Classical cyclic summation identity for 3 particles.
-/

/-- Two particles on the real line with logarithmic velocity experience relative repulsion: v2 - v1 = 4 / (x2 - x1). -/
theorem two_particle_velocity_repulsion (x1 x2 : F) (hdiff : x2 - x1 ≠ 0) :
    let v1 := 2 / (x1 - x2)
    let v2 := 2 / (x2 - x1)
    v2 - v1 = 4 / (x2 - x1) := by
  intro v1 v2
  dsimp [v1, v2]
  have h_neg : x1 - x2 = - (x2 - x1) := by ring
  rw [h_neg]
  field_simp
  ring

/-- Kinetic energy T(x) and Calogero-Moser potential V(x) are identically equal along the zero flow. -/
theorem two_particle_kinetic_potential_equality (x1 x2 : F) (hdiff : x1 - x2 ≠ 0) :
    let v1 := 2 / (x1 - x2)
    let v2 := 2 / (x2 - x1)
    let T := (1 / 2 : F) * (v1^2 + v2^2)
    let V := 4 / (x1 - x2)^2
    T = V := by
  intro v1 v2 T V
  dsimp [T, V, v1, v2]
  have h_neg : x2 - x1 = - (x1 - x2) := by ring
  rw [h_neg]
  field_simp
  ring

/-- Along the forward de Bruijn-Newman zero flow, the potential energy time derivative is -32 / (x1 - x2)^4. -/
theorem two_particle_forward_dissipation (x1 x2 : F) (hdiff : x1 - x2 ≠ 0) :
    let v1 := 2 / (x1 - x2)
    let v2 := 2 / (x2 - x1)
    let dV_dx1 := -8 / (x1 - x2)^3
    let dV_dx2 := -8 / (x2 - x1)^3
    let dV_dt := dV_dx1 * v1 + dV_dx2 * v2
    dV_dt = -32 / (x1 - x2)^4 := by
  intro v1 v2 dV_dx1 dV_dx2 dV_dt
  dsimp [dV_dt, dV_dx1, dV_dx2, v1, v2]
  have h_neg : x2 - x1 = - (x1 - x2) := by ring
  rw [h_neg]
  field_simp
  ring

/-- On the real line, the forward dissipation dV/dt = -32 / (x1 - x2)^4 is strictly negative for any distinct particles. -/
theorem two_particle_forward_dissipation_negative (x1 x2 : ℝ) (hne : x1 ≠ x2) :
    let dV_dt := -32 / (x1 - x2)^4
    dV_dt < 0 := by
  intro dV_dt
  dsimp [dV_dt]
  have hdiff_ne : x1 - x2 ≠ 0 := sub_ne_zero.mpr hne
  have h2 : 0 < (x1 - x2)^2 := sq_pos_of_ne_zero hdiff_ne
  have h4 : 0 < (x1 - x2)^4 := by
    have : (x1 - x2)^4 = ((x1 - x2)^2)^2 := by ring
    rw [this]
    exact sq_pos_of_ne_zero (ne_of_gt h2)
  exact div_neg_of_neg_of_pos (by norm_num) h4

/-- Calogero-Moser action barrier: the relationship between separation r and potential V satisfies 4 = V * r^2. -/
theorem calogero_moser_action_barrier (r V : ℝ) (hr : 0 < r) (hV : V = 4 / r^2) :
    4 = V * r^2 := by
  rw [hV]
  have hrsq_ne : r^2 ≠ 0 := ne_of_gt (sq_pos_of_ne_zero (ne_of_gt hr))
  exact (div_mul_cancel₀ 4 hrsq_ne).symm

/-- Exact three-particle cyclic Calogero identity over ℝ:
    `1 / ((a - b) * (a - c)) + 1 / ((b - a) * (b - c)) + 1 / ((c - a) * (c - b)) = 0`. -/
theorem three_particle_cyclic_identity (a b c : ℝ)
    (hab : a - b ≠ 0) (hbc : b - c ≠ 0) (hca : c - a ≠ 0) :
    1 / ((a - b) * (a - c)) + 1 / ((b - a) * (b - c)) + 1 / ((c - a) * (c - b)) = 0 := by
  have hac : a - c ≠ 0 := by
    intro h
    apply hca
    have : c - a = - (a - c) := by ring
    rw [this, h, neg_zero]
  have hba : b - a ≠ 0 := by
    intro h
    apply hab
    have : a - b = - (b - a) := by ring
    rw [this, h, neg_zero]
  have hcb : c - b ≠ 0 := by
    intro h
    apply hbc
    have : b - c = - (c - b) := by ring
    rw [this, h, neg_zero]
  have hab_ac : (a - b) * (a - c) ≠ 0 := mul_ne_zero hab hac
  have hba_bc : (b - a) * (b - c) ≠ 0 := mul_ne_zero hba hbc
  have hca_cb : (c - a) * (c - b) ≠ 0 := mul_ne_zero hca hcb
  field_simp [hab, hbc, hca, hac, hba, hcb, hab_ac, hba_bc, hca_cb]
  ring

end LeanVerifier
