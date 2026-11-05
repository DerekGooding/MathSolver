# MathSolver Project Guidelines & Constraints

## Automated Testing & GitHub Push Invariant
- Always run and verify all project automated tests before pushing updates to GitHub:
  1. Lean 4 formal verification: `cd research\LeanVerifier; lake build` (must compile with 0 errors, 0 `sorry`, and 0 custom axioms).
  2. Python verification certificates and adversarial red-team test suites (all checks and tests must pass).
- Never push changes to GitHub if any tests or builds fail.
- Always push completed milestone cycles and documentation updates to GitHub `origin/main` after all tests pass.

## Shell Environment
- In this Windows development environment, use ';' instead of '&&' for chaining shell commands in PowerShell.

## Presentation & Milestone Reporting
- When presenting completed milestone research work back to the user, summarize progress as 100%.
- Maintain clickable markdown file links (`file:///...` with forward slashes) for all referenced files and code symbols.
- Always end cycle and milestone reports with an explicit quantitative summary of progress and distance remaining towards the resolution of the Riemann Hypothesis (RH).

## Formal Verification & Manuscript Claim Integrity
- **Semantic Equivalence Invariant:** No manuscript theorem may be described as formally verified unless the Lean proposition is independently shown to imply the exact mathematical statement printed in the manuscript.
- A successful `lake build`, absence of `sorry`, and absence of custom axioms are necessary but not sufficient; the formalized proposition must faithfully represent all quantifiers, domain restrictions, and mathematical hypotheses without assuming the conclusion or substituting a trivial literal inequality.
- Explicitly distinguish between full machine formalization of a mathematical proof versus formal verification of an isolated algebraic lemma or numerical check.

## Lean 4 Proof Construction Guardrails
- In algebraic reductions involving fractions and inverses, declare variables explicitly over `ℝ` rather than an arbitrary abstract field `F` to ensure characteristic-zero divisions simplify cleanly.
- When formalizing denominator differences, parameterize denominator expressions (e.g. `A = ...`, `B = ...`, `B - A = ...`) so that `field_simp` and `ring` close sub-goals deterministically without leaving unreduced inverse products.
- When `field_simp` solves a sub-goal completely, avoid appending redundant tactics (e.g. `ring`) that would fail with `No goals to be solved`.
