# Definition of the Arithmetic Positivity Quantity

## Exact Definition
We define $A_L(T)$ as the EXACT and COMPLETE arithmetic side of the Weil explicit formula evaluated on the test function $F_T(x) = K_L(x) e^{-iTx}$, where $K_L(x) = \max(0, 1 - |x|/L)$ is the Fejér kernel.

$$ A_L(T) = \text{Poles}_L(T) + \text{Primes}_L(T) + \text{Archimedean}_L(T) $$

Where:
$$ \text{Poles}_L(T) = \int_{-L}^L \left(1 - \frac{|x|}{L}\right) e^{-iTx} (e^{x/2} + e^{-x/2}) dx $$

$$ \text{Primes}_L(T) = - 2 \sum_{p^m \le e^L} \frac{\log p}{p^{m/2}} \left(1 - \frac{m \log p}{L}\right) \cos(T m \log p) $$

$$ \text{Archimedean}_L(T) = \frac{1}{\pi} \int_{-L}^L \left(1 - \frac{|x|}{L}\right) e^{-iTx} e^{x/2} \left[ \frac{1}{2} \log \pi - \operatorname{Re} \frac{\Gamma'}{\Gamma}\left(\frac{1}{4} + \frac{ix}{2}\right) \right] dx $$

## The Proposition
The Arithmetic Positivity Theorem states that:
$$ A_L(T) \ge 0 \quad \text{for all } T \in \mathbb{R} \text{ and all } L > 0 $$

This is NOT an asymptotic statement. It is a proposed exact inequality holding for the fully truncated objects at every finite $L$.
