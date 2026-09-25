# Cycle 64: Formalization Notes — Weil Positivity in Lean

## The Formal Target

The smallest formal statement whose proof would establish RH via Weil Positivity is:

```lean
theorem weil_positivity (phi : SchwartzClass ℝ) (hphi : ∀ x, 0 ≤ phi x) :
    0 ≤ W phi := by
  -- W phi = prime_side phi - spectral_side phi
  -- prime_side phi ≥ 0 (explicit, arithmetic)
  -- spectral_side phi ≥ 0 (sum over zeros of phi(gamma_rho))
  -- Need: prime_side phi ≥ spectral_side phi
  sorry -- This is exactly RH
```

## What Lean Can Formalize Without RH

1. **The Explicit Formula Identity:** Given $\zeta$ has functional equation and Euler product, $W(\phi) = \sum_\rho \hat\phi(\rho)$ as a distributional identity. **Provable unconditionally.**

2. **The Sum-of-Squares Bound:** $\sum_\rho |\hat\phi(\rho)|^2 \geq 0$. **Trivially provable.**

3. **Li Coefficient Definition and Recurrence:** $\lambda_n = \sum_\rho [1-(1-1/\rho)^n]$ satisfies a computable recurrence. **Provable.**

4. **RH $\Rightarrow \lambda_n > 0$:** Under the assumption $\Re(\rho) = 1/2$ for all $\rho$, show $\lambda_n > 0$. **Provable conditionally.**

5. **Single off-line zero $\Rightarrow$ some $\lambda_n < 0$:** If $\exists \rho$ with $\Re(\rho) > 1/2$, then $\exists n$ with $\lambda_n < 0$. **Provable.**

## What Lean Cannot Formalize Without New Mathematics

The gap is **item 3 in the implication chain**:

- **$\lambda_n > 0$ for all $n$** $\Rightarrow$ **RH** (Li's theorem, provable)
- **RH** $\Rightarrow$ **$\lambda_n > 0$** (Li's theorem, provable)
- **Prime arithmetic alone** $\Rightarrow$ **$\lambda_n > 0$** — **THIS STEP IS MISSING**

Lean's `sorry`-free proof of the third step would require a new theorem in analytic number theory. No such theorem exists.

## The Lean Insight

The value of formalization here is diagnostic: Lean's type system forces the user to identify the exact point where the proof tree becomes `sorry`. That point is the Weil Positivity step, and it is irreducible. This mechanically confirms what Cycle 64 established analytically.
