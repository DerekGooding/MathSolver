# WEYL_AUDIT.md

## Phase 3: Audit the Weyl-Criterion Argument

Cycle 42 claimed that Weyl's Criterion proves the fractional parts emulate independent random variables. We write out the exact requirements.

### The Weyl Criterion
A sequence of vectors $\vec{y}(T)$ in $\mathbb{R}^r$ is equidistributed modulo 1 as $T \to \infty$ if and only if for every non-zero integer vector $\vec{h} \in \mathbb{Z}^r$:
$$ \lim_{N \to \infty} \frac{1}{N} \int_0^N \exp(2\pi i \vec{h} \cdot \vec{y}(T)) dT = 0 $$

### Application to CA Phases
Here, $y_q(T) = \frac{T}{\log q}$. 
The dot product is $\vec{h} \cdot \vec{y}(T) = T \sum_{q} \frac{h_q}{\log q}$.
For the integral to vanish, we must ensure that the frequency of the exponential is never identically zero.
We require:
$$ \sum_{q} \frac{h_q}{\log q} \neq 0 $$
for all non-zero integer vectors $\vec{h}$. 

### The Missing Proof
Does $\sum \frac{h_q}{\log q} \neq 0$ hold?
This is exactly the statement that the reciprocals of prime logarithms are linearly independent over the rational numbers.
Cycle 42 implicitly assumed this was a known consequence of prime distribution or Baker's Theorem. It is not. 
Baker's Theorem proves that $\sum h_q \log q \neq 0$. It does *not* prove $\sum \frac{h_q}{\log q} \neq 0$. 

**Conclusion:** The Weyl criterion argument completely stalls at the first step. Because we lack a proof of rational independence for $1/\log q$, we cannot even prove fixed-dimensional equidistribution (Claim B), let alone the growing-dimensional result actually needed. The foundation of Cycle 42's rigidity argument is an unproven assumption equivalent to deep transcendental number theory.
