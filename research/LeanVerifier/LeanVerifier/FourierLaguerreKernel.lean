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
# FourierLaguerreKernel: Flank 3 Fourier Positivity
This module formalizes:
1. `fourier_laguerre_kernel_identity`:
   u * (u - xi) + (u^2 + (xi - u)^2) / 2 = 2 * (u - xi / 2)^2.
2. `fourier_laguerre_kernel_nonneg`:
   For real u, xi: 0 <= 2 * (u - xi / 2)^2.
-/

/-- Exact algebraic symmetrization identity of the Fourier transform kernel (fraction-free form). -/
theorem fourier_laguerre_kernel_identity (u xi : F) :
    2 * (u * (u - xi)) + (u^2 + (xi - u)^2) = (2 * u - xi)^2 := by
  ring

/-- The symmetrized Fourier kernel is non-negative for all real frequencies and dummy variables. -/
theorem fourier_laguerre_kernel_nonneg (u xi : ℝ) :
    0 ≤ 2 * (u - xi / 2)^2 := by
  have hsq : 0 ≤ (u - xi / 2)^2 := sq_nonneg (u - xi / 2)
  linarith

end LeanVerifier
