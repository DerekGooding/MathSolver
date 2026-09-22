# Countermodel Test: Von Mangoldt Positivity vs Off-Critical Zeros

## Objective

Construct the strongest possible synthetic L-function with Lambda(n) >= 0 but an off-critical-line zero.

## Stage A: Generic Non-Negative Dirichlet Series

**Construction:** Take any entire function E(s) with a zero at rho_0 = 3/4 + i*T for some T > 0, together with its functional-equation orbit {3/4+iT, 1/4+iT, 3/4-iT, 1/4-iT}. Define F(s) = E(s) * E(1-s) (or a suitable product). This satisfies a functional equation but has no Euler product.

**Result:** Off-line zeros trivially possible. Lambda coefficients can be defined formally but bear no relation to primes.

**Verdict:** Level 1 countermodel exists. No arithmetic content.

## Stage B: Beurling Prime System Countermodel

**Construction:** The existence of Beurling prime systems whose associated zeta function has zeros off the critical line is known in the literature (Lagarias, various authors). Specifically:

One can construct Beurling prime sequences P = {p_1, p_2, ...} (real numbers > 1) such that:
- The counting function pi_P(x) satisfies pi_P(x) ~ x/log x (PNT-like behavior).
- The associated Lambda_P(n) >= 0 by construction.
- The Beurling zeta function zeta_P(s) has zeros off Re(s) = 1/2.

This is a Level 2 countermodel: Lambda >= 0, prime-power support, Euler product structure, but synthetic primes.

**Classification:** COUNTERMODEL EXISTS. Von Mangoldt positivity + Beurling Euler product does NOT imply RH.

**Critical caveat:** The Beurling system fails to satisfy the exact identity Lambda_P(n) = log p when n = p exactly -- the weights log p_j are determined by the synthetic primes p_j, not by ordinary primes. The exact log p structure of the ordinary Lambda is not present.

## Stage C: Imposing PNT

**Additional constraint:** Require psi_P(x) ~ x (PNT for the synthetic prime system).

**Result:** PNT is known to be consistent with off-line zeros in Beurling systems (with appropriate choice of prime distribution). PNT for Beurling systems does not imply RH for those systems.

**Classification:** PNT alone does not eliminate the countermodel.

## Stage D: Imposing Exact Functional Equation

**Additional constraint:** Require the same completed functional equation as zeta: xi_P(s) = xi_P(1-s), with exactly the same gamma factor pi^{-s/2} Gamma(s/2).

**Result:** This is highly restrictive. The Conrey-Farmer-Keating-Rubinstein-Snaith random matrix philosophy suggests that the gamma factor determines the "conductor" and "degree" of the L-function. Requiring exactly the same gamma factor as zeta essentially forces the L-function to have degree 1 in the Selberg class sense.

For degree-1 L-functions in the Selberg class, the known theory strongly suggests (but has not proved) that RH holds. Specifically, degree-1 L-functions are conjectured (and in many cases proved) to be Dirichlet L-functions or shifts thereof -- and GRH for Dirichlet L-functions is open.

**Classification at Stage D:** UNKNOWN. Imposing the exact zeta gamma factor on a Beurling system severely restricts the construction but does not provably eliminate off-line zeros.

## Stage E: Imposing Ordinary Integer Primes with All Lambda = 1 Coefficients

**Setup:** This is -zeta'/zeta(s) itself. The Euler product is the ordinary zeta function. This is not a synthetic construction -- it IS zeta.

**Classification:** CANNOT CONSTRUCT A COUNTERMODEL. Because this is zeta(s) itself, asking for an off-line zero is asking for a counterexample to RH.

## Overall Countermodel Assessment

| Stage | Lambda >= 0? | Off-line zero possible? | What fails? |
|-------|-------------|------------------------|-------------|
| A: Generic | Formally | Yes (trivially) | No arithmetic content |
| B: Beurling | Yes | Yes (known) | Synthetic primes, not ordinary |
| C: + PNT | Yes | Yes (consistent) | PNT does not force Re(rho) = 1/2 |
| D: + Exact gamma | Yes | Unknown | Severe restriction but not proved impossible |
| E: Ordinary primes | Yes | Unknown (= RH) | This is the actual question |

## Critical Finding

**The construction fails at Stage E by definition** -- we cannot construct a countermodel using ordinary primes without refuting RH. The failure is not because an independent theorem prevents it; the failure is because the question IS RH.

This confirms that von Mangoldt positivity + Beurling structure is insufficient (Stage B provides a countermodel), but the exact structure of ordinary primes is precisely where the question is hard.

**No independent theorem separates Stage D from Stage E.** This is the exact gap the Riemann Rigidity Obstruction identified in Cycles 17-24 remains at.
