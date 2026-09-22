# de Bruijn-Newman Bridges and Finite-Kernel Smoothing

## The Deformation Parameter $L$ vs $\Lambda$
In the context of the de Bruijn-Newman constant $\Lambda$, we consider the deformed entire function $H_\lambda(z)$ which satisfies a backward heat equation. The parameter $\Lambda$ represents the critical time such that for $\lambda \ge \Lambda$, all zeros are real.

When considering a finite-kernel smoothing parameter $L$, we observe that $1/L$ can act as a genuine deformation parameter analogous to $\Lambda$. The transformation maps the cutoff frequency in the finite kernel to the continuous smoothing in the Gaussian kernel of the de Bruijn-Newman flow.

## Heat-Equation and Semigroup Structure
The classical de Bruijn-Newman flow is governed by the heat operator $e^{\lambda \partial_z^2}$. In the finite-kernel approximation, this is replaced by a convolution semigroup that mimics the heat flow on a restricted frequency band. There exists an intertwining mapping $L \leftrightarrow \Lambda$ defined by the variance matching of the kernels, specifically $1/L^2 \propto \lambda$. This structural bridge reveals that taking the limit $L \to \infty$ corresponds to flowing backwards in time to $\lambda = 0$.

## Zero Collision and Repulsion
The backward heat flow is known to cause zero collisions. Under forward flow (increasing $\lambda$), complex zeros move toward the real axis (the critical line) and merge, becoming real. Under backward flow, two real zeros can merge and split into a complex conjugate pair, moving off the line. 

The exponential amplification of off-line zeros is a direct consequence of the ill-posedness of this backward heat equation. Small perturbations in the finite kernel representation at scale $1/L$ are exponentially amplified. The zero trajectories can be modeled via electrostatic repulsion (Dyson gas models) where the zeros act as interacting particles. The bridge between the finite $L$ cut-off and the continuous $\Lambda$ parameter explicitly explains this amplification: truncation at $L$ acts as a singular perturbation that immediately causes adjacent real zeros to "collide" and repel orthogonally into the complex plane.
