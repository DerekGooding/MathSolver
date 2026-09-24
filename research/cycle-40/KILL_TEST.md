# KILL_TEST.md

## Phase 20: The Kill Test

Can the extremal rigidity approach bypass the explicit formula and Weil Positivity?

### 1. Does it secretly assume RH?
No. Identifying the CA numbers as the worst-case counterexamples is purely unconditional.

### 2. Is it equivalent to Robin/Lagarias?
Yes, it is literally the Robin/Lagarias sequence evaluated on a sparse subset.

### 3. Does it fail for generalized prime systems?
**YES.** This is the kill shot. 
If we define a Beurling prime system $\mathcal{P}$, the exact same exponent transfer arguments prove that the worst-case counterexamples are the Beurling CA numbers $N_{\mathcal{P}, \epsilon}$. 
However, if $\mathcal{P}$ is chosen such that its zeta function has an off-line zero (like the Diamond-Montgomery-Zhang systems), the Mertens product of $\mathcal{P}$ will oscillate violently. 
Because the Mertens product oscillates violently, the Robin functional $R_{\mathcal{P}}(N_{\mathcal{P}, \epsilon})$ will spike above $e^\gamma$. 
Therefore, *knowing that a number is CA* provides absolutely no protection against it violating Robin's inequality. 

### Conclusion of the Kill Test
The extremal structural reduction perfectly identifies *where* to look. But it completely fails to evaluate the function there. To evaluate the function at the CA numbers, you must evaluate the Mertens product over the first $k$ primes. Evaluating the Mertens product over the first $k$ primes is mathematically identically equivalent to bounding the error term of the Prime Number Theorem. You are right back at the explicit formula. The structural approach is killed by the Beurling countermodels.
