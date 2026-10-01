import Mathlib.Data.Real.Basic
import Mathlib.Data.Complex.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Matrix.Block

open Matrix

variable {n : Type*} [Fintype n] [DecidableEq n]

-- Definition of a positive semi-definite matrix
def IsPSD (A : Matrix n n ℝ) : Prop :=
  A.IsHermitian ∧ ∀ (x : n → ℝ), (dotProduct x (A *ᵥ x)) ≥ 0

-- Goal: Basic Gram matrix properties.
-- For a kernel K : α → α → ℝ, its Gram matrix on points t : n → α is PSD if K is PSD.
variable {α : Type*}
def KernelIsPSD (K : α → α → ℝ) : Prop :=
  ∀ (s : Finset α) (c : α → ℝ), (∑ i ∈ s, ∑ j ∈ s, c i * c j * K i j) ≥ 0

lemma gram_psd (K : α → α → ℝ) (hK : KernelIsPSD K) (t : n → α) :
    IsPSD (fun i j => K (t i) (t j)) := by
  sorry
