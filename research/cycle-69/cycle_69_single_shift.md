# CYCLE69_SINGLE_SHIFT.md

## Exact Solution of the Single-Shift Operator (Corrected)

### The Single-Shift Operator
We analyze the isolated single-shift operator on $L^2[-L, L]$:
$$ T_a = \Pi_L (S_a + S_{-a}) \Pi_L $$
for a fixed shift $0 < a < 2L$.

### The Chain Decomposition
The operator $(T_a f)(x) = f(x+a) \chi_{[-L, L]}(x+a) + f(x-a) \chi_{[-L, L]}(x-a)$ completely decouples the interval into independent discrete sub-chains of points separated by exactly $a$.
For a given starting point, the chain consists of $\{x_0, x_0+a, \dots, x_0+m a\}$. The maximum possible chain length in the interval is $k_{\max} = \lfloor 2L/a \rfloor + 1$.

### The Exact Supremum
On each chain of length $k$, the operator acts identically to a $k \times k$ symmetric tridiagonal Toeplitz matrix with $1$s on the off-diagonals.
The exact eigenvalues of this matrix are known:
$$ \lambda_j = 2 \cos\left( \frac{j \pi}{k + 1} \right) $$
Thus, the true exact supremum of the single-shift operator is:
$$ \sup \operatorname{spec}(T_a) = 2 \cos\left( \frac{\pi}{\lfloor 2L/a \rfloor + 2} \right) $$

### The Failure of the Flat Envelope
The flat envelope $f_{\text{flat}} = 1/\sqrt{2L}$ yields the Rayleigh quotient:
$$ Q_a(f_{\text{flat}}) = 2 \left( 1 - \frac{a}{2L} \right) $$

**Adversarial Counterexample:**
Let $2L = 6.0$, and evaluate a massive shift $a = 5.9$.
- The flat envelope yields $Q_{5.9} = 2(1 - 5.9/6.0) = 0.033$.
- The true supremum is $k_{\max} = \lfloor 6.0/5.9 \rfloor + 1 = 2$.
- The true supremum value is $2 \cos(\pi / 3) = 1.000$.

By concentrating its mass entirely at the endpoints (e.g., narrow symmetric bumps near $x = -3.0$ and $x = 2.9$), a test function can achieve an overlap of $\approx 1.0$. The linear area-loss heuristic $1 - a/2L$ is decisively false as a universal bound. It is strictly the evaluation of the flat trial state.
