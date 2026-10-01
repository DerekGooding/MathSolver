import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

def screw_kernel (g : ℝ → ℝ) (t u : ℝ) : ℝ :=
  g (t - u) - g t - g (-u) + g 0

lemma screw_kernel_symm (g : ℝ → ℝ) (hg : ∀ x, g (-x) = g x) (t u : ℝ) :
    screw_kernel g t u = screw_kernel g u t := by
  dsimp [screw_kernel]
  have h1 : g (t - u) = g (u - t) := by
    have : t - u = - (u - t) := by ring
    rw [this, hg]
  rw [h1, hg u, hg t]
  ring
