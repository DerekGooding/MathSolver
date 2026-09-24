# CA_PARAMETER_SEQUENCE.md

## Phase 1: Reconstruct the Exact CA Parameter Sequence

The Alaoglu-Erdős optimization relies on the master parameter $\epsilon$. 
The exponent for each prime $q$ is $a_q(\epsilon) = \lfloor x_q(\epsilon) \rfloor - 1$, where:
$$ x_q(\epsilon) = \frac{\log((q^{1+\epsilon}-1)/(q^\epsilon-1))}{\log q} $$

### The Discrete Thresholds
We do not evaluate this for arbitrary real $\epsilon$. The Colossally Abundant integers are exactly the values of the multiplicative system at the phase transitions. 
A transition occurs when some prime exponent increments, meaning $x_q(\epsilon_k) = m$ for some integer $m \ge 2$.
Setting $x_q(\epsilon) = m$ yields the exact threshold sequence:
$$ \epsilon_{q,m} = \frac{\log\left(1 + \frac{q-1}{q^m-q}\right)}{\log q} $$

The actual sequence of CA numbers is formed by collecting all $\epsilon_{q,m}$ for all $q \ge 2$ and $m \ge 2$, sorting them in strictly descending order:
$$ \epsilon_1 > \epsilon_2 > \epsilon_3 > \dots > \epsilon_k > \dots $$

### The Consequence for Equidistribution
By evaluating $F(\epsilon) = \sum \{x_q(\epsilon)\} \log q$ precisely at $\epsilon_k$, we lock the system into a deterministic arithmetic grid.
At every $\epsilon_k$, at least one fractional part is identically zero: $\{x_q(\epsilon_k)\} = 0$. 
This means the "sampling times" $T_k = \log(1/\epsilon_k)$ are entirely dependent on the frequencies of the system itself. This is equivalent to sampling a continuous waveform exactly at its zero-crossings. Continuous-time uniform equidistribution theorems absolutely do not apply to self-determined discrete sampling grids.
