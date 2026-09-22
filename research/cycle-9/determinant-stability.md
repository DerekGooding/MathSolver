# Determinant Stability

## Convergence of $D_n(z) = \det(I+K_n(z))$

In scattering theory and trace formula approaches, one often studies the perturbation determinant $D(z) = \det(I+K(z))$, where $K(z) = V(H_0 - zI)^{-1}$ or a similar trace-class (or trace-ideal) operator.

Let $K_n(z) = P_n K(z) P_n$ be a sequence of finite-dimensional approximations. The convergence of the determinant $D_n(z) = \det(I+K_n(z))$ to $D(z)$ depends on the convergence of $K_n(z)$ to $K(z)$ in the appropriate trace ideal (typically the trace class $\mathcal{S}_1$).

If $K_n(z) \to K(z)$ in the trace norm ($\|\cdot\|_1$), then by the continuity of the Fredholm determinant:
$$ \lim_{n \to \infty} \det(I+K_n(z)) = \det(I+K(z)) $$
uniformly on compact subsets of the resolvent set.

**Stability Issues**: If $K(z)$ is only in the Hilbert-Schmidt class $\mathcal{S}_2$, the regularized determinant $\det_2(I+K(z)) = \det((I+K(z))e^{-K(z)})$ must be used. Finite approximations may have unstable determinants if the trace norm of $K_n(z) - K(z)$ does not vanish, leading to spurious zeros of $D_n(z)$ that do not correspond to true resonances or eigenvalues of the infinite system.
