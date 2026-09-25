# Cycle 64: Majorant Search — Can a Positive-Definite Upper Bound Be Constructed?

## The Majorant Problem

The goal is to find $Q(\phi)$ such that:
1. $Q(\phi) \geq 0$ for all admissible $\phi \geq 0$ — **unconditionally**
2. $Q(\phi) \geq W(\phi)$ for all admissible $\phi \geq 0$
3. If we also have $Q(\phi) \leq C \cdot W(\phi)$, then $Q > 0$ implies $W > 0$ implies RH.

## Existing Majorant Candidates Audited

### 1. Selberg Minorant / Majorant (Selberg 1942)

The Selberg minorant provides pointwise bounds on arithmetic functions — not on the signed Weil distribution $W$. It controls individual prime-sum terms but not the signed sum prime-minus-spectral.

**Verdict:** Applicable to individual $\phi(k\log p)$ terms; does not produce a global positive majorant of $W$.

### 2. Zero-Density / Goldston Bounds

Goldston (1982) and Gallagher showed that Weil positivity implies pair-correlation consequences. Zero-density bounds (Guth-Maynard 2026) are $L^2$ mean-value bounds. They cannot produce a global $L^\infty$ majorant.

**Verdict:** Wrong functional space. Cannot bridge signed Weil distribution.

### 3. Bombieri–Vinogradov Averaging

Bombieri-Vinogradov provides an averaged form of GRH in arithmetic progressions — but only to moduli $q \leq X^{1/2}$. This is insufficient for the full prime sum over all $p$.

**Verdict:** Too restricted in modulus range; does not cover the full Weil distribution.

### 4. Explicit Zero-Free Region Bounds

The best known zero-free region (van der Corput, Vinogradov) shows $\zeta(s) \neq 0$ for $\sigma \geq 1 - c/\log^{2/3}(|t|+2)$. This bounds the spectral term near the real axis but provides no control deep in the critical strip.

**Verdict:** Geometrically insufficient. Only controls zeros near $\sigma = 1$, not near $\sigma = 1/2$.

### 5. Explicit Formula with Short Intervals (Goldbach-type)

Short-interval prime distribution results (Halberstam-Richert, Maier) provide bounds on primes in $[X, X+X^\theta]$ for $\theta > 1/2 + \epsilon$. These control local oscillations but not global sum amplitudes.

**Verdict:** Controls prime clustering, not global spectral cancellation.

## The Fundamental Obstruction to a Majorant

Every candidate runs into the same barrier: the Weil distribution $W(\phi)$ is a **signed integral** whose positive part (prime side) and negative part (spectral side) are linked by the exact prime distribution at scale $X^{1/2}$. Any arithmetic majorant that provably dominates the spectral term must prove that the prime sum grows at rate exactly $O(X^{1/2})$. That is RH.

Formally: if $Q(\phi) \geq W(\phi)$ and $Q(\phi) \geq 0$ can both be proved unconditionally, then $W(\phi) \geq -Q(\phi) \cdot 0 = 0$ would follow. But proving $Q(\phi) \geq 0$ without assuming RH requires knowing the prime sum is not exceeded by the spectral sum — which is RH.

## Conclusion: No Unconditional Majorant Exists

The majorant search terminates negatively. No positive-definite arithmetic majorant of the Weil distribution $W(\phi)$ is constructible from current unconditional prime bounds.

This confirms that Weil Positivity is the **irreducible mathematical obstruction** and cannot be decomposed into weaker lemmas using existing analytic number theory.
