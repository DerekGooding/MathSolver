# A Plain-Language Summary

## Why this project is archived

For 167 years, the **Riemann Hypothesis (RH)**—a deep statement about how prime numbers are distributed—was the most famous unsolved problem in mathematics.

In **November 2026**, mathematician **Levent Alpöge** released a computer-checked proof in the **Lean 4** proof assistant establishing both the classical Riemann Hypothesis and its generalization to Dirichlet $L$-functions (verified by the Lean Focused Research Organization and the Mathlib Initiative).

**Nothing in this repository solved the Riemann Hypothesis.** This repository was an independent, open-source computational and mathematical research program that ran up until that announcement. With RH itself now resolved, active work here has concluded and the repository has been made public for posterity.

*(An earlier, much longer layman's guide from an early phase of the project made claims that our own internal audit later retracted; it is preserved in [`research/archive/leyman_summary_legacy.md`](research/archive/leyman_summary_legacy.md) for historical transparency.)*

---

## What is inside that may still be useful to someone

Although the main prize problem is settled, mathematical expeditions often uncover side-paths, tools, and phenomena that matter in their own right. Four parts of this repository remain useful even in a post-RH world:

### 1. New tools for *other* still-unsolved problems (Elliptic Curves & BSD)
Alpöge's November 2026 proof covers prime numbers and classical "clock-arithmetic" patterns (Dirichlet $L$-functions), but it does **not** solve another famous one-million-dollar Millennium Prize Problem: the **Birch and Swinnerton-Dyer (BSD) Conjecture** about elliptic curves.

In **Papers 21–25**, this project built a new way to bound the "analytic rank" of an elliptic curve using small primes (via Alain Connes' spectral Weil operators). We proved mathematically that this method gives the **sharpest possible bound of its kind**, beating the classic 1986 Mestre–Odlyzko method on test curves of ranks $0$ through $4$, and found a way to locate a curve's first non-central zero by solving two ordinary linear equations instead of running expensive eigenvalue searches. We also extended Connes' finite-prime operator framework to higher-dimensional symmetry objects ($\mathrm{GL}(2)$ through $\mathrm{GL}(5)$) that remain active frontiers of modern number theory.

### 2. Surprising "violation islands" in generalized number systems
In 1984, Guy Robin showed that for ordinary whole numbers, RH is equivalent to a simple rule about the sum of a number's divisors: every whole number larger than **$5040$** obeys Robin's inequality. Below $5040$, a handful of exceptions violate the rule; above $5040$, violations stop forever.

In **Papers 21–25**, we asked what happens when you replace ordinary whole numbers with generalized number systems ("number fields"):
- In the **Gaussian integers** (numbers of the form $a + bi$), we found the exact counterpart of $5040$: ideal norm **$46800$**.
- Across **31 quadratic number systems**, we discovered that violations do *not* always stop cleanly once! In the golden-ratio number system $\mathbb{Q}(\sqrt{5})$, violations stop around $e^{55.5}$, stay completely well-behaved for more than ten orders of magnitude, and then **erupt a second time in a giant "re-entry island"** around $10^{38}$ to $10^{55}$—caused by an early drought of small primes followed by a sudden wave of split primes.
- In number systems where unique prime factorization fails, we showed that finding the worst-case ideals reduces to a **shortest-path puzzle on a Cayley graph** of the class group.

### 3. Verified code, fast algorithms, and a Lean 4 red-team scanner
Every surviving claim in the project is backed by executable code:
- **296 self-checking Python scripts** ([`research/verification/`](research/verification/)) using rigorous interval and arbitrary-precision arithmetic—each audited to ensure it actually fails if a bound breaks.
- **3,942 Lean 4 build targets** ([`research/LeanVerifier/`](research/LeanVerifier/)) machine-checking the exact algebraic, convexity, and spectral-perturbation identities used in the manuscripts (with zero `sorry` placeholders and zero custom axioms).
- **A Lean 4 Red-Team Scanner** ([`research/audits/alpoge_2026/`](research/audits/alpoge_2026/)) built to scan all **175,187 files (17.37 million lines)** of the public mirror of Alpöge's proof for hidden axioms, compiler bypasses, or shadowed definitions.

### 4. An honest "museum of mistakes" in AI-assisted math
During earlier phases of this project, AI-generated proof attempts repeatedly produced arguments that *looked* convincing—and even compiled in Lean 4—yet were subtly circular, missed minus signs in integral kernels, or accidentally assumed what they were trying to prove.

Rather than deleting those mistakes, we conducted a ruthless internal red-team audit and documented **every single failure and why it broke** in [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md), [`PAPER_AUDIT_2026.md`](research/publications/PAPER_AUDIT_2026.md), and [`research/LeanVerifier/SCOPE.md`](research/LeanVerifier/SCOPE.md). For researchers building or evaluating AI systems for frontier mathematics, that record of traps—and the automated guardrails that caught them—may be one of the most practical parts of the archive.

---

## Where to go next

- For a structured technical overview, see [`README.md`](README.md).
- For the exact audited status of every mathematical claim, read [`STATUS.md`](STATUS.md).
- For the reusable theorems and algorithms, browse [`TOOLBOX.md`](TOOLBOX.md).
