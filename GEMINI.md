# MathSolver Project Guidelines & Constraints

## Automated Testing & GitHub Push Invariant
- Always run and verify all project automated tests before pushing updates to GitHub:
  1. Lean 4 formal verification: `cd research\LeanVerifier; lake build` (must compile with 0 errors, 0 `sorry`, and 0 custom axioms).
  2. Python verification certificates and adversarial red-team test suites: `python research\verification\run_all_certificates.py` (must exit 0: no failures, timeouts, or vacuous scripts).
- Never push changes to GitHub if any tests or builds fail.
- Always push completed milestone cycles and documentation updates to GitHub `origin/main` after all tests pass.

## Shell Environment
- In this Windows development environment, use ';' instead of '&&' for chaining shell commands in PowerShell.

## Presentation & Milestone Reporting
- Maintain clickable markdown file links (`file:///...` with forward slashes) for all referenced files and code symbols.
- End cycle and milestone reports with: what was proved (and at what status: formal, informal, numerical) and what was attempted and failed. Do not append boilerplate RH status updates or `STATUS.md` recaps (e.g., repeating that RH is open or restating published $\Lambda_{\mathrm{dBN}}$ bounds) unless the user explicitly asks or the status actually changed. Do not invent progress percentages or "distance remaining" metrics.
- Whenever explaining a result's effect on RH or reporting a discovery, explicitly state:
  1. **Self-Contained Frontier / Publishable Worth:** Whether any discovery is publishable or frontier mathematics on its own merits (independent of RH), rather than framing its value solely relative to RH.
  2. **Discovery Classification (Axiomatic vs. Boundary Push):** Explicitly label whether the result is a **new axiomatic/structural understanding** (new operator structure, exact identity, mechanism, or formal equivalence) or a **push of an existing mathematical boundary** (tightening cutoffs, constants, or finite ranges).

## Formal Verification & Manuscript Claim Integrity
- **Semantic Equivalence Invariant:** No manuscript theorem may be described as formally verified unless the Lean proposition is independently shown to imply the exact mathematical statement printed in the manuscript.
- A successful `lake build`, absence of `sorry`, and absence of custom axioms are necessary but not sufficient; the formalized proposition must faithfully represent all quantifiers, domain restrictions, and mathematical hypotheses without assuming the conclusion or substituting a trivial literal inequality.
- Explicitly distinguish between full machine formalization of a mathematical proof versus formal verification of an isolated algebraic lemma or numerical check.

## Research Admission Rules
- **`STATUS.md` is the single source of truth.** Any change to a claim's status updates `STATUS.md` in the same commit.
- **Lean statements about ζ, Ξ or Λ_dBN** must be stated against Mathlib's `riemannZeta` / `RiemannHypothesis` (or a definition proved equal to them). A theorem whose analytic conclusion enters as a hypothesis is `TRIVIAL-FORMAL` and must be labelled so, never as verification of the claim.
- **Every numerical certificate must be able to fail:** it exits non-zero when any check fails, and never prints PASS/CONFIRMED unconditionally. Finite-sample numerics are evidence, not proof, and must be labelled as such.
- **Before proposing a new attack vector,** check `NEGATIVE_RESULTS.md` and `STATUS.md`. Re-proposing a KILLED or REDUCED vector requires stating what new input overcomes the recorded obstruction.
- **Before calling a bound a record,** cite the published benchmark it improves on, with a reference that has been checked.
- **Identify and limit asymptotic bound grinding:** Explicitly flag and avoid cycles spent grinding incrementally larger bounds, cutoffs, or asymptotic constants along a method that structurally cannot close RH/GRH. Prioritize new axiomatic/structural mechanisms or self-contained frontier theorems unless a specific finite threshold unlocks a qualitatively new theorem.

## Lean 4 Proof Construction Guardrails
- In algebraic reductions involving fractions and inverses, declare variables explicitly over `ℝ` rather than an arbitrary abstract field `F` to ensure characteristic-zero divisions simplify cleanly.
- When formalizing denominator differences, parameterize denominator expressions (e.g. `A = ...`, `B = ...`, `B - A = ...`) so that `field_simp` and `ring` close sub-goals deterministically without leaving unreduced inverse products.
- When `field_simp` solves a sub-goal completely, avoid appending redundant tactics (e.g. `ring`) that would fail with `No goals to be solved`.
