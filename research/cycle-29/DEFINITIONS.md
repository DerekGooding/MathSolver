# DEFINITIONS.md: Exact de Bruijn-Newman Framework

## 1. The Exact Kernel Phi

Define the Riemann xi kernel:

    Phi(u) = sum_{n=1}^{inf} (2*pi^2*n^4*e^{9u} - 3*pi*n^2*e^{5u}) * exp(-pi*n^2*e^{4u})

for u in R. This is an even function: Phi(-u) = Phi(u). It satisfies:
- Phi(u) > 0 for all real u.
- Phi(u) = O(exp(-pi*e^{4u})) as u -> +inf (faster than Gaussian decay).
- Phi arises from differentiating the Jacobi theta function:
  theta_3(0, q) = sum_{n=-inf}^{inf} q^{n^2}, with q = e^{-pi*e^{4u}}.

The derivation: xi(s) = (s(s-1)/2) pi^{-s/2} Gamma(s/2) zeta(s). Setting s = 1/2 + iz:
    Xi(z) := xi(1/2 + iz) = integral_0^{inf} Phi(u) cos(zu) du.

---

## 2. The Heat-Flow Family H_t

**Exact definition:**

    H_t(z) = integral_0^{inf} e^{t*u^2} Phi(u) cos(zu) du

for t in R. (The cosine form exploits the evenness of Phi; this equals half the full
Fourier integral used in the alternative formulation.)

**Key properties:**
- H_t is entire in z for every fixed real t.
- H_t(z) in R for z in R (since Phi is real and positive).
- H_t(-z) = H_t(z) (even function in z).
- H_0(z) = Xi(z) (the Riemann xi function on the critical line).
- As t increases, H_t becomes "smoother" in the sense that its zero distribution regularizes.

**The connection to H_0:** H_0 = Xi, so the zeros of H_0 on the real z-axis correspond
to zeros of zeta on Re(s) = 1/2. Complex zeros of H_0 correspond to zeros of zeta off Re(s) = 1/2.

**Differential equation:** H_t satisfies the backward heat equation in u-space:
    d/dt H_t(z) = integral_0^{inf} u^2 e^{tu^2} Phi(u) cos(zu) du = -d^2/dz^2 H_t(z)
(This is d/dt H_t = -H_t'', i.e., forward in t is backward in the z-variable diffusion,
 or equivalently, forward in time corresponds to a heat flow that spreads zeros apart.)

---

## 3. The de Bruijn-Newman Constant Lambda

**Definition:**

    Lambda = inf { t in R : H_t has only real zeros }

**Key theorems:**
- de Bruijn (1950): Lambda <= 1/2.
- Ki-Kim-Lee (2009): Lambda < 1/2 (strict).
- Polymath 15 (~2021): Lambda <= 0.22 (approximately; see STATE_OF_THE_ART.md).
- Rodgers-Tao (2020): Lambda >= 0.
- Newman (1976): Conjectured Lambda >= 0.

**Unconditional bounds:** Lambda in [0, approximately 0.2].

---

## 4. The Exact Equivalence With RH

**Theorem:** RH <=> Lambda = 0.

**Proof of RH => Lambda <= 0:**
If RH holds, all zeros of zeta lie on Re(s) = 1/2, hence all zeros of Xi are real, hence
H_0 = Xi has only real zeros, hence Lambda <= 0 by definition.
Combined with Lambda >= 0 (Rodgers-Tao): Lambda = 0.

**Proof of Lambda <= 0 => RH:**
If Lambda <= 0, then H_0 = Xi has only real zeros (since t=0 >= Lambda means H_0 is real-rooted).
Real zeros of Xi <=> all zeros of zeta on Re(s) = 1/2 <=> RH.

**Combined:** Lambda >= 0 (Rodgers-Tao) and RH <=> Lambda <= 0.

    RH <=> Lambda <= 0 <=> Lambda = 0   (using Lambda >= 0).

**No ambiguity.** Lambda is a single real number in [0, approximately 0.2], and RH is
equivalent to this constant equaling 0.

---

## 5. The Laguerre-Polya Class

An entire function f is in the Laguerre-Polya class (LP) if it is a locally uniform limit
of real-rooted polynomials. Equivalently, f in LP iff all zeros of f are real.

For H_t: H_t in LP <=> H_t has only real zeros <=> t >= Lambda.

So H_0 in LP <=> Lambda <= 0 <=> Lambda = 0 <=> RH.

---

## 6. Connection to the Theta Function

Phi is derived from the Jacobi theta function. The key modular identity:

    theta_3(0, e^{-pi/t}) = sqrt(t) * theta_3(0, e^{-pi*t})

is the source of the Riemann xi functional equation xi(s) = xi(1-s). This integer-arithmetic
modular identity is baked into Phi and is what distinguishes the Riemann kernel from
arbitrary kernels with similar analytic properties.
