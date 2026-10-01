import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring

lemma complex_completion_of_squares (a b : ℂ) :
    2 * (a * star b).re = Complex.normSq a + Complex.normSq b - Complex.normSq (a - b) := by
  simp [Complex.normSq, Complex.sub_re, Complex.sub_im, Complex.mul_re, Complex.star_def, star]
  ring
