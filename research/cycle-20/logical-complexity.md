# Logical Complexity of RH and Related Statements

Understanding the logical complexity of mathematical statements is crucial for assessing their provability and absoluteness in different set-theoretic universes.

## Arithmetical Hierarchy

- **$\Delta_0^0$**: Bounded formulas.
- **$\Sigma_1^0$**: Existential statements ($\exists x \phi(x)$ where $\phi$ is $\Delta_0^0$). Examples: P = NP (if true), existence of solutions to Diophantine equations.
- **$\Pi_1^0$**: Universal statements ($\forall x \phi(x)$). Examples: Goldbach's Conjecture, Riemann Hypothesis, Fermat's Last Theorem, consistency of PA (e.g., Con(PA)).

## Analytical Hierarchy

When statements quantify over sets of integers or real numbers, they fall into the analytical hierarchy:
- **$\Sigma_1^1$**: Existential quantification over sets/functions.
- **$\Pi_1^1$**: Universal quantification over sets/functions. Example: Continuum Hypothesis is not even in the analytical hierarchy as it involves arbitrary subsets of reals, but questions about well-foundedness of recursive trees are $\Pi_1^1$.

The fact that RH is $\Pi_1^0$ has profound implications: if RH is false, its falsity is $\Sigma_1^0$, meaning there is a finite counterexample that can be verified in a finite amount of time. Consequently, if RH is unprovable in a sound theory like ZFC, it must be true.
