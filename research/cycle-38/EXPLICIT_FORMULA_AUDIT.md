# EXPLICIT_FORMULA_AUDIT.md

## Phase 13: Explicit Formula Without Circularity

Can we use the explicit formula purely as a translation mechanism?

### The Translation
$\neg RH \implies$ Zeros at $1/2+\delta \implies \psi(x)$ oscillates with amplitude $x^{1/2+\delta} \implies \sigma(n)$ violates Lagarias limit for Colossally Abundant numbers.

### The Independent Bound Search
Can we independently bound $\sigma(n)$?
- We cannot use Robin/Lagarias theorems (they are equivalents).
- We cannot use Nicolas (equivalent).
- We cannot use Mertens bounds (false/equivalent).
- What about pure divisor bounds? Unconditionally, $\sigma(n) = O(n \log \log n)$. But the constant is what matters. The difference between the unconditional constant and the RH constant $e^\gamma$ is precisely the domain of the small $\delta$ problem.

**Conclusion:** The explicit formula accurately translates the failure of RH into a discrete divisor violation. However, finding an independent theorem to bound the divisors fails because divisor bounds inherently track the prime gaps, which inherently track the explicit formula. The circularity is absolute.
