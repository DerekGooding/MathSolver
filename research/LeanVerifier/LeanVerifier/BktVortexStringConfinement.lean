import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false

/-!
# BKT Topological Vortex Confinement & 2D QCD Linear String Tension

This module formalizes the mathematical foundation of Cycle 231:
1. `image_charge_repulsion_pos`: Mutual interaction of like charges across a mirror
   Neumann axis satisfies `0 < q²` for any non-zero charge `q ≠ 0`.
2. `string_tension_gauss_law_identity`: Derivation of the 2D QCD string tension from
   2D Gauss's Law applied to the Archimedean background plasma:
   `π * (log_T / (2 * π)) = (1 / 2) * log_T`.
3. `string_tension_pos`: Strict positivity of the string tension for `0 < log_T`.
4. `linear_confinement_pos`: Monotonic restoring potential `0 < σ * x` for `0 < σ` and `0 < x`.
5. `total_energy_confinement_pos`: Confinement potential `0 < E_image + E_string`
   when both the logarithmic image barrier and linear string potential are strictly positive.
6. `equilibrium_separation_derivative_zero`: The unique minimum condition of the
   confinement potential `E(x₀) = -2π log(2x₀) + σ x₀` at `x₀* = 2π / σ`:
   `-2π / (2π / σ) + σ = 0`.
-/

/-- Like-charge electrostatic interaction across a Neumann mirror axis:
    Charges of the same sign repel: `0 < q²` for `q ≠ 0`. -/
theorem image_charge_repulsion_pos (q : ℝ) (hq : q ≠ 0) :
    0 < q^2 := by
  exact sq_pos_of_ne_zero hq

/-- 2D Gauss's Law string tension identity:
    `π * (log_T / (2 * π)) = (1 / 2) * log_T`. -/
theorem string_tension_gauss_law_identity (log_T pi_val : ℝ) (hpi : pi_val ≠ 0) :
    pi_val * (log_T / (2 * pi_val)) = (1 / 2 : ℝ) * log_T := by
  have h2pi : 2 * pi_val ≠ 0 := mul_ne_zero (by norm_num) hpi
  field_simp [h2pi]
  try ring

/-- Strict positivity of the 2D QCD string tension:
    `0 < (1 / 2) * log_T` whenever `0 < log_T`. -/
theorem string_tension_pos (log_T : ℝ) (hlog : 0 < log_T) :
    0 < (1 / 2 : ℝ) * log_T := by
  linarith

/-- Linear confinement potential positivity:
    `0 < sigma * x` whenever `0 < sigma` and `0 < x`. -/
theorem linear_confinement_pos (sigma x : ℝ) (hsigma : 0 < sigma) (hx : 0 < x) :
    0 < sigma * x := by
  exact mul_pos hsigma hx

/-- Total confinement energy positivity:
    `0 < E_image + E_string` whenever both components are strictly positive. -/
theorem total_energy_confinement_pos (E_image E_string : ℝ)
    (h_img : 0 < E_image) (h_str : 0 < E_string) :
    0 < E_image + E_string := by
  linarith

/-- Exact derivative vanishing at the equilibrium confinement separation `x₀* = 2π / σ`:
    `-2π / (2π / σ) + σ = 0`. -/
theorem equilibrium_separation_derivative_zero (pi_val sigma : ℝ)
    (hpi : pi_val ≠ 0) (_hsigma : sigma ≠ 0) :
    -2 * pi_val / ((2 * pi_val) / sigma) + sigma = 0 := by
  have h2pi : 2 * pi_val ≠ 0 := mul_ne_zero (by norm_num) hpi
  field_simp [h2pi]
  try ring
