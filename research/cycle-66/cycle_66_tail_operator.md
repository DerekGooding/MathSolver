# CYCLE66_TAIL_OPERATOR.md

## The Infinite Tail Operator ($R_{L,T}$)

### Definition (Phase 3)
Let $V_N$ be the span of the first $N$ eigenfunctions of the Archimedean operator $A_L$ (e.g., Prolate Spheroidal Wave Functions).
The orthogonal projection is $\Pi_N$. The finite operator is $T_{L,N} = \Pi_N T_L \Pi_N$.
The exact infinite tail operator is $R_{L,N} = T_L - T_{L,N}$.

### Block Decomposition
We can write the full operator in the $L^2$ basis as:
$$ T_L = \begin{pmatrix} A_{\text{core}} - P_{\text{core}} & -P_{\text{cross}} \\ -P_{\text{cross}}^* & A_{\text{tail}} - P_{\text{tail}} \end{pmatrix} $$
Notice that $A_L$ is completely diagonal in this basis, so there are no cross-terms for the Archimedean part. All infinite-dimensional coupling comes purely from the prime shift operator $P_L$.

### The Continuous Tail ($C_{\text{tail}}$)
The isolated tail block is $C = A_{\text{tail}} - P_{\text{tail}}$.
**Properties:**
1. $A_{\text{tail}}$ is a diagonal unbounded operator with spectrum starting at $\lambda_{N+1}$.
2. $P_{\text{tail}}$ is a bounded operator with norm $\|P_L\| \le \sum_{p^k \le e^{2L}} \frac{\log p}{p^{k/2}} =: \mathcal{C}_L$.
3. Therefore, $C$ is strictly positive definite if $\lambda_{N+1}(A_L) > \mathcal{C}_L$.

### The Exact Analytic Tail Bound (Phases 4, 7)
Because $P_L$ is a bounded perturbation, we can write an exact analytic lower bound for the tail:
$$ \langle f_{\text{tail}}, C f_{\text{tail}} \rangle \ge (\lambda_{N+1} - \mathcal{C}_L) \|f_{\text{tail}}\|^2 $$
This proves that the tail operator $R_{L,N}$ acts as a coercive, positive-definite operator on the high-frequency subspace *provided* the cutoff frequency $N$ is chosen high enough.

**The Crucial Failure:**
The continuous operator mathematics works perfectly. However, $\lambda_N(A_L) \sim N \cdot L^{-3}$. 
The required basis dimension $N$ to achieve $\lambda_{N+1} > \mathcal{C}_L$ grows linearly with $\mathcal{C}_L \cdot L^3$.
Since $\mathcal{C}_L \sim e^L$, the required matrix dimension $N$ grows exponentially with $L$. The continuous operator formulation provides no analytic shortcut to reduce $N$.
