# Arithmetic Failure Point

## Level 1: Analytic + Functional Equation
Off-line zeros are trivially possible. Entire functions satisfying $F(s) = F(1-s)$ and $F(\bar{s}) = \overline{F(s)}$ can have zeros anywhere symmetric about the critical line.

## Level 2: + Euler Product Over Beurling Generalized Primes
Possible. Beurling prime systems with irregular counting functions $N_{\mathcal{B}}(x)$ produce zeta functions with off-line zeros or zeros in $\Re(s) > 1$. The pathology is the failure of the PNT for the synthetic prime system.

## Level 3: + Standard Prime Euler Product (Coefficients All 1)
Unknown. This is $\zeta(s)$ itself. No countermodel is known, but no proof of impossibility exists without RH.

## The Exact Failure Point
The transition from Level 2 to Level 3 is critical. The properties that fail when off-line zeros are introduced into a standard prime Euler product include:
1. **Von Mangoldt positivity:** $\Lambda(n) \ge 0$ for all $n$, combined with the Perron formula.
2. **Dirichlet convolution identities:** The identity $\log = \Lambda * 1$ (or equivalently $\zeta'/\zeta = -\sum \Lambda(n) n^{-s}$) with positive $\Lambda$ places a rigid constraint on where the poles of $\zeta'/\zeta$ can appear.
3. **Prime Number Theorem:** The PNT ($\psi(x) \sim x$) constrains the distribution of zeros to the strip $0 < \Re(s) < 1$ and imposes quantitative bounds on how far zeros can stray horizontally.

## What This Does NOT Prove
None of these properties currently constitute an independent proof of RH. They are all either:
- Known to be unconditional for $\zeta(s)$ but not known to force $\Re(\rho) = 1/2$; or
- Equivalent to zero-density estimates that do not yet achieve the sharp horizontal constraint.

## Candidate Rigidity Property R
The most promising candidate is the property $\Lambda(n) \ge 0$, combined with the exact Dirichlet convolution identity $-\zeta'/\zeta(s) = \sum_n \Lambda(n) n^{-s}$. This means that $-\zeta'/\zeta$ has a positive Dirichlet series for $\Re(s) > 1$, which imposes sign constraints on the Laurent expansion near any pole. However, a proof that this forces $\Re(\rho) = 1/2$ remains unknown and is the exact open question.
