# PROOF_COMPLEXITY_DEFINITIONS.md

## Phase 1: Proof Complexity Definitions

To rigorously analyze the complexity of a potential proof of RH, we must precisely distinguish between computational and logical complexity.

### Definitions
1. **Statement Complexity:** The logical complexity of the formula itself. RH is a $\Pi_1^0$ statement ($\forall n, P(n)$ where $P$ is bounded). It has very low statement complexity.
2. **Proof Length / Size:** The total number of symbols, bytes, or logical steps required to write down a formally verifiable proof in a specific system (e.g., ZFC, PA).
3. **Proof Depth:** The maximum depth of the deduction tree (the longest chain of intermediate lemmas).
4. **Quantifier Complexity of Proof:** The maximum number of alternating quantifiers ($\forall \exists \forall \dots$) used in the intermediate formulas of the proof. A $\Pi_1^0$ statement might require intermediate lemmas that are $\Sigma_{100}^0$ or higher.
5. **Computational Complexity of Verification:** The algorithmic time/space required for a Turing machine to verify that a given string is a valid proof of the theorem. 
6. **Certificate Complexity:** The size of the minimum information (the "witness" or "certificate") required to convince a verifier that a *finite* instance (like $P(10^{100})$) is true.
7. **Proof-Theoretic Strength:** The ordinal bounding the consistency strength of the axioms required to prove the theorem. 

### The Crucial Distinction
**Computational difficulty $\neq$ Logical proof complexity.**
A statement could require $O(2^n)$ time to compute or verify numerically for the first $n$ integers, but the infinite statement $\forall n, P(n)$ could have a proof of length $O(1)$ in ZFC (e.g., if a short algebraic identity implies it). Conversely, a theorem might be extremely easy to check for specific numbers but require a proof of length $10^{1000}$ symbols due to structural combinatorial explosion (as seen in bounded arithmetic lower bounds).
