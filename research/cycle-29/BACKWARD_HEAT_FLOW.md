# BACKWARD_HEAT_FLOW.md: The Impossibility of Reverse Propagation

## The Central Question
Suppose we know (from Polymath 15 or similar) that $H_t \in \mathcal{LP}$ for some $t_0 > 0$ (e.g., $t_0 = 0.22$). Can we use the exact arithmetic structure of $\Phi$ to take the limit $t \downarrow 0$ under the backward heat flow?

## Forward vs. Backward Heat Flow
The family $H_t(z)$ satisfies the partial differential equation:
$$ \partial_t H_t(z) = -\partial_z^2 H_t(z) $$
This means that increasing $t$ corresponds to the *forward* heat flow applied to the variable $z$. 

**Forward Heat Flow ($t \to t + \delta$):**
- Strongly smoothing.
- Preserves real-rootedness (if $F \in \mathcal{LP}$, then $e^{\delta \partial_z^2}F \in \mathcal{LP}$).
- Variation-diminishing.

**Backward Heat Flow ($t \to t - \delta$):**
- Strongly anti-smoothing (ill-posed for general functions).
- **Destroys** real-rootedness for generic $\mathcal{LP}$ functions.

### Example of Destruction
Consider the simple Laguerre-Pólya function $F(z) = e^{-az^2}$ for $a > 0$.
Applying backward heat flow for time $\delta$ yields $F_{-\delta}(z) = e^{-(a-\delta)z^2}$.
If $\delta > a$, the coefficient becomes positive, the function grows on the real axis, and it leaves the $\mathcal{LP}$ class (its zeros become complex).
Thus, the $\mathcal{LP}$ class is **not closed** under backward heat flow.

## The Theta Kernel Under Backward Flow
We know $H_{0.22} \in \mathcal{LP}$. To reach $H_0 \in \mathcal{LP}$, we would need to apply the backward heat operator $e^{-0.22 \partial_z^2}$. 

Because backward heat flow destroys $\mathcal{LP}$ membership for generic functions, $H_{0.22}$ must be an *extremely non-generic* $\mathcal{LP}$ function to survive the backward flow all the way to $t=0$. 

**What guarantees that $H_{0.22}$ survives?**
The only mathematical guarantee that $H_{0.22}$ survives backward heat flow to $t=0$ without developing complex zeros is if the initial condition $H_0$ had no complex zeros to begin with!

## The Circularity of Backward Flow
To prove that $H_{0.22}$ maintains its real zeros as $t$ goes backwards to $0$, one must prove that $H_0$ is in $\mathcal{LP}$. 
The logic:
$$ H_{0.22} \in \mathcal{LP} \implies H_0 \in \mathcal{LP} $$
is fundamentally invalid unless accompanied by the specific prior knowledge that $H_0 \in \mathcal{LP}$. 

## Conclusion
Backward heat flow cannot transfer real-rootedness from $t>0$ to $t=0$. The special theta structure of $\Phi$ ensures that the forward flow produces real roots quickly (by $t=0.22$), but it does not magically regularize the backward flow. The exact mathematical obstruction is that the inverse heat operator $e^{-t\partial_z^2}$ is not positivity-preserving, and confirming that a specific function survives it is mathematically equivalent to solving the initial value problem directly—which is exactly RH.
