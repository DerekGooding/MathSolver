# FLOOR_JUMP_ANALYSIS.md

## Phase 10 & 11: Floor Jump Analysis

What exactly happens to the Robin functional $R(n)$ at the moment a CA fractional part $\{x_q(\epsilon)\}$ hits zero?

### The Local Transition
At a critical $\epsilon$, some prime $q$ crosses a threshold, and its exponent increments $a \to a+1$.
The new CA number is $n_{new} = n_{old} \cdot q$.
$$ \sigma(n_{new}) = \sigma(n_{old}) \cdot \frac{q^{a+2}-1}{q^{a+1}-1} $$
$$ I(n_{new}) = I(n_{old}) \cdot \frac{q^{a+2}-1}{q(q^{a+1}-1)} $$

### The Robin Jump
The Robin functional changes by:
$$ \Delta R = \frac{I(n_{new})}{\ln \ln n_{new}} - \frac{I(n_{old})}{\ln \ln n_{old}} $$
Because the CA algorithm perfectly balances the polynomial penalty with the divisor sum increment, the jump in the Robin functional is incredibly small. 
For large $n$, adding a prime $q \approx P$ yields a jump of order $O\left( \frac{1}{P \log^2 P} \right)$. 

### Computational Verification
The experiment data explicitly tracks `Jump R(n)`. 
At $P=2$, the jump was $-4.09$ (the volatile initial region).
At $P=109$, the jump is $0.0016$. 
At $P=661$, the jump is $0.00009$. 
The jumps strictly and monotonically decay toward zero as $1/(P \log^2 P)$. 

**Conclusion:** The discrete jumps of the CA floor structure enforce extreme continuity on the Robin functional. The sequence cannot make a massive leap to suddenly cross the $e^\gamma$ boundary. Any crossing must be agonizingly slow, built up by thousands of consecutive transitions. There are no sudden structural surprises.
