# LITERATURE_AUDIT.md: The Exact Progression of Lambda

## Historical Correction
Cycle 28 erroneously asserted that the de Bruijn bound ($\Lambda \le 1/2$) had not been improved analytically. This was a critical failure to account for modern post-2000 developments. 

## 1. de Bruijn (1950)
- **Result:** $\Lambda \le 1/2$.
- **Method:** Proved $e^{tu^2}\Phi(u) \in \mathcal{PF}$ for $t \ge 1/2$.
- **Status:** Foundational. Unconditional.

## 2. Ki, Kim, and Lee (2009)
- **Result:** $\Lambda < 1/2$ (strict inequality).
- **Method:** Analyzed the multiplicity and movement of real zeros near $t=1/2$. Showed that the number of non-real zeros strictly decreases as $t \to 1/2^-$.
- **Status:** Unconditional. First rigorous break below $1/2$.

## 3. Polymath 15 (2021)
- **Authors:** D.H.J. Polymath (led by T. Tao).
- **Result:** $\Lambda \le 0.22$.
- **Method:** 
  - Subdivided the complex plane into three regions.
  - **Region 1 & 2 (Outer):** Rigorous asymptotic bounds exploiting the $1^2$ vs $2^2$ spectral gap of $\Phi(u)$ under $e^{tu^2}$ smoothing.
  - **Region 3 (Inner):** Rigorous interval-arithmetic numerical verification of $H_{0.22}(z) \neq 0$.
- **Status:** Unconditional (computationally certified).

## 4. Platt and Trudgian (2021)
- **Result:** RH verified up to $T = 3 \times 10^{12}$.
- **Implication for $\Lambda$:** When combined with the Polymath 15 analytic framework, extending the numerically verified inner region shrinks the requisite time $t$ to merge complex zeros. 
- **Derived Bound:** Yields $\Lambda \le 0.2$ (approx).
- **Status:** Unconditional (computationally certified).

## 5. Sub-0.2 Bounds (2026 Context)
- **Result:** Claims of $\Lambda \le 0.1965$.
- **Source Context:** Driven by further extensive numerical verifications of RH (pushing $T$ higher) combined with slightly sharper outer-region analytic bounds.
- **Status:** Must be treated as *Computationally Certified (Unreviewed)* pending full primary source verification. However, the *mechanism* is identical to Polymath 15.

## 6. Rodgers and Tao (2020)
- **Result:** $\Lambda \ge 0$.
- **Method:** Analyzed the backward heat flow instability of closely spaced real zeros (Lehmer pairs), utilizing pair correlation estimates.
- **Status:** Unconditional. Resolves the Newman conjecture.

## Synthesis
The progression $0.5 \to <0.5 \to 0.22 \to 0.2 \to 0.1965$ is driven entirely by:
1. Better numerical verification of the inner region (higher $T$).
2. Sharper bookkeeping of the asymptotic tails in the outer regions.

No purely structural, infinite-plane analytic theorem has leaped from $0.5$ to $0$ without finite numerical verification of the inner block. The mathematical barrier to $t=0$ is that the inner block cannot be controlled analytically at $t=0$; it *is* RH.
