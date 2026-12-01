# Riemann Hypothesis Research Handoff (Historical Initial Brief — 2026-09-22)

> [!NOTE]
> **Historical Document:** This file is the original September 22, 2026 project brief written before the research cycles began and prior to Levent Alpöge's November 2026 formal Lean 4 proof of RH and Dirichlet GRH. It is preserved unmodified below for historical provenance. For the final concluded state of this repository and its reusable findings, start at [`README.md`](README.md), [`STATUS.md`](STATUS.md), and [`TOOLBOX.md`](TOOLBOX.md).

**Research date:** 2026-09-22
**Objective:** Attempt an original mathematical attack on the Riemann Hypothesis (RH) using the current research frontier as the starting point.

---

## 1. Problem

The Riemann Hypothesis states that every nontrivial zero of the Riemann zeta function

$$
\zeta(s)
$$

has real part

$$
\boxed{\operatorname{Re}(s)=\frac12}.
$$

The nontrivial zeros lie in the critical strip

$$
0 < \operatorname{Re}(s) < 1.
$$

The target is therefore

$$
\boxed{
\zeta(\rho)=0,\ 0<\operatorname{Re}(\rho)<1
\implies
\operatorname{Re}(\rho)=\frac12
}.
$$

The problem remains unsolved.

---

# 2. Current Frontier Snapshot

As of September 22, 2026:

| Area                                   | Current state                                                                           |
| -------------------------------------- | --------------------------------------------------------------------------------------- |
| RH                                     | Unsolved                                                                                |
| Numerical verification                 | All zeros through height approximately \(3\times10^{12}\) verified on the critical line |
| Proven proportion on critical line     | >67.25%                                                                                 |
| Zeros proven to exist on critical line | Infinitely many                                                                         |
| Off-line zero discovered               | None                                                                                    |
| Random-matrix correspondence           | Extremely strong empirical/theoretical evidence                                         |
| Hilbert-Pólya operator                 | Not constructed                                                                         |
| de Bruijn-Newman constant              | \(\Lambda\geq0\) proved                                                                 |
| RH via de Bruijn-Newman                | Equivalent to \(\Lambda\leq0\), hence RH iff \(\Lambda=0\)                              |
| Weil/Li positivity formulations        | Multiple equivalent criteria exist                                                      |
| Zero-density estimates                 | Major recent improvements, but do not eliminate all possible off-line zeros             |
| Connes/Weil finite constructions       | Active research area with striking numerical behavior                                   |
| Quantum/spectral approaches            | Active, including 2026 experimental work                                                |

The most important recent development is the increase in the rigorously established proportion of zeros on the critical line from roughly 41.6% to **more than 67.25%**.

This is significant but does not directly provide a mechanism for proving the remaining ~32.75% are on the line.

---

# 3. Fundamental Structural Facts

The functional equation and symmetries imply strong constraints on the zeros.

If

$$
\rho=\beta+i\gamma
$$

is a nontrivial zero, then related zeros occur through the symmetries

$$
\rho,\quad 1-\rho,\quad \bar\rho,\quad 1-\bar\rho.
$$

RH asserts that

$$
\beta=\frac12
$$

for every nontrivial zero.

The Euler product connects the zeta function directly to the primes:

$$
\zeta(s)=\prod_p(1-p^{-s})^{-1},
\qquad \operatorname{Re}(s)>1.
$$

Thus any successful proof is likely to reveal some deep relationship between:

* primes
* zeros
* Fourier/transform structure
* positivity
* spectra/operators
* analytic continuation

---

# 4. Major Research Fronts

## 4.1 Positive Proportion of Zeros

A major current line of research proves that a large proportion of zeros lie on

$$
\operatorname{Re}(s)=\frac12.
$$

The current frontier exceeds:

$$
\boxed{67.25\%}.
$$

The central limitation is that proportion results do not automatically extend to 100%.

A future breakthrough would need a mechanism that eliminates the exceptional set rather than merely shrinking its density.

### Research question

Can the techniques used to prove a positive proportion be reformulated so that an exceptional zero becomes mathematically impossible?

---

# 5. Zero-Density Methods

Define approximately

