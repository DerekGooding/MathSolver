# Cycle 64: Li Criterion — Full Audit

## Li's Criterion Statement

**Theorem (Li 1997):** The Riemann Hypothesis holds if and only if
$$\lambda_n := \sum_\rho \left[1 - \left(1 - \frac{1}{\rho}\right)^n\right] > 0 \quad \forall n \geq 1$$
where the sum is over all non-trivial zeros $\rho$ of $\zeta$.

## Known Results

| Result | Status | Source |
|--------|--------|--------|
| $\lambda_n > 0$ numerically to $n \leq 10^{23}$ | Known | Platt-Trudgian 2021 |
| $\lambda_n > 0$ follows from RH | Proved | Li 1997 |
| $\lambda_n < 0$ for some $n$ implies RH false | Proved | Li 1997 |
| Asymptotic $\lambda_n \sim \frac{n}{2}\log n$ under RH | Proved | Maslanka 2004 |
| Explicit prime-sum formula for $\lambda_n$ | Known | Bombieri 1998 |
| Proof $\lambda_n > 0$ for all $n$ without assuming RH | **Unknown** | — |

## Why the Direct Proof Fails

The explicit prime-sum formula for $\lambda_n$ (Bombieri 1998) is:

$$
\lambda_n = 1 + n\bigl(\tfrac{1}{2}\log\pi - 1 + \tfrac{\gamma}{2}\bigr) + \sum_{j=2}^{n}\binom{n}{j}\sum_{p,k}\frac{(\log p)^j}{p^{k/2}\cdot k}
$$

To prove $\lambda_n > 0$ directly:
1. The negative part of the sum must be bounded from above.
2. The prime sums $\sum_{p} (\log p)^j / p^{1/2}$ grow as $\sim X^{1/2} (\log X)^j$ (under RH) or faster (without RH).
3. Proving that the prime term dominates requires controlling these sums to $O(X^{1/2})$.
4. That control is equivalent to the prime number theorem in the strongest form — i.e., RH itself.

## The Sign-Change Horizon

When RH is false with a zero at $\sigma = \beta > 1/2$:
- The defect zero contributes $\sim n(\beta - 1/2)$ to $\lambda_n$ for large $n$.
- Because this linear growth exceeds the $O(n \log n)$ growth of the pure part (in relative terms), $\lambda_n$ must eventually go **negative**.
- The sign change occurs near $n_c \sim \exp(1/(\beta - 1/2)^2)$ (rough estimate).

For $\beta = 0.9$: $n_c \sim e^{25} \approx 7 \times 10^{10}$. This is far beyond direct computational verification but in principle detectable.

## Computational Evidence

From `li_criterion_audit.py` and `weil_positivity_audit.py`:
- Pure zeros: $\lambda_n$ grows monotonically at rate $\sim 0.1 \cdot n\log n$
- Impure zeros ($\sigma=0.9$): $\lambda_n$ grows **faster** in the range $n \leq 30$ (because the off-line zero adds positive short-range contributions)
- The eventual sign change is inaccessible at small $n$ — demonstrating why numerical verification up to $n = 10^{23}$ provides no unconditional proof

## Conclusion

Li's criterion is an elegant reformulation of Weil Positivity but not an independent proof route. The smallest missing theorem is:

$$\boxed{\text{Prove } \lambda_n > 0 \text{ for all } n \geq 1 \text{ using only unconditional prime-sum estimates}}$$

This is equivalent to RH and currently inaccessible.
