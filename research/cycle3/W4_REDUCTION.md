# Cycle 3, W4: what the remaining step of the Weil-form programme requires

Status: **PROVED-INFORMAL** (the lemma is standard spectral perturbation; the reduction is
elementary). This note sharpens the "remaining steps" of Connes, arXiv:2602.04022 §6.6. It does
not claim progress on RH, and it is not checked against literature beyond that paper.

## Setting
$A_\lambda$ is the self-adjoint operator of $QW_\lambda$ on $L^2([\lambda^{-1},\lambda], du/u)$ (even part). It has
lowest eigenvalue $\epsilon(\lambda)$ with unit eigenvector $\theta_\lambda$, and next spectral point
$\lambda_2(\lambda) > \epsilon(\lambda)$. The prolate guess $k_\lambda$ (unit-normalised; §6.4 of Connes) satisfies Fact 6.4:
$\hat k_\lambda \to c\,\Xi$ uniformly on closed substrips of $|\Im z| < 1/2$. Set $\delta(\lambda) := QW_\lambda(k_\lambda)$.
This is an explicit finite expression: archimedean term plus primes $\le \lambda^2$.

## Lemma (two-sided)
For any unit vector $k$,
$$\operatorname{dist}(k,\mathbb C\theta)^2 \le \frac{QW(k) - \epsilon}{\lambda_2 - \epsilon}
\quad\text{and}\quad \epsilon \le QW(k).$$
*Proof.* Write $k = \alpha\theta + \beta w$ with $w \perp \theta$ and $|\alpha|^2 + |\beta|^2 = 1$. Then
$QW(k) = |\alpha|^2\epsilon + |\beta|^2 QW(w) \ge |\alpha|^2\epsilon + |\beta|^2\lambda_2$, so
$|\beta|^2 \le (QW(k) - \epsilon)/(\lambda_2 - \epsilon)$. □

## Reduction
To push Hurwitz through, it suffices that $\|\theta_\lambda - k_\lambda\|\cdot\sqrt{L}\,\lambda^{|\alpha|} \to 0$ (up to phase)
for each $|\alpha| < 1/2$, where $L = 2\log\lambda$. That bounds $|\hat\theta_\lambda - \hat k_\lambda|$ on $\Im z = \alpha$
for functions supported in an interval of length $L$, and it also needs simplicity of $\epsilon$
(Connes–van Suijlekom). By the lemma, this follows from

1. $\delta(\lambda) - \epsilon(\lambda) = o\big((\lambda_2 - \epsilon)\,\lambda^{-2|\alpha|}/L\big)$, and
2. $\lambda_2(\lambda) - \epsilon(\lambda)$ not too small.

Item 1 contains a **lower bound on $\epsilon(\lambda)$**: $\epsilon(\lambda) \ge \delta(\lambda) - o(\cdot)$, with $\delta(\lambda)$
double-exponentially small. So item 1 is asymptotic **Weil positivity** of $QW_\lambda$ up to an exponentially small
defect. Weil positivity for all $\lambda$ is equivalent to RH (§4.1 of Connes).

Conversely, if $\theta_\lambda$ and $k_\lambda$ are close in form norm, then $\epsilon(\lambda)$ is close to $\delta(\lambda) \approx 0$. So
the "$k_\lambda$ approximates $\theta_x$" step of §6.6, in the form needed for the argument, is equivalent to
near-positivity. The approximant route therefore does not bypass Weil positivity. It reorganises it:
- $\delta(\lambda)$ is explicit and plausibly provable;
- $\lambda_2$ is a gap estimate;
- **$\epsilon(\lambda) \ge -o(1)$ is the RH-strength input.**

This is the project's vector C8 (Weil positivity, KILLED/REDUCED), reached from a new direction. The
Davenport–Heilbronn experiment (`weil_form_dh_control.py`) tests the mechanism. For DH,
$\epsilon(\lambda)$ should turn negative once the off-line zero becomes visible. The lemma then no longer
forces the minimiser near any arithmetic-free guess, and the real-zero approximants must stop
tracking DH's zeros.

## What would be genuinely new input
A lower bound $\epsilon(\lambda) \ge -o(\cdot)$ obtained *without* the zeros, e.g. from the trace-formula
representation of $QW_\lambda$ (Connes §7.4, Sonin space). That is exactly the content of Connes–Consani's
archimedean and semilocal positivity programme. Its known case is the archimedean place alone (no primes).
The first open case is a single prime.
