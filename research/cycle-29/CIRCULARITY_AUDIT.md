# CIRCULARITY_AUDIT.md: Adversarial Test of Candidate Rigidity Mechanisms

## Audit Protocol
Every proposed rigidity mechanism for forcing $H_0 \in \mathcal{LP}$ must pass the following tests to be considered a genuine, non-circular path to RH.

---

### Candidate 1: Pólya Frequency (PF) Class Membership
**Proposal:** Prove that $\Phi(u)$ is a Pólya Frequency function (or in a related completely monotonic class).
- **Test 1 (Assume RH?):** No.
- **Test 7 (Equivalent to RH?):** **YES.** By definition, $K(x-y)$ is a PF kernel if and only if its Fourier transform has only real zeros. Thus, proving $\Phi \in PF$ is literally identical to proving $\Xi \in \mathcal{LP}$, which is RH. 
- **Verdict: CIRCULAR.**

### Candidate 2: Turán Inequalities and Multiplier Sequences
**Proposal:** Prove that the Maclaurin coefficients of $\Xi$ satisfy the infinite sequence of Turán inequalities.
- **Test 1 (Assume RH?):** No.
- **Test 7 (Equivalent to RH?):** **YES.** The full infinite set of higher-order Turán inequalities (the multiplier sequence characterization of the LP class) is necessary and sufficient for $\mathcal{LP}$ membership. Proving the infinite set is mathematically equivalent to RH.
- **Verdict: CIRCULAR.**

### Candidate 3: Backward Heat Flow from $t=0.22$
**Proposal:** Evolve the real-rooted function $H_{0.22}$ backward in time to $t=0$.
- **Test 6 (Assume all zeros are real?):** **YES.** Backward heat flow destroys real-rootedness for generic $\mathcal{LP}$ functions. The only way to prove $H_{0.22}$ survives the backward flow to $t=0$ without developing complex zeros is to prove that its pre-image ($H_0$) has only real zeros.
- **Verdict: CIRCULAR.**

### Candidate 4: Extending Polymath 15 Analytic Bounds to $t=0$
**Proposal:** Push the bounding techniques from the outer regions into the inner region at $t=0$.
- **Test 9 (Numerical verification as infinite theorem?):** **YES.** At $t=0$, the Polymath analytic bounds fail because the Gaussian suppression $e^{tu^2}$ vanishes. The inner region cannot be bounded analytically; it requires direct numerical evaluation of $H_0(x+iy) \neq 0$. Bounding the inner region at $t=0$ across all $x$ is identical to numerically verifying RH up to $\infty$.
- **Verdict: CIRCULAR.**

### Candidate 5: Zero-Density and Gap Estimates
**Proposal:** Use unconditional zero-spacing data (e.g., Rodgers-Tao methodology) to cap the maximum imaginary distance of complex zeros.
- **Test 1 (Assume RH?):** No.
- **Test 10 (Genuinely new theorem?):** No. As shown in Cycle 28, zero-density bounds the *count* of off-line zeros, not their maximal distance from the critical line.
- **Verdict: INSUFFICIENT (Quantitative barrier).**

---

## Conclusion of the Audit
There is no "backdoor" to the Laguerre-Pólya class. 
1. Local conditions (finite Turán inequalities) are provable but insufficient.
2. Global conditions (PF class, infinite Turán sequences) are sufficient but identical to RH.
3. Evolutionary conditions (backward heat flow) are ill-posed and require assuming the conclusion to guarantee survival.

The exact theta structure ($n^2$) pushes the boundary from $t=0.5$ to $t \le 0.22$ via asymptotic spectral gaps, but it provides no non-circular algebraic or structural mechanism to cross the final gap to $t=0$.
