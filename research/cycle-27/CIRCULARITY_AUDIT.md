# CIRCULARITY_AUDIT.md: Circularity Test for All Major Candidates

## Audit Protocol

For each candidate property P, answer:
1. Can P be defined without mentioning zeros?
2. Can P be formulated without assuming RH?
3. Can P be established from currently known unconditional mathematics?
4. Does proving P secretly require Weil positivity or an equivalent?
5. Does P reduce algebraically to an existing RH criterion?
6. Is the implication P => RH genuinely nontrivial (not trivial)?

---

## Audit 1: Weil Positivity W(f,f) >= 0

1. Can P be defined without mentioning zeros? PARTIALLY. The sum over zeros appears explicitly.
2. Without assuming RH? YES -- it can be formulated as a question about a functional.
3. Established unconditionally? NO.
4. Secretly requires Weil positivity? YES, this IS Weil positivity.
5. Reduces to existing criterion? YES, this IS the criterion.
6. Implication nontrivial? TRIVIALLY TRUE (it is equivalent to RH).

**Classification: CIRCULAR. This is the defining RH-equivalent criterion.**

---

## Audit 2: Li Coefficients lambda_n >= 0

1. Without zeros? NO -- lambda_n = sum_rho [1 - (1 - 1/rho)^n] is explicitly a sum over zeros.
2. Without RH? YES (as a statement to be verified).
3. Unconditionally established? NO.
4. Secretly Weil? YES -- lambda_n >= 0 for all n is equivalent to Weil positivity.
5. Reduces to existing? YES, equivalent to RH.
6. Nontrivial? TRIVIALLY TRUE.

**Classification: CIRCULAR (RH-equivalent, not independent).**

---

## Audit 3: de Bruijn-Newman Lambda >= 0 (Rodgers-Tao)

1. Without zeros? Lambda is defined via the heat-flow deformation of xi, which relates to zeros,
   but the bound Lambda >= 0 does not require knowing zero locations.
2. Without RH? YES -- this is an unconditional theorem.
3. Unconditionally established? YES (Rodgers-Tao 2020).
4. Secretly Weil? NO -- the proof does not use Weil positivity.
5. Reduces to existing criterion? NO for the "Lambda >= 0" direction. Lambda <= 0 is equivalent to RH.
6. Nontrivial? YES for Lambda >= 0. The bound Lambda <= 0 would trivially be equivalent to RH.

**Classification: GENUINELY INDEPENDENT for Lambda >= 0. The proved bound is not circular.
The open bound Lambda <= 0 is equivalent to RH. Only the proved bound Lambda >= 0 clears
the audit. It provides partial horizontal information but not full RH.**

---

## Audit 4: GORZ Jensen Polynomial Hyperbolicity (fixed d, sufficiently large n)

1. Without zeros? Jensen polynomials are defined from Taylor coefficients of xi, which encode
   zeros. However, their hyperbolicity can be verified without knowing zero locations.
2. Without RH? YES -- proved unconditionally.
3. Unconditionally established? YES (GORZ 2019).
4. Secretly Weil? NO. The proof uses probability theory and the CLT, not Weil positivity.
5. Reduces to existing? NO. Full hyperbolicity for all d and n would be equivalent to RH,
   but the proved partial version is not.
6. Nontrivial? YES.

**Classification: GENUINELY INDEPENDENT (for the proved version). Provides partial
horizontal information about the structure of xi but does not imply RH.**

---

## Audit 5: Conrey > 2/5 Proportion

1. Without zeros? The count of zeros on Re(s) = 1/2 requires knowing zero locations, but
   the theorem can be stated as a proportion statement about zeta's integrals.
2. Without RH? YES -- proved unconditionally.
3. Unconditionally established? YES.
4. Secretly Weil? NO.
5. Reduces to existing? NO.
6. Nontrivial? YES.

**Classification: GENUINELY INDEPENDENT. Provides partial Type H information. Not circular.**

---

## Audit 6: Hilbert-Polya Spectral Construction

1. Without zeros? H is defined as an operator whose spectrum EQUALS {Im(rho)}, so zeros
   appear explicitly in the definition.
2. Without RH? Can be stated without assuming RH.
3. Unconditionally established? NO -- no such H has been rigorously constructed.
4. Secretly Weil? The self-adjointness step, if equivalent to Weil positivity, would be circular.
5. Reduces to existing? Self-adjointness => real spectrum => Re(rho) = 1/2. The question is
   whether self-adjointness can be proved independently.
6. Nontrivial? The spectral connection would be highly nontrivial if established.

**Classification: OPEN AND POTENTIALLY NON-CIRCULAR, but not yet established.
If self-adjointness can be proved from first principles without encoding RH, the construction
would pass the circularity audit. No current construction achieves this.**

---

## Audit 7: Selberg Class / Automorphicity Route

**Mechanism:** "Automorphic L-functions satisfy GRH."

1. Without zeros? Automorphicity is defined via representation theory, not zero locations.
2. Without RH? YES.
3. Unconditionally established? Automorphicity of zeta is trivially true (degree-1 L-function).
   GRH for automorphic forms is OPEN.
4. Secretly Weil? GRH for automorphic forms is not known to reduce to Weil positivity.
5. Reduces to existing? GRH for zeta is RH. So "automorphic => GRH" is not circular
   for the GENERAL statement, but is equivalent to RH for zeta specifically.
6. Nontrivial? YES.

**Classification: OPEN. Not circular in general, but for zeta specifically, automorphicity
is trivially known, and "zeta satisfies GRH" is exactly RH. No new route.**

---

## Summary of Circularity Audit

| Candidate | Circular? | Independent? | Proved? | Implies RH? |
|-----------|-----------|--------------|---------|-------------|
| Weil positivity | YES | NO | NO | YES (equiv) |
| Li criterion | YES | NO | NO | YES (equiv) |
| Lambda >= 0 | NO | YES | YES | PARTIAL only |
| GORZ Jensen | NO | YES | YES | PARTIAL only |
| Conrey 2/5 | NO | YES | YES | PARTIAL only |
| Hilbert-Polya | POTENTIALLY NO | POTENTIALLY | NO | YES if proved |
| Selberg/Automorphic | NO in general | YES in general | NO for zeta/RH | Open |

**Key finding:** The three strongest unconditional results (Lambda >= 0, GORZ, Conrey) all
pass the circularity audit but provide only partial horizontal information. The one candidate
that could provide full horizontal information (Hilbert-Polya spectral construction) has not
been rigorously established. All equivalent-to-RH criteria are circular as independent proof routes.
