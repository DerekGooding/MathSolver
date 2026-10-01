# Lean Verification Rule

When participating in any future research cycles (e.g. within `cycle-*` directories) in this project:

1. **Verify with Lean 4**: Always attempt to formally verify any new mathematical findings, hypotheses, or counterexamples using Lean 4.
2. **Project Location**: Use the Lean project initialized at `research/LeanVerifier`.
3. **Formalization Process**: 
   - Translate assertions from Markdown notes into strict `.lean` theorem statements.
   - Use `mathlib` where appropriate (e.g., for complex analysis, limits, products).
   - If a formal proof is successful, state that the finding is verified.
   - If Lean rejects the proof or highlights a logical leap (e.g., swapping limits without uniform convergence, assuming properties of infinite products from finite ones), document the exact obstruction as a likely false pathway.
4. **Iterative Checking**: Regularly build the Lean project using `lake build` to ensure all verifications are logically sound before concluding a research cycle.
