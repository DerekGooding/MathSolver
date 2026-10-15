import Mathlib.Data.Complex.Basic
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.LinearAlgebra.Matrix.Spectrum
import Mathlib.LinearAlgebra.Matrix.Hermitian

-- 2. The orbit reduction to 4 Re(b a_bar)
theorem orbit_reduction (a b : ℂ) :
  (b * conj a) + (b * conj a) + (a * conj b) + (a * conj b) = 4 * (b * conj a).re := by
  calc
    b * conj a + b * conj a + a * conj b + a * conj b
      = 2 * (b * conj a) + 2 * (a * conj b) := by ring
    _ = 2 * (b * conj a + conj (b * conj a)) := by
      rw [star_mul', star_star, mul_comm]
      rfl
    _ = 2 * (2 * (b * conj a).re) := by
      have h1 : ∀ z : ℂ, z + conj z = 2 * z.re := by
        intro z; ext
        · simp [Complex.add_re, Complex.conj_re]
          ring
        · simp [Complex.add_im, Complex.conj_im]
      rw [h1 (b * conj a)]
      simp
    _ = 4 * (b * conj a).re := by ring

-- 3. Signature of [[0, 2], [2, 0]]
-- We just show it has one positive and one negative eigenvalue
-- For a 2x2 matrix, det = product of evals. If det < 0, one is pos, one is neg.
-- Let's just find the eigenvalues directly.
def M : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![0, 2],
    ![2, 0]]

theorem M_eigenvalues :
  ∃ v1 v2 : Fin 2 → ℝ, v1 ≠ 0 ∧ v2 ≠ 0 ∧
  M.mulVec v1 = (2 : ℝ) • v1 ∧
  M.mulVec v2 = (-2 : ℝ) • v2 := by
  use ![1, 1], ![1, -1]
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro h; have h1 := congr_fun h 0; simp at h1
  · intro h; have h1 := congr_fun h 0; simp at h1
  · ext i; fin_cases i <;> rfl
  · ext i; fin_cases i <;> rfl

-- 4. Strict Cauchy-Schwarz
-- This is already in Mathlib as `inner_mul_inner_lt_norm_mul_norm`
-- Let's just state it to verify it exists
open RealInnerProductSpace

theorem strict_cauchy_schwarz {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  (u v : E) (h : ¬ ∃ (c : ℝ), u = c • v ∧ ∃ (d : ℝ), v = d • u) :
  |⟪u, v⟫| < ‖u‖ * ‖v‖ := sorry