$$
N(\sigma,T)
=
\#\{\rho=\beta+i\gamma:
\beta\geq\sigma,\ 0<\gamma\leq T\}.
$$

RH implies

$$
N(\sigma,T)=0
$$

for every

$$
\sigma>\frac12.
$$

Current zero-density estimates instead prove that this population is very small.

Major recent work by Guth and Maynard significantly improved classical zero-density estimates.

### Fundamental limitation

Current density estimates establish:

$$
\text{off-line zeros are sparse}
$$

rather than

$$
\text{off-line zeros do not exist}.
$$

### Research question

Can a density estimate be strengthened into a genuine zero-exclusion theorem?

---

# 6. Numerical Verification

Large-scale computation has verified that enormous numbers of initial zeros lie on the critical line.

A rigorous computation has verified zeros through approximately

$$
T=3\times10^{12}.
$$

This includes verification that the zeros in that range are simple.

### Limitation

Numerical verification only establishes:

$$
0<\gamma\leq T
\implies
\beta=\frac12.
$$

RH requires:

$$
\forall\gamma>0.
$$

Therefore numerical evidence cannot close the infinite tail.

### Research question

Can computationally observed structure suggest a theorem that applies uniformly beyond the verified range?

---

# 7. de Bruijn-Newman Constant

This is one of the cleanest equivalent formulations.

There exists a constant

$$
\Lambda
$$

associated with a deformation of the Riemann \(\xi\)-function.

The zero structure becomes real for sufficiently large deformation parameter.

Rodgers and Tao proved Newman's conjecture:

$$
\boxed{\Lambda\geq0}.
$$

RH is equivalent to

$$
\boxed{\Lambda\leq0}.
$$

Therefore:

$$
\boxed{\mathrm{RH}\iff\Lambda=0}.
$$

This transforms RH into a criticality problem.

### Important interpretation

The known result says RH, if true, occurs exactly at the boundary between two regimes.

That makes \(\Lambda=0\) a particularly attractive direct target.

### Research target

Find a rigorous upper bound

$$
\Lambda\leq0.
$$

Combined with the existing theorem

$$
\Lambda\geq0,
$$

this immediately gives

$$
\Lambda=0
$$

and therefore RH.

---

# 8. Hilbert-Pólya Program

The central idea:

Find a self-adjoint operator \(H\) whose eigenvalues are the imaginary parts of the Riemann zeros.

If

$$
\rho_n=\frac12+i\gamma_n
$$

and

$$
H\psi_n=\gamma_n\psi_n,
$$

with \(H\) self-adjoint, then the eigenvalues \(\gamma_n\) are real.

The desired conclusion would therefore be:

$$
\boxed{\rho_n=\frac12+i\gamma_n}.
$$

### Why this is attractive

Self-adjointness automatically gives real spectrum.

The difficult part is constructing an operator that is genuinely and rigorously tied to the Riemann zeros.

### Related areas

* quantum chaos
* spectral theory
* random matrix theory
* trace formulas
* dynamical systems
* noncommutative geometry

### Research target

Find the correct operator, or identify a weaker spectral structure sufficient to force the zeros onto the critical line.

---

# 9. Random Matrix Theory

The high Riemann zeros exhibit statistical correlations closely matching eigenvalues of random Hermitian matrices.

This includes the famous pair-correlation phenomenon.

The evidence is remarkably strong.

However:

$$
\text{statistical similarity}
\neq
\text{proof of spectral origin}.
$$

### Research question

Can random-matrix statistics be converted into an exact mathematical property that forces critical-line location?

---

# 10. Weil Positivity

RH has equivalent formulations involving positivity of certain quadratic forms.

Schematically:

$$
\mathrm{RH}
\iff
Q(f)\geq0
$$

for a sufficiently broad class of test functions \(f\).

This is attractive because it converts the problem from zero location to positivity.

A possible strategy is to find a decomposition of the form

$$
Q(f)
=
\sum_i A_i(f)^2 + R(f),
$$

and prove

$$
R(f)\geq0.
$$

An even stronger result would be an exact sum-of-squares representation.

### Research target

Find a structural positivity decomposition rather than attempting to analyze each zero individually.

---

# 11. Li's Criterion

