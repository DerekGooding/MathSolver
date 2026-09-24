# EXPONENT_MAJORIZATION.md

## Phase 9: Prime-Exponent Majorization

Does the CA exponent distribution maximize the Robin functional among all permutations of a fixed prime support?

### Majorization Under a Fixed Denominator
Suppose we fix the integer $n$ (and thus fix the denominator $\ln \ln n$). We want to maximize the numerator $I(n)$. 
Because $I(n)$ is the product of $\frac{1-p^{-(a+1)}}{1-p^{-1}}$, we want to place the largest exponents $a$ on the smallest primes $p$. 
This means $a_2 \ge a_3 \ge a_5 \dots$, which matches the CA structure perfectly.

### Majorization Under Variable Support
If we are allowed to change the integer $n$ by transferring exponents while keeping the *sum* of exponents fixed, the CA conditions perfectly govern the optimal continuous transfer.
However, if we try to extract an independent *inequality* out of this majorization (e.g., $I(n) \le I(N_{CA})$ for numbers of the same size), we only reproduce the CA reduction proven in Cycle 40. Majorization theory confirms that CA numbers are the extremal envelope, but it provides no *quantitative limit* on the height of that envelope.

**Conclusion:** Majorization proves the CA structure is extremal, but it cannot evaluate the maximum value. The evaluation step strictly requires bounding the Mertens product, falling back into the analytic trap identified in `CA_MERTENS_DECOMPOSITION.md`.
