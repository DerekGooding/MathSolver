# Logical Status: Von Mangoldt Positivity and Horizontal Rigidity

## Classification Framework

For each implication A => B, we classify as:
- **PROVEN:** Established unconditionally in the literature.
- **EQUIVALENT:** A <=> B, both directions known.
- **RH-DEPENDENT:** The proof of A => B uses RH.
- **UNKNOWN:** A is known, but whether A => RH is unresolved.
- **REFUTED:** An explicit object satisfies A but violates B.

---

## The Main Chain

### Arrow 1: Lambda(n) >= 0 => Weil positivity W(f,f) >= 0

**Status: UNKNOWN (likely REFUTED in Beurling generality).**

Beurling prime systems can have Lambda_P(n) >= 0 (by construction) while their Weil functional W_P is not non-negative (since their zeta functions can have zeros off the critical line). This refutes the implication for Beurling systems.

For ordinary primes specifically: Lambda(n) >= 0 is known unconditionally, but W(f,f) >= 0 is equivalent to RH. No proof connects Lambda positivity to W positivity without invoking RH.

**Classification: REFUTED for Beurling; UNKNOWN for ordinary primes.**

### Arrow 2: Weil positivity W(f,f) >= 0 => RH

**Status: PROVEN EQUIVALENCE.**

This is Weil's criterion (1952). W(f,f) >= 0 for all admissible f if and only if RH holds.

**Classification: EQUIVALENT.**

### Arrow 3: Lambda(n) >= 0 => RH

**Status: UNKNOWN.**

No theorem is known connecting von Mangoldt positivity to horizontal zero localization for ordinary primes. The Beurling countermodel shows that in generality it is false.

**Classification: UNKNOWN for ordinary primes (and the question is open).**

---

## Adjacent Criteria

### PNT => RH

**Status: REFUTED.**

PNT (psi(x) ~ x) is equivalent to: no zeros on Re(s) = 1. This is strictly weaker than RH (Re(rho) = 1/2 for all rho). The PNT does not imply RH.

**Classification: REFUTED.**

### Zero-free region Re(s) > 1 - c/log|t| => RH

**Status: REFUTED.**

The classical zero-free region is known unconditionally but is strictly weaker than RH. Many zeros could lie in 1/2 < Re(s) < 1 - c/log|t| without violating the known zero-free region.

**Classification: REFUTED.**

### Li coefficients lambda_n >= 0 => RH

**Status: PROVEN EQUIVALENCE.**

Li's criterion (1997): all lambda_n >= 0 if and only if all nontrivial zeros of zeta satisfy Re(rho) = 1/2.

**Classification: EQUIVALENT.**

### Selberg class axioms (degree 1) => RH

**Status: UNKNOWN.**

For degree-1 Selberg class L-functions, the relevant GRH is open. No theorem derives RH from the Selberg axioms alone.

**Classification: UNKNOWN.**

### Nyman-Beurling criterion => RH

**Status: PROVEN EQUIVALENCE.**

The Nyman-Beurling criterion (completeness of certain function classes in L^2(0,1)) is equivalent to RH.

**Classification: EQUIVALENT.**

### zero density N(sigma, T) << T^A => RH

**Status: REFUTED.**

Current unconditional zero density estimates allow for zeros with Re(rho) > 1/2 + epsilon. The density theorem is strictly weaker than RH.

**Classification: REFUTED.**

### Lambda(n) >= 0 + exact prime structure (no known shortcut) => RH

**Status: UNKNOWN AND OPEN.**

This is precisely the Riemann Hypothesis. No intermediate step is known.

**Classification: OPEN (= RH).**

---

## Critical Logical Finding

**The logical chain Lambda(n) >= 0 => RH has no known proof and admits Beurling countermodels in full generality.**

**For ordinary primes specifically, the implication is OPEN and equivalent to RH itself.**

**No intermediate arithmetic property between "Lambda >= 0" and "Weil positivity" is currently known to both hold unconditionally for zeta AND independently imply RH.**

This precisely characterizes the Riemann Rigidity Obstruction as it stands after 25 research cycles.
