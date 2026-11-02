import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

set_option linter.style.header false
set_option linter.style.whitespace false
set_option linter.style.longLine false
set_option linter.unusedVariables false

namespace LeanVerifier

/-!
# AcousticPhononDispersion: Cycle 155 Formal Verification
This module formalizes the Discrete-Continuum Energy Transfer & Acoustic Phonon Dispersion:
1. `fourier_symbol_nonpositivity`:
   For theta in [0, 2*pi]: theta * (2 * pi - theta) >= 0.
2. `zone_boundary_dispersion_symbol`:
   At theta = pi: pi * (2 * pi - pi) = pi^2.
3. `zone_boundary_time_constant_identity`:
   For d > 0 and tau = d^2 / pi^2: (pi^2 / d^2) * tau = 1.
4. `corridor_flow_span_lower_bound`:
   For d <= 0.24 and dt >= 0.20: dt / (d^2 / pi^2) >= 34.0.
5. `acoustic_amplitude_decay_bound`:
   For d <= 0.24 and dt = 0.20: d^2 / (2 * pi * dt) < 0.05.
-/

/-- The Fourier dispersion symbol theta * (2 * pi - theta) is non-negative for theta in [0, 2*pi]. -/
theorem fourier_symbol_nonpositivity (theta pi : ℝ) (h_theta_nonneg : 0 ≤ theta)
    (h_theta_le : theta ≤ 2 * pi) :
    0 ≤ theta * (2 * pi - theta) := by
  have h_diff : 0 ≤ 2 * pi - theta := by linarith
  exact mul_nonneg h_theta_nonneg h_diff

/-- At the zone boundary theta = pi, the dispersion symbol evaluates to pi^2. -/
theorem zone_boundary_dispersion_symbol (pi : ℝ) :
    pi * (2 * pi - pi) = pi^2 := by
  ring

/-- The zone-boundary relaxation rate omega_pi = pi^2 / d^2 and time constant tau = d^2 / pi^2
    satisfy omega_pi * tau = 1 identically for non-zero d and pi. -/
theorem zone_boundary_time_constant_identity (d pi : ℝ) (hd : d ≠ 0) (hpi : pi ≠ 0) :
    (pi^2 / d^2) * (d^2 / pi^2) = 1 := by
  have hd2 : d^2 ≠ 0 := pow_ne_zero 2 hd
  have hpi2 : pi^2 ≠ 0 := pow_ne_zero 2 hpi
  exact div_mul_cancel₀ 1 (div_ne_zero hpi2 hd2) ▸ by
    field_simp [hd2, hpi2]

/-- Across the Alpoge-Furman corridor where d <= 0.24, the available heat flow dt >= 0.20
    spans at least 34 zone-boundary relaxation time constants. -/
theorem corridor_flow_span_lower_bound (d dt pi : ℝ) (hd_pos : 0 < d) (hd_le : d ≤ 0.24)
    (hdt : 0.20 ≤ dt) (hpi : 3.14 ≤ pi) :
    34 ≤ (dt * pi^2) / d^2 := by
  have hd2 : d^2 ≤ (0.24 : ℝ)^2 := by nlinarith
  have h_prod : (34 : ℝ) * (0.24 : ℝ)^2 ≤ (0.20 : ℝ) * (3.14 : ℝ)^2 := by norm_num
  have h_denom : 34 * d^2 ≤ dt * pi^2 := by
    calc
      34 * d^2 ≤ 34 * (0.24 : ℝ)^2 := by nlinarith
      _ ≤ (0.20 : ℝ) * (3.14 : ℝ)^2 := h_prod
      _ ≤ dt * pi^2 := by nlinarith
  have hd2_pos : 0 < d^2 := by nlinarith
  exact (le_div_iff₀ hd2_pos).mpr h_denom

/-- Peak amplitude decay of localized perturbations: for d <= 0.24 and dt = 0.20,
    the continuous kernel amplitude coefficient d^2 / (2 * pi * dt) is strictly below 0.05. -/
theorem acoustic_amplitude_decay_bound (d dt pi : ℝ) (hd_nonneg : 0 ≤ d) (hd_le : d ≤ 0.24)
    (hdt : dt = 0.20) (hpi : 3.14 ≤ pi) :
    d^2 / (2 * pi * dt) < 0.05 := by
  have hd2 : d^2 ≤ (0.24 : ℝ)^2 := by nlinarith
  have h_denom : 2 * (3.14 : ℝ) * 0.20 ≤ 2 * pi * dt := by
    rw [hdt]
    nlinarith
  have h_denom_num : (1.256 : ℝ) = 2 * (3.14 : ℝ) * 0.20 := by norm_num
  have h_num : (0.24 : ℝ)^2 = (0.0576 : ℝ) := by norm_num
  have h_ratio : (0.0576 : ℝ) < 0.05 * (1.256 : ℝ) := by norm_num
  have h_denom_pos : 0 < 2 * pi * dt := by
    rw [hdt]
    nlinarith
  have h_cross : d^2 < 0.05 * (2 * pi * dt) := by
    calc
      d^2 ≤ (0.24 : ℝ)^2 := hd2
      _ = (0.0576 : ℝ) := h_num
      _ < 0.05 * (1.256 : ℝ) := h_ratio
      _ ≤ 0.05 * (2 * pi * dt) := by nlinarith
  exact (div_lt_iff₀ h_denom_pos).mpr h_cross

end LeanVerifier
