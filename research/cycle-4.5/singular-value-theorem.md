# Singular Value Theorem and Prime Perturbation Audit

## 1. The Claimed Condition
In Cycle 4, it was claimed that RH is equivalent to $\sigma_{\min}(\tilde{G}_{N,P})$ decaying "strictly slower" than the prime truncation error. We must formalize this and audit its truth.

Let $G_N$ be the exact Nyman-Beurling Gram matrix of dimension $N$. It is a known unconditional fact that its smallest eigenvalue (singular value) $\sigma_{\min}(G_N)$ decays exponentially as $N \to \infty$ (e.g., $\approx e^{-c N}$). This extreme ill-conditioning is a fundamental property of the Báez-Duarte basis.

The prime-truncated matrix is $\tilde{G}_{N,P} = G_N + \Delta_{N,P}$, where $\Delta_{N,P}$ is the perturbation from the omitted prime powers $p > P$.

## 2. The Perturbation Norm
Under RH, the prime error sum decays as $O(P^{-1/2+\epsilon})$.
Thus, for the diagonal entries and overall spectral norm, $\| \Delta_{N,P} \| = O(P^{-1/2+\epsilon})$.
If we set $P = N$ (as suggested in Cycle 4 to link the cutoff to the dimension), the perturbation norm is $O(N^{-1/2+\epsilon})$.

## 3. The Condition Number Trap
Comparing the two scales:
- True smallest singular value: $\sigma_{\min}(G_N) \sim e^{-c N}$
- Perturbation norm: $\| \Delta_{N,N} \| \sim N^{-1/2+\epsilon}$

For any sufficiently large $N$, the perturbation is exponentially LARGER than the smallest singular value!
$$ \| \Delta_{N,N} \| \gg \sigma_{\min}(G_N) $$

Because the matrix is Hermitian, Weyl's inequality guarantees $|\sigma_{\min}(\tilde{G}_{N,N}) - \sigma_{\min}(G_N)| \le \| \Delta_{N,N} \|$. 
Since the perturbation is exponentially larger than the true value, the smallest eigenvalue of the truncated matrix $\tilde{G}_{N,N}$ is entirely dictated by the truncation noise, not by the underlying Nyman-Beurling spectrum. 
Inverting $\tilde{G}_{N,N}$ to approximate the projection distance $d_N^2 = 1 - c_N^T \tilde{G}_{N,N}^{-1} c_N$ will produce complete garbage. The perturbation destroys the inverse.

## 4. Conclusion: FALSE Implication
The statement that one can bound the Nyman-Beurling distance $d_N^2$ by studying the smallest singular value of the prime-truncated matrix $\tilde{G}_{N,N}$ is **FALSE**.
This is a classic finite-dimensional numerical conditioning trap. A theoretically exact matrix identity ($W_N = G_N$) does not imply that their natural truncations are spectrally close. Because $G_N$ is exponentially ill-conditioned, an algebraically small polynomial truncation error in the primes completely destroys the Nyman-Beurling projection properties. 
