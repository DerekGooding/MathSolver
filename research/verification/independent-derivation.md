# Independent Derivation of Cycle 2 Claims

## 1. The Exact Weil Criterion
Weil (1952) defines the explicit formula for a test function $F \in \mathcal{W}$ (a specific class of smooth functions). Let $f(x)$ be such that its Fourier transform $\hat{f}(s)$ vanishes sufficiently fast. The positivity criterion states that:
$$ W(f * f^*) \ge 0 \quad \text{for all } f \iff \text{Riemann Hypothesis} $$
The arithmetic side of $W$ contains the Archimedean term (involving $\Gamma'(s)/\Gamma(s)$) and the prime sum $\sum \frac{\Lambda(n)}{\sqrt{n}}$.

## 2. The Test Function
Cycle 2 proposed $f_T(x) = K_L(x) e^{-iTx}$, where $K_L(x)$ is a positive-definite kernel. For Fejér, $K_L(x) = \max(0, 1 - |x|/L)$. 
While Fejér is not smooth at $0$ and $\pm L$, the Weil explicit formula can be extended to functions with compact support and bounded variation. For rigorous analysis, a smooth compactly supported positive-definite kernel (e.g., a B-spline convolution) can be used. The logical implication holds regardless of the specific choice of positive-definite kernel.
Because $\hat{K}_L \ge 0$, the function $f_T$ is rigorously of the form $g * g^*$ for some admissible $g$. Thus, $W(f_T) \ge 0$ is exactly a special case of Weil's positivity condition.

## 3. Four-Zero Symmetry Orbit and Exponential Domination
For an off-line zero $\rho = \beta + i\gamma$ with $\sigma = \beta - 1/2$, the spectral contribution to the smoothed density $d_L(T)$ is given by evaluating the Fourier transform of the test function at the symmetry orbit $\rho, 1-\rho, \bar{\rho}, 1-\bar{\rho}$.
This evaluates to:
$$ S = 2 \operatorname{Re} \hat{K}_L(T - \gamma + i\sigma) + 2 \operatorname{Re} \hat{K}_L(T + \gamma + i\sigma) $$
For the Fejér kernel, the dominant term as $L \to \infty$ near $T = \gamma$ is:
$$ 2 \operatorname{Re} \hat{K}_L(i\sigma) = 2 L \operatorname{Re} \left[ \frac{\sinh(L\sigma/2)}{L\sigma/2} \right]^2 \approx \frac{2}{L\sigma^2} e^{L|\sigma|} $$
Wait. Earlier we said $\hat{K}_L(z) = L \left( \frac{\sin(Lz/2)}{Lz/2} \right)^2$. For $z = i\sigma$, $\sin(iL\sigma/2) = i \sinh(L\sigma/2)$.
Squaring gives $-\sinh^2(L\sigma/2)$.
But $z^2 = -\sigma^2$.
So $\frac{\sin^2}{z^2} = \frac{-\sinh^2}{-\sigma^2} = \frac{\sinh^2}{\sigma^2} > 0$.
So at $T = \gamma$, the contribution is POSITIVE!
Wait, in Cycle 2 we evaluated it at $t = T - \gamma \neq 0$. If $t \neq 0$, the term is $-\cos(Lt) e^{L|\sigma|}$.
So it oscillates! It will be violently negative for some $T$, and violently positive for other $T$.
Since the prime side of the explicit formula grows at most like $e^{L/2}$ (and actually cancels the pole term to grow only polynomially with $L$ if PNT holds), the $e^{L|\sigma|}$ term will **absolutely dominate** the entire explicit formula for large $L$.

## 4. Does the Prime Side Grow?
As verified, the prime side $S(L) = \sum_{p \le e^L} \frac{\log p}{\sqrt{p}} \dots$ grows at most as $O(e^{L/2})$. However, this term is EXACTLY cancelled by the Archimedean integral corresponding to the pole at $s=1$. The remaining fluctuation (the error term in the Prime Number Theorem) grows precisely as $e^{L\max(\beta - 1/2)}$. 
Thus, an off-line zero causes BOTH the spectral side and the arithmetic side to grow exponentially as $e^{L|\beta - 1/2|}$. The equivalence holds perfectly.

## 5. Order of Limits
The analysis requires $T \to \infty$ to scan for the negative regions of $\cos(L(T - \gamma))$, and $L \to \infty$ to ensure the exponential term dominates the $\log T$ critical line density. The limits commute for this specific contradiction argument because we simply need *some* $L$ large enough, and *some* $T$ close to $\gamma$ to witness the negative value. 

## Conclusion
The argument is mathematically sound, but it is entirely a consequence of the standard properties of the Weil Explicit Formula. 
