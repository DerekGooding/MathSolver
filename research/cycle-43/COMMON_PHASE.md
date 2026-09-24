# COMMON_PHASE.md

## Phase 10: Common-Phase Reduction

The continuous flow does possess a common large parameter $L = \log(1/\epsilon)$.
Let us formalize this reduction exactly.
$$ x_q(\epsilon) = \frac{\log((q^{1+\epsilon}-1)/(q^\epsilon-1))}{\log q} $$
For $\epsilon \to 0$, we have $q^\epsilon - 1 = \epsilon \log q \left( 1 + \frac{1}{2}\epsilon \log q + \dots \right)$.
Then:
$$ x_q(\epsilon) = \frac{L}{\log q} - \frac{\log \log q}{\log q} + \frac{\log(q-1)}{\log q} + O(\epsilon) $$

### The 1-Dimensional Flow
This means the entire trajectory of the system lies along a 1-dimensional ray in the $\pi(P)$-dimensional torus.
The direction vector of this ray is $\vec{v} = \left( \frac{1}{\log 2}, \frac{1}{\log 3}, \dots, \frac{1}{\log P} \right)$.
The time parameter is $L$.
The starting offset vector is $\vec{\beta} = \left( \frac{\log(q-1) - \log \log q}{\log q} \right)$.

Because the flow is 1-dimensional, its spatial geometry is trivial: it is a straight line wrapping around the torus. It is the discrete *sampling* of this flow at self-intersecting hyperplanes (where coordinates hit integers) that creates the complex structure of the CA sequence.
