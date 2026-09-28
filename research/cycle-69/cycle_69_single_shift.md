# CYCLE69_SINGLE_SHIFT.md

## Exact Solution of the Single-Shift Operator (Phase 5)

### The Single-Shift Operator
Before analyzing the full prime sum, we solve the isolated single-shift operator on $L^2[-L, L]$:
$$ T_a = \Pi_L (S_a + S_{-a}) \Pi_L $$
for a fixed shift $0 < a < 2L$.

### The Chain Decomposition
The operator $(T_a f)(x) = f(x+a) \chi_{[-L, L]}(x+a) + f(x-a) \chi_{[-L, L]}(x-a)$ does not mix all points in $[-L, L]$. It completely decouples the interval into independent discrete sub-chains of points separated by exactly $a$.
For a given starting point $x_0 \in [-L, -L+a)$, the chain consists of the points $\{x_0, x_0+a, x_0+2a, \dots, x_0+m a\}$, where the length of the chain is either $k = \lfloor 2L/a \rfloor$ or $k = \lfloor 2L/a \rfloor + 1$.

### The Exact Eigenvalue
On each independent chain of length $k$, the operator $T_a$ acts identically to a $k \times k$ symmetric tridiagonal matrix with $1$s on the off-diagonals and $0$s on the main diagonal.
The exact eigenvalues of this tridiagonal Toeplitz matrix are known:
$$ \lambda_j = 2 \cos\left( \frac{j \pi}{k + 1} \right) \quad \text{for } j = 1, \dots, k $$
The maximum eigenvalue corresponds to $j=1$. 
To maximize the operator norm, we select the longest possible chain in the interval, which has length $k_{\max} = \lfloor 2L/a \rfloor + 1$.
Thus, the true exact maximum eigenvalue of the single-shift operator is:
$$ \lambda_{\max}(T_a) = 2 \cos\left( \frac{\pi}{\lfloor 2L/a \rfloor + 2} \right) $$

### The Failure of the Flat Envelope
In Cycle 68, the Rayleigh quotient of the flat envelope $f_{\text{flat}} = 1/\sqrt{2L}$ was assumed to capture the leading behavior. The flat envelope yields:
$$ Q_a(f_{\text{flat}}) = 2 \left( 1 - \frac{a}{2L} \right) $$

**Comparison:**
For small $a \ll 2L$, the chain length $k \approx 2L/a$. 
The exact eigenvalue Taylor expands to:
$$ 2 \cos\left( \frac{\pi a}{2L} \right) \approx 2 \left( 1 - \frac{\pi^2 a^2}{8 L^2} \right) $$
The flat envelope yields a **linear** penalty $1 - O(a)$. The true eigenvalue yields a **quadratic** penalty $1 - O(a^2)$. 
For small shifts, the true eigenvalue is immensely larger than the flat envelope prediction. This explicitly invalidates the geometric overlap logic as an upper bound. The top eigenfunction is a half-sine wave along the chain, completely negating the linear area-loss penalty.
