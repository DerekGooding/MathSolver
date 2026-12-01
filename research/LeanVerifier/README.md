# LeanVerifier — Lean 4 Formal Verification Library

This package (`leanprover/lean4:v4.34.1` + `mathlib4`) contains the machine-checked algebraic, convexity, and finite-dimensional spectral-perturbation lemmas supporting [`MathSolver`](../../README.md).

> [!IMPORTANT]
> **Read [`SCOPE.md`](SCOPE.md) before citing any Lean module.**
> All `3,942` Lake jobs compile with `0` errors, `0` `sorry`, and `0` custom axioms (`[propext, Classical.choice, Quot.sound]` only), **but** the mathematical scope is strictly limited to:
> 1. **`Round9CriticalStripReduction.lean`** — one genuine equivalence about Mathlib's `riemannZeta` and `RiemannHypothesis` (critical-strip reduction).
> 2. **`RobinKFree.lean`** — elementary $t$-free divisor bounds, Robin (1984) Prop. 1 $\log\log$-concavity chord interpolation, and 2-/3-layer $t$-CA splits against Mathlib's `ArithmeticFunction.sigma`.
> 3. **`WeilFormReduction.lean`** (`61` theorems) — non-vacuous real/Hilbert-space/matrix/convexity lemmas supporting `Papers 19–27` and `Cycles 7–24`.
> 4. **Algebraic identity modules** supporting `Papers 1–10`, plus legacy **`TRIVIAL-FORMAL`** modules (flagged in [`SCOPE.md`](SCOPE.md) and [`STATUS.md`](../../STATUS.md)) whose analytic conclusions enter as hypotheses and must *not* be cited as analytic proofs.

## Build & Verify

```bash
cd research/LeanVerifier
lake exe cache get
lake build
```
