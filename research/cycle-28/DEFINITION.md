# DEFINITION.md: The de Bruijn-Newman Framework

## 1. The Kernel Function Phi

Define:

    Phi(u) = sum_{n=1}^{inf} (2 pi^2 n^4 e^{9u/2} - 3 pi n^2 e^{5u/2}) exp(-pi n^2 e^{2u})

This function is even: Phi(-u) = Phi(u). It decays faster than any Gaussian:
Phi(u) = O(exp(-pi e^{2u}/2)) as u -> +inf. It is real and positive for all real u,
and it is the Mellin-type kernel underlying the Riemann xi function.

The Riemann xi function satisfies:

    xi(s) = xi(s) = (1/2) s(s-1) pi^{-s/2} Gamma(s/2) zeta(s)

and on the critical line s = 1/2 + iz:

    Xi(z) := xi(1/2 + iz) = (1/2) integral_{-inf}^{inf} Phi(u) e^{izu} du

So Xi is (essentially) the Fourier transform of Phi. The zeros of Xi on the real z-axis
correspond exactly to nontrivial zeros of zeta on the critical line Re(s) = 1/2.
Complex zeros of Xi correspond to nontrivial zeros of zeta off the critical line.

RH is equivalent to: all zeros of Xi are real.

---

## 2. The Heat-Flow Family H_t

**Definition (de Bruijn 1950):** For t in R, define:

    H_t(z) = integral_{-inf}^{inf} e^{t u^2} Phi(u) e^{izu} du

**Key properties:**
- H_0 = 2 * Xi (essentially). So H_0 has only real zeros iff RH.
- H_t is an entire function of z for all real t.
- H_t is a real function: H_t(z) in R whenever z in R.
- H_t is even: H_t(-z) = H_t(z).
- The zeros of H_t are symmetric about the real and imaginary axes.

**Heat flow interpretation:** Define w(u, t) = e^{t u^2} Phi(u). Then:
H_t(z) = integral w(u,t) e^{izu} du = Fourier transform of w.
The operation t -> t + dt multiplies w by e^{dt * u^2}, which corresponds to a
backward heat equation: w_t = -w_{uu} (in the Fourier domain, this moves zeros
in a specific direction).

**Alternative characterization:** H_t solves a differential equation in t and z:
    dH_t/dt = (d^2 H_t / dz^2)
(this is the forward heat equation in z, or a specific deformation of the zero set).

---

## 3. Zero Evolution Under the Heat Flow

When H_t has only real zeros z_k(t), the zeros evolve by:

    dz_k/dt = -2 sum_{j != k} 1/(z_k - z_j)^2   [REPULSION]

Wait -- the correct formula has a minus sign pattern that needs care. In the context
where H_t is real-rooted, the zeros repel each other as t increases. More precisely:

    dz_k/dt = -sum_{j != k} 2/(z_k(t) - z_j(t))

The sum runs over all other zeros. If zeros are real, the evolution keeps them real.
If a pair of real zeros approaches and collides, they can become complex -- and would
then correspond to an off-line zero of the zeta function at the real-rootedness threshold.

**Key insight from de Bruijn:** As t increases from 0 to +inf, H_t becomes "more real-rooted"
in the sense that any complex zeros migrate toward the real axis and eventually become real.
As t decreases, complex zeros emerge from the real axis.

---

## 4. The de Bruijn-Newman Constant Lambda

**Definition (de Bruijn 1950, formalized by Newman 1976):**

    Lambda = inf { t in R : H_t has only real zeros }

**Theorem (de Bruijn 1950):** Lambda <= 1/2. Proof: for t >= 1/2, the function H_t
is in the Laguerre-Polya class (entire functions approximated uniformly on compact sets
by polynomials with only real zeros). De Bruijn established this via the estimate on
e^{(1/2) u^2} Phi(u): this product is itself in L^2 and has the requisite
infinite-differentiability and decay, enabling approximation by LP functions.

**Newman's Conjecture (1976):** Lambda >= 0. Newman conjectured this based on the belief
that the heat flow cannot "create" real-rootedness -- if H_0 = Xi were not real-rooted
(i.e., RH fails), then H_t for t < 0 would also fail to be real-rooted. More precisely,
Newman's conjecture says that the "simplest" situation -- where the heat flow does not
help at all -- should hold, meaning Ξ is at the cusp of real-rootedness, not inside.

**Theorem (Rodgers-Tao 2020):** Lambda >= 0. See RODGERS_TAO.md for the mechanism.

---

## 5. The Exact Logical Structure

    RH  <=>  all zeros of H_0 = Xi are real
         <=>  Lambda <= 0
         <=>  Lambda = 0   (since Lambda >= 0 by Rodgers-Tao)

Therefore: **RH <=> Lambda = 0.**

More precisely:

- If Lambda = 0: H_0 = Xi is real-rooted => all zeros of zeta on Re(s) = 1/2 => RH.
- If Lambda > 0: H_0 = Xi has complex zeros => zeta has zeros off Re(s) = 1/2 => RH false.

**No ambiguity:** Lambda is a single real number, and RH is equivalent to Lambda equaling
the specific value 0. The current unconditional knowledge is Lambda in [0, 1/2].

---

## 6. What Lambda Does NOT Depend On

Lambda is a specific real constant determined by the function Phi (and hence by zeta).
It does NOT depend on:
- The choice of test function.
- The choice of zero indexing.
- Any arbitrary choice.

Lambda is a canonical invariant of zeta(s).

---

## 7. The Laguerre-Polya Class Connection

An entire function f is in the Laguerre-Polya class (LP) if it can be written as:

    f(z) = c * z^m * e^{az^2 + bz} * prod_k (1 - z/z_k) e^{z/z_k}

with all z_k real, c, b, z_k in R, a <= 0, m a non-negative integer.

Functions in LP are exactly the limits of polynomials with only real zeros.
The condition "H_t in LP" is equivalent to "H_t has only real zeros" for our function H_t.

De Bruijn's result: t >= 1/2 implies H_t in LP.
Lambda = inf{t : H_t in LP}.
RH <=> H_0 in LP <=> Lambda <= 0 <=> Lambda = 0.
