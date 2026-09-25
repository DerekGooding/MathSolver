# CYCLE57_ADDITIVE_ENERGY.md

## Additive Energy is Blind to Horizontal Zero Displacements

### Phase 4 & Phase 5: The $L^{2k}$ Hierarchy
Can an off-line zero (creating a massive partial sum $M(X) \approx X^\beta$) force a violation of the maximum possible additive energy of the sequence?

We convert the Fourier moments to exact additive combinatorial counts:
$$ \|S_N\|_{L^{2k}}^{2k} = \int_{\mathbb{T}} |S_N(t)|^{2k} dt = \sum_{n_1+\dots+n_k = m_1+\dots+m_k} \mu(n_1)\dots\mu(n_k)\mu(m_1)\dots\mu(m_k) $$

The absolute combinatorial maximum of this sum (for any sequence bounded by 1) is simply the number of solutions to the equation, which is $O(N^{2k-1})$.

### The Lower Bound from $M(N)$
By Holder's inequality (or focusing strictly on the $t=0$ frequency), the massive peak at zero provides a lower bound for the total integral:
$$ \|S_N\|_{L^{2k}}^{2k} \ge \frac{|S_N(0)|^{2k}}{N^{k-1}} = \frac{N^{2k\beta}}{N^{k-1}} = N^{2k\beta - k + 1} $$

### The Critical Threshold
For an off-line zero to cause an *impossible* combinatorial explosion, we would need the lower bound to exceed the absolute maximum:
$$ 2k\beta - k + 1 > 2k - 1 \implies 2k\beta > 3k - 2 \implies \beta > \frac{3}{2} - \frac{1}{k} $$
Since $\beta < 1$, this inequality is **never satisfied** for any $k \ge 2$.
An off-line zero ($\beta = 0.8$) contributes an amount to the additive energy that is astronomically smaller than the background combinatorial noise of $O(N^3)$. 

**Conclusion:** Additive energy is completely incapable of detecting the $X^\beta$ scaling of an off-line zero.
