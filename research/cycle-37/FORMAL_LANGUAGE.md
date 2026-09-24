# FORMAL_LANGUAGE.md

## The Target Theory

To analyze the independence of the Riemann Hypothesis, we must express it as a formal sentence in the language of first-order arithmetic $\mathcal{L}_{PA} = \{0, 1, +, \times, <, =\}$. 
Complex analysis, logarithms, and exponentials do not natively exist in this language. 

### The Lagarias Criterion
The Lagarias formulation states that RH is equivalent to:
$$ \forall n \ge 1, \quad \sigma(n) \le H_n + e^{H_n} \log H_n $$

To formalize this in $\mathcal{L}_{PA}$, we must express every component using bounded integer quantifiers.
1. **$\sigma(n)$**: Computable via a bounded sum over divisors $d \le n$. Trivially definable in $\mathcal{L}_{PA}$ using bounded existential quantifiers (to check $d \mid n$).
2. **$H_n$**: The sum of reciprocals $1/1 + 1/2 + \dots + 1/n$. To avoid fractions, we scale the inequality by $n!$ or another common denominator. Let $D_n = \text{lcm}(1, 2, \dots, n)$. Then $H_n = A_n / D_n$ where $A_n$ and $D_n$ are integers computable from $n$.
3. **$e^{H_n} \log H_n$**: This is a transcendental function. It must be approximated using Taylor series bounded by strict rational error bounds, converting the inequality into a sequence of Diophantine checks.

**Conclusion:** The Lagarias criterion can be rigorously written as a $\Pi_1^0$ formula in first-order arithmetic, which takes the form $\forall n \in \mathbb{N}, \text{LagariasBounded}(n)$, where $\text{LagariasBounded}$ is a $\Delta_0$ (bounded quantifier) formula involving large but finite rational approximations.