Another equivalent formulation expresses RH through positivity of an infinite sequence of coefficients, often called Li coefficients.

The structure is roughly:

$$
\mathrm{RH}
\iff
\lambda_n\geq0
\qquad\forall n\geq1.
$$

This offers an algebraic/infinite-sequence route.

### Research question

Can the Li coefficients be represented in a manifestly positive form?

Potential directions:

* recurrence relations
* moment sequences
* Hankel matrices
* total positivity
* sum-of-squares representations
* prime-based combinatorial identities

---

# 12. Connes / Noncommutative Geometry / Weil Form

Alain Connes has developed a long-running approach connecting:

$$
\text{primes}
\rightarrow
\text{Weil quadratic forms}
\rightarrow
\text{spectral structures}
\rightarrow
\text{Riemann zeros}.
$$

Recent 2026 work has investigated finite prime/truncated versions of these constructions.

One particularly interesting observation is that relatively small finite prime systems can produce remarkably accurate approximations to many Riemann zeros, while the resulting approximations exhibit the expected critical-line structure.

### Critical missing step

The finite approximations need a rigorous limiting theorem.

Schematically:

$$
N\text{ finite}
\rightarrow
\text{finite operator/form}
\rightarrow
N\to\infty
\rightarrow
\text{actual Riemann structure}.
$$

The numerical behavior is interesting.

The mathematical challenge is proving that the limit exists and retains the required properties.

### Research target

Study the finite-to-infinite transition.

This may be especially promising because finite constructions are experimentally accessible and can be attacked computationally.

---

# 13. Quantum Approaches

Recent work has constructed quantum dynamical systems whose phase-transition behavior corresponds to Riemann zeros.

2026 work included a proof-of-concept implementation on a small quantum processor.

This is not a proof of RH.

The significance is conceptual:

$$
\text{Riemann zero}
\leftrightarrow
\text{spectral/quantum transition}.
$$

### Research question

Can the quantum correspondence reveal an underlying self-adjoint operator or exact spectral invariant?

---

# 14. Common Pattern Across the Frontier

Several apparently independent research programs repeatedly converge on the same concepts:

```text
                 PRIMES
                   │
                   ▼
              ζ(s), ξ(s)
                   │
          ┌────────┼────────┐
          │        │        │
          ▼        ▼        ▼
       zeros    transforms  explicit
          │                   formulas
          ▼
       spectrum
          │
    ┌─────┼─────┐
    │     │     │
    ▼     ▼     ▼
 random  operator  quadratic
 matrices           forms
    │     │          │
    └─────┼──────────┘
          ▼
       positivity
          │
          ▼
          RH
```

The repeated appearance of:

* spectra
* positivity
* primes
* Fourier transforms
* quadratic forms
* criticality

is likely more significant than any individual approach.

---

# 15. Central Obstruction

The modern situation can be compressed to:

> We have many independent mechanisms showing that the zeros behave as though they should lie on the critical line, but no known mechanism makes an off-line zero mathematically impossible.

Existing results repeatedly achieve:

$$
\text{many zeros}
$$

$$
\text{almost all zeros in various senses}
$$

$$
\text{extremely strong numerical evidence}
$$

$$
\text{statistical spectral agreement}
$$

but not:

$$
\boxed{\forall\rho,\ \operatorname{Re}(\rho)=1/2}.
$$

The key research problem is therefore not merely obtaining more evidence.

It is finding a **universal obstruction to off-line zeros**.

---

# 16. Recommended Research Strategy

Do not begin by attempting a generic proof of RH.

Instead, build a dependency graph of equivalent formulations and identify the shortest currently-open implication leading to RH.

Priority order:

## Priority 1: de Bruijn-Newman

Target:

$$
\boxed{\Lambda\leq0}.
$$

Known:

$$
\Lambda\geq0.
$$

Potential payoff:

$$
\Lambda=0
\implies
RH.
$$

This is an unusually clean binary target.

---

## Priority 2: Weil positivity

Find a universal positivity decomposition:

$$
Q(f)\geq0.
$$

Especially investigate:

$$
Q(f)=\sum_i A_i(f)^2
$$

or another manifestly positive representation.

---

## Priority 3: Finite-to-Infinite Spectral Construction

Investigate finite prime systems:

