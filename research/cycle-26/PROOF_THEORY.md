# PROOF_THEORY.md: Formal-Theory Aspects of the RH Boundary

## Logical Complexity of RH (Established)

RH is equivalent to the Pi^0_1 statement (via Lagarias 2002):

    For all n >= 1: sigma(n) <= H_n + exp(H_n) * log(H_n)

where H_n = sum_{k=1}^n 1/k is the harmonic number and sigma(n) = sum_{d|n} d.

**Consequences of Pi^0_1 status:**
- If RH is false, there is a specific integer n witnessing the failure (finite certificate).
- By Shoenfield absoluteness, the truth value of RH cannot be changed by set-theoretic forcing.
- RH is true in all models of ZFC (if true in the standard model), and false in all models
  of ZFC (if false), because Pi^0_1 statements are absolute for omega-models.

---

## What a Formal Independence Result Would Require

To establish Con(ZFC) => Con(ZFC + RH) AND Con(ZFC) => Con(ZFC + not-RH), one would need
to construct models of ZFC satisfying each statement.

**For Con(ZFC + not-RH):** This would require constructing a model of ZFC in which the
Lagarias inequality fails for some specific n. Since the inequality is Pi^0_1, if it fails
in the standard natural numbers, it fails in all omega-models. A model of ZFC + not-RH would
need non-standard natural numbers.

**Critical point:** A model of ZFC + not-RH with NON-STANDARD natural numbers does not
constitute a mathematical counterexample to RH (which is a statement about the STANDARD
natural numbers). Independence of ZFC would mean: in some non-omega model, the integers look
different and RH fails -- but the actual function zeta(s) over C would still have its zeros
wherever they are.

**Forcing cannot help:** Forcing preserves arithmetic statements (Pi^0_1 absoluteness). The
truth of RH in the standard model cannot be changed by forcing.

**Large cardinals cannot help:** Large cardinal axioms extend the set-theoretic universe
upward (large ordinals, sets) but do not change the arithmetic facts about natural numbers.

**Conclusion:** The only way to settle RH proof-theoretically is to either:
(a) Find a proof of RH in ZFC (or a weaker system), or
(b) Find a counterexample (a specific n failing the Lagarias inequality, or a specific zero
    with Re(rho) != 1/2).

There is no feasible non-trivial independence route via standard logical methods.

---

## Reverse Mathematics and RH

RH as a Pi^0_1 statement can be studied in the framework of reverse mathematics over a base
system like RCA_0.

**Known:** PNT (the asymptotic psi(x) ~ x) requires at least some analytic axioms beyond RCA_0.
The full proof of PNT uses complex analysis, which can be formalized in ACA_0 or slightly stronger.

**RH:** The equivalence RH <=> Lagarias inequality can likely be established in ACA_0 (second-order
arithmetic with arithmetic comprehension). Whether RH itself is provable or refutable in ACA_0,
WKL_0, or other subsystems is unknown and would require solving RH.

**Conclusion:** Reverse mathematics identifies the proof-theoretic strength of RH-equivalent
formulations but does not resolve whether RH is true.

---

## The Proposed Impossibility Meta-Theorem

**The proposed statement:** "No property provable by class A can imply RH."

**Formal version:** Define T_A as the formal theory obtained by adding all theorems provable
within method class A (as defined in METHOD_CLASS.md) as axioms to a base arithmetic theory.
Then: T_A does not prove RH.

**Can this be established?**

Yes, IF an explicit model of T_A + not-RH exists. Such a model would be:
- A mathematical object (a function, or a number system) satisfying all the axioms of T_A
  (i.e., satisfying the Euler product structure, PNT, zero-free regions, explicit formula
  constraints) while violating RH.

At Level 2 (Beurling systems), such models exist -- Beurling systems satisfy the Level 2
axioms but can violate RH. This means T_{A,Level2} does not prove RH. This IS a formal theorem.

At Level 4 (exact gamma factor), the situation is unclear. If no Level 4 countermodel exists,
the formal theory T_{A,Level4} may be consistent with RH but insufficient to prove it.
Proving that T_{A,Level4} does not prove RH would require either:
- An explicit Level 4 countermodel (showing T_{A,Level4} + not-RH has a model), or
- Showing T_{A,Level4} is actually EQUIVALENT to RH.

Neither is currently established.

---

## Summary: What Can Formally Be Said

**Formally established (Level 2):**
    T_{A,Level2} does not prove RH.
    (Beurling countermodels are explicit models of T_{A,Level2} + not-RH.)

**Open (Level 4):**
    Whether T_{A,Level4} proves RH is UNKNOWN.

**Open (Level 5 = ordinary primes):**
    Whether T_{A,Level5} proves RH is EQUIVALENT to RH.

**Rejected (meta-theorem as stated):**
    "Current analytic number theory cannot prove RH" is ill-posed as a formal statement.
    The precise version "T_{A,Level2} does not prove RH" IS a formal theorem (via Beurling
    countermodels) but only characterizes the rigidity of Level 2, not ordinary primes.
