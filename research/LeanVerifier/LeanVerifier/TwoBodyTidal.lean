import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

variable {F : Type*} [Field F]

/-- The two-body collision time: if d0^2 + 8 * tc = 0 with 8 ≠ 0, then tc = - (d0^2 / 8). -/
theorem two_body_collision_time (d0 tc : F) (h8 : (8 : F) ≠ 0) (h : d0^2 + 8 * tc = 0) :
    tc = - (d0^2 / 8) := by
  have h1 : 8 * tc = - (d0^2) := eq_neg_of_add_eq_zero_right h
  have h2 : tc = (8 * tc) / 8 := (mul_div_cancel_left₀ tc h8).symm
  rw [h2, h1]
  ring

/-- The rational function identity underlying the static tidal integral:
    x / (4 + T0 * x) = (1 / T0) - 4 / (T0 * (4 + T0 * x)). -/
theorem tidal_antiderivative_algebra (x T0 : F) (hT0 : T0 ≠ 0) (hdenom : 4 + T0 * x ≠ 0) :
    (1 / T0) - 4 / (T0 * (4 + T0 * x)) = x / (4 + T0 * x) := by
  field_simp
  ring
