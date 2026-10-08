import Mathlib.Basic.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic

/-!
# Sonin Shift Obstruction
This module formalizes the structural obstruction to the Weil positivity on the finite Sonin space.
-/

section Sonin

-- Abstract integration operator I f a b representing ∫_a^b f(x) dx
variable (I : (ℝ → ℝ) → ℝ → ℝ → ℝ)

-- Basic linearity and domain splitting axioms
variable (I_add : ∀ (f g : ℝ → ℝ) (a b : ℝ), I (fun x => f x + g x) a b = I f a b + I g a b)
variable (I_sub : ∀ (f g : ℝ → ℝ) (a b : ℝ), I (fun x => f x - g x) a b = I f a b - I g a b)
variable (I_smul : ∀ (c : ℝ) (f : ℝ → ℝ) (a b : ℝ), I (fun x => c * f x) a b = c * I f a b)
variable (I_split : ∀ (f : ℝ → ℝ) (a b c : ℝ), I f a c = I f a b + I f b c)
variable (I_shift : ∀ (f : ℝ → ℝ) (a b c : ℝ), I (fun x => f (x - c)) a b = I f (a - c) (b - c))

-- Exponential algebraic property under shift
variable (I_exp_algebra : ∀ (f : ℝ → ℝ) (a b c : ℝ), 
  I (fun x => f x * Real.exp ((x + c) / 2)) a b = Real.exp (c / 2) * I (fun x => f x * Real.exp (x / 2)) a b)

include I_add I_sub I_smul I_split I_shift I_exp_algebra in
/-- 
The Sonin Shift Obstruction:
If a function f is in the primitive space V_a (orthogonal to the pole e^{x/2} on [-a,a]), 
shifting the function by `c` and truncating it back to [-a,a] destroys the orthogonality.
The resulting inner product is exactly proportional to the boundary leakage.
-/
theorem sonin_boundary_leakage 
  (f : ℝ → ℝ) (a c : ℝ) 
  (h_Va : I (fun x => f x * Real.exp (x / 2)) (-a) a = 0) : 
  I (fun x => f (x - c) * Real.exp (x / 2)) (-a) a = 
  Real.exp (c / 2) * (I (fun x => f x * Real.exp (x / 2)) (-a - c) (-a) - I (fun x => f x * Real.exp (x / 2)) (a - c) a) := by
  
  -- Step 1: Apply shift to the integral
  have h1 : I (fun x => f (x - c) * Real.exp (x / 2)) (-a) a = 
            I (fun x => f x * Real.exp ((x + c) / 2)) (-a - c) (a - c) := by
    have h_g : (fun x => f (x - c) * Real.exp (x / 2)) = (fun x => (fun y => f y * Real.exp ((y + c) / 2)) (x - c)) := by
      ext x
      congr 2
      ring
    rw [h_g]
    exact I_shift (fun y => f y * Real.exp ((y + c) / 2)) (-a) a c

  -- Step 2: Extract the exponential factor
  rw [h1]
  rw [I_exp_algebra]

  -- Step 3: Split the domain [-a-c, a-c] into [-a-c, -a] and [-a, a-c]
  have h2 : I (fun x => f x * Real.exp (x / 2)) (-a - c) (a - c) = 
            I (fun x => f x * Real.exp (x / 2)) (-a - c) (-a) + 
            I (fun x => f x * Real.exp (x / 2)) (-a) (a - c) := by
    exact I_split (fun x => f x * Real.exp (x / 2)) (-a - c) (-a) (a - c)

  rw [h2]

  -- Step 4: Use the hypothesis h_Va to express the middle part in terms of the upper boundary
  have h3 : I (fun x => f x * Real.exp (x / 2)) (-a) (a - c) + 
            I (fun x => f x * Real.exp (x / 2)) (a - c) a = 
            I (fun x => f x * Real.exp (x / 2)) (-a) a := by
    symm
    exact I_split (fun x => f x * Real.exp (x / 2)) (-a) (a - c) a

  rw [h_Va] at h3
  
  have h4 : I (fun x => f x * Real.exp (x / 2)) (-a) (a - c) = 
            - I (fun x => f x * Real.exp (x / 2)) (a - c) a := by
    linarith

  rw [h4]
  ring

end Sonin
