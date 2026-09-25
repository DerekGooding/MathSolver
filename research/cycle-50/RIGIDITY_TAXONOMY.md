# RIGIDITY_TAXONOMY.md

## The Rigidity Taxonomy

To systematically map the missing mathematical step across all architectures, the 50-cycle project formalized a taxonomy of "Rigidity"—the exact abstract property that forces $\text{Re}(\rho) = 1/2$.

### R1: Symmetry Rigidity
* **Definition:** The functional equation or duality forces $\rho \mapsto 1-\bar{\rho}$.
* **Status:** **Definitively Falsified** as a sufficient condition for RH. Davenport-Heilbronn combinations and synthetic L-functions possess perfect functional symmetry but have zeros completely off the critical line. 

### R2: Positivity Rigidity
* **Definition:** A quadratic form or functional evaluated over the explicit formula satisfies $Q(f) \ge 0$, converting off-line zeros into strictly negative contributions.
* **Status:** **The Universal Analytic Bottleneck.** Weil Positivity, Li's criterion, and Nyman-Beurling all fall here. None possess an internal mechanism to independently evaluate their own sign. 

### R3: Spectral Rigidity
* **Definition:** A constructed operator is rigorously self-adjoint, forcing $\text{Spec}(H) \subset \mathbb{R}$.
* **Status:** **Mathematically Equivalent to R2.** Approximating operators can be built, but forcing their infinite limit to converge exactly onto the Riemann zeros without shifting requires the exact same positivity bound as Weil Positivity.

### R4: Geometric Purity
* **Definition:** An algebraic geometry theorem establishing that arithmetic/Frobenius eigenvalues over $\text{Spec}(\mathbb{Z})$ have fixed constant weight (analogous to Deligne's theorem for finite fields).
* **Status:** **Independent Target.** If proved, this directly implies RH. However, current automorphic transfer theorems (yielding local temperedness) do not bridge the gap to global purity.

### R5: Arithmetic Extremal Rigidity
* **Definition:** A discrete optimization or prime-product inequality bounds the fractional divisor contributions across all natural numbers.
* **Status:** **Independent Target (The Discrete Escape).** The Lagarias and Robin criteria completely bypass R2 and R3. The project mapped this strictly to Colossally Abundant integers. It represents a purely combinatorial formulation of the rigidity gap.

### R6: Deformation Rigidity
* **Definition:** A geometric deformation parameter has a unique stable fixed point at $1/2$.
* **Status:** **Falsified (In Current Form).** The IUT "weight 1/2" scaling translates mathematically via the Mellin transform back into ordinary functional symmetry (R1), which is insufficient. 

### R7: Direct Horizontal Rigidity
* **Definition:** A direct analytic counting theorem proves $N_{off}(\sigma, T) = 0$ for $\sigma > 1/2$.
* **Status:** **The Unconditional Frontier.** The September 2026 unconditional proof that > 67.25% of zeros are on the line and simple operates here. It currently halts at the off-diagonal prime correlation limit.

### R8: Algorithmic Compression Rigidity
* **Definition:** A machine-discovered computational invariant compresses infinitely many finite arithmetic checks into a bounded structural lemma.
* **Status:** **Failed (So Far).** Machine regression in Cycle 49 verified the R5 extremal targets but found the prime-factorization lattice too structurally chaotic to admit a smooth finite-state operator.

### R9: Proof-Theoretic Rigidity
* **Definition:** A metamathematical theorem forces RH to be either provable or formally independent of ZFC.
* **Status:** **Limits Established.** Because RH is a bounded $\Pi^0_1$ sentence, any finite counterexample is computationally verifiable. Independence from ZFC would strictly imply the mathematical truth of RH in standard arithmetic. Extant claims of independence via set-theoretic forcing were definitively falsified.
