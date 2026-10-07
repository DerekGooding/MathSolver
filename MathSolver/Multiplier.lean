import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic

open scoped BigOperators

section Multiplier

variable (I : (ℝ → ℝ) → ℝ)
variable (I_sub : ∀ f g, I (fun x => f x - g x) = I f - I g)
variable (I_smul : ∀ c f, I (fun x => c * f x) = c * I f)
variable (I_sum : ∀ (s : Finset ℕ) (F : ℕ → ℝ → ℝ), I (fun x => ∑ n ∈ s, F n x) = ∑ n ∈ s, I (fun x => F n x))

variable (P : ℝ → ℝ)
variable (psi : ℝ → ℝ)
variable (c : ℕ → ℝ)
variable (log : ℕ → ℝ)
variable (primes : Finset ℕ)

noncomputable def g (u : ℝ) : ℝ := I (fun r => P r * Real.cos (r * u))
noncomputable def Arch : ℝ := I (fun r => P r * psi r)

noncomputable def R_form : ℝ :=
  Arch I P psi - (Real.log Real.pi) * g I P 0 - ∑ n ∈ primes, c n * g I P (log n)

noncomputable def m (r : ℝ) : ℝ :=
  psi r - Real.log Real.pi - ∑ n ∈ primes, c n * Real.cos (r * log n)

include I_sub I_smul I_sum in
theorem multiplier_identity :
  R_form I P psi c log primes = I (fun r => P r * m psi c log primes r) := by
  dsimp [R_form, Arch, g, m]
  have h_integrand : (fun r => P r * (psi r - Real.log Real.pi - ∑ n ∈ primes, c n * Real.cos (r * log n))) =
    (fun r => P r * psi r - (Real.log Real.pi) * (P r * Real.cos (r * 0)) - ∑ n ∈ primes, c n * (P r * Real.cos (r * log n))) := by
    ext r
    have h_cos_zero : Real.cos (r * 0) = 1 := by
      have h_zero : r * 0 = 0 := mul_zero r
      rw [h_zero, Real.cos_zero]
    rw [h_cos_zero]
    calc
      P r * (psi r - Real.log Real.pi - ∑ n ∈ primes, c n * Real.cos (r * log n))
        = P r * psi r - P r * Real.log Real.pi - P r * ∑ n ∈ primes, c n * Real.cos (r * log n) := by ring
      _ = P r * psi r - (Real.log Real.pi) * (P r * 1) - ∑ n ∈ primes, c n * (P r * Real.cos (r * log n)) := by
        congr 1
        · ring
        · rw [Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro x _
          ring
  rw [h_integrand]
  rw [I_sub, I_sub, I_smul, I_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro x _
  rw [I_smul]

end Multiplier