$$
p\leq P
$$

and corresponding finite quadratic forms/operators.

Determine:

1. What exactly is converging?
2. What quantity predicts the zeros?
3. Why does the critical line appear?
4. Can the finite construction be generalized?
5. Can convergence as \(P\to\infty\) be proved?
6. Is there an invariant preserved at every finite \(P\)?
7. Does that invariant force critical-line behavior in the limit?

---

## Priority 4: Hilbert-Pólya

Search for an operator \(H\) satisfying:

$$
H=H^\*
$$

and whose spectrum encodes the zero ordinates.

Do not settle for numerical spectral matching.

The required result is a rigorous mathematical correspondence.

---

## Priority 5: Li Coefficients

Investigate whether the coefficients admit a structural positivity theorem.

Potential mathematical tools:

* moment problems
* Hankel matrices
* total positivity
* generating functions
* combinatorial interpretations
* sum-of-squares decompositions

---

# 17. Research Discipline

Any proposed proof must be aggressively tested for:

### Circularity

Does a step secretly assume RH or an equivalent statement?

### Limit interchange

Especially:

$$
\lim_{N\to\infty}\int
$$

versus

$$
\int\lim_{N\to\infty}.
$$

### Uniform convergence

Finite numerical behavior does not establish infinite behavior.

### Hidden positivity assumptions

A claimed positive quadratic form must actually be positive for the entire required function space.

### Exceptional sets

"Density tends to zero" does not mean "there are no exceptions."

### Analytic continuation

Every manipulation outside the original convergence domain needs justification.

### Zero multiplicity

Simple-zero arguments must not accidentally assume simplicity globally.

### Numerical evidence

Numerics can suggest lemmas and conjectures, but cannot substitute for the universal theorem.

---

# 18. Immediate Research Questions

The next research cycle should attempt to answer these questions in order:

1. **What are the strongest currently known equivalent formulations of RH?**

2. **Which equivalent formulation has the shortest unresolved implication to RH?**

3. **Can the de Bruijn-Newman constant be bounded directly from above?**

4. **Can Weil positivity be converted into a finite or algebraic positivity problem?**

5. **What exactly is being approximated by the recent finite prime/Weil constructions?**

6. **Can the finite construction be expressed as a matrix/operator whose properties are provable for arbitrary cutoff \(N\)?**

7. **Does that matrix have an invariant forcing eigenvalues onto the critical line?**

8. **Can Li coefficients be transformed into a manifestly positive sequence or moment problem?**

9. **Is there a common theorem underlying the zero-density, random-matrix, Weil, and spectral approaches?**

10. **Can an off-line zero be shown to contradict a property already known to hold globally?**

---

# 19. Strategic Principle

The goal should not be:

> "Find another clever manipulation of \(\zeta(s)\)."

The goal should be:

> **Find a mathematical invariant that cannot coexist with an off-critical-line zero.**

The ideal discovery would have the structure:

$$
\boxed{
\text{Known global property}
+
\text{off-line zero}
\implies
\text{contradiction}
}
$$

or:

$$
\boxed{
\text{global positivity/spectral property}
\implies
\operatorname{Re}(\rho)=\frac12
}
$$

for every zero.

That is the missing universal mechanism.

---

# 20. Working Hypothesis

A useful working hypothesis for exploration:

> The critical line is probably not an arbitrary geometric coincidence. It may be the spectral/positivity boundary of a deeper structure connecting primes, transforms, and an underlying operator.

This is a research hypothesis, **not an established mathematical fact**.

The strongest candidate frameworks currently pointing in that direction are:

1. Hilbert-Pólya / spectral theory
2. Weil positivity
3. de Bruijn-Newman criticality
4. Connes/noncommutative geometry
5. random matrix / quantum chaos
6. finite prime-to-infinite spectral constructions

The objective is to determine whether these are genuinely different descriptions of one hidden structure.

---

## Bottom Line

The current frontier is no longer simply:

$$
\text{"Can we find evidence that zeros are on the line?"}
$$

There is overwhelming evidence.

The frontier question is:

$$
\boxed{
\text{"What universal mathematical structure makes an off-line zero impossible?"}
}
$$

That is the problem our research should attack.
