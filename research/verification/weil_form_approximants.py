#!/usr/bin/env python3
r"""
================================================================================
CYCLE 3 / W1: INDEPENDENT REPLICATION OF THE WEIL-FORM ZERO APPROXIMANTS
================================================================================

Source (read 2026-11-13): A. Connes, "The Riemann Hypothesis: Past, Present and a Letter
Through Time", arXiv:2602.04022, eqs. (9)-(10), the Letter (table "DIFFERENCES BETWEEN VALUES
(USING PRIMES <= 13)") and Section 6; A. Connes, W. van Suijlekom, arXiv:2511.23257, Section 4
(trigonometric truncation) and Theorem 6.1 (real zeros).

SETUP (log coordinates t = log u on R*_+, d*x = dt). For real even g supported in
[-L/2, L/2] (L = log x; the Letter uses x = 13) let F = g * g~, F(u) = int g(t) g(t-u) dt,
an even function supported in [-L, L] with F(0) = ||g||^2. Connes eq. (9)-(10):
    W_p(F)  = log p sum_{m>=1} p^{-m/2} (F(m log p) + F(-m log p)),
    W_R(F)  = (log 4pi + gamma) F(0) + int_0^oo (F(u) + F(-u) - 2 e^{-u/2} F(0)) K(u) du,
    K(u)    = e^{u/2} / (e^u - e^{-u}),
and the explicit formula  F^(i/2) + F^(-i/2) - sum_zeros F^(gamma) = sum_v W_v(F).
The Weil quadratic form (Connes Sec. 6.4: its positivity for all lambda is equivalent to RH, and
its smallest eigenvalue eps(lambda) -> 0) is the explicit formula including the poles:
    QW(g) := F^(i/2) + F^(-i/2) - sum_v W_v(F) = sum_gamma |g^(gamma)|^2      (real even g),
F^(+-i/2) = g^(i/2)^2 for real even g. Only prime powers p^m <= x enter. Its minimal eigenvector
eta (on the even subspace) has a Fourier transform eta^ whose zeros the Letter compares with the
zeta ordinates. (Dropping the pole terms gives one large negative eigenvalue whose eigenvector
does not approximate the zeros; the run of 2026-11-13 showed this, so the poles are included.)

TRUNCATION. Even orthonormal basis c_0 = L^{-1/2}, c_j(t) = (2/L)^{1/2} cos(2 pi j t/L),
j = 1..N (Connes-van Suijlekom use the full trigonometric basis; the minimal eigenvector is
even by hypothesis, so restricting to the even subspace loses nothing). Every F_jk(u), 0<=u<=L,
is an exact combination of sin(w_a u) and (L-u) cos(w_a u), w_a = 2 pi a/L, so the archimedean
part needs only 2N+1 one-dimensional integrals.

CHECKS (exit 1 on failure):
  [Q1] explicit-formula control: for g = cos^2(pi t/L) (smooth enough that g^ ~ gamma^-3),
       QW(g) computed from primes must equal sum_gamma |g^(gamma)|^2 - 2 g^(i/2)^2 computed from
       zeta zeros (first M zeros + tail bound). Fixes sign and normalisation independently.
  [Q2] the minimal eigenvalue is simple (gap printed) and the eigenvector is even (by construction);
  [Q3] eta^ has real zeros near the first K zeta ordinates (Theorem 6.1 of CvS, finite version);
  [Q4] reproduce the Letter's accuracies for the first zeros (x = 13, N = 100): our |error| must
       be within a factor 100 of the published value for k = 1..5 (rounding/truncation details may
       differ), and the agreement must degrade with k as published.
================================================================================
"""

import math
import os
import sys
import time

import mpmath
from mpmath import mp

DPS = int(os.environ.get("WEIL_DPS", "80"))
N = int(os.environ.get("WEIL_N", "100"))
XCUT = int(os.environ.get("WEIL_X", "13"))
KZEROS = int(os.environ.get("WEIL_K", "10"))
mp.dps = DPS

# Published upper bounds of |approximant - true zero| (x = 13), Letter in arXiv:2602.04022
PUBLISHED = [mpmath.mpf(s) for s in ("2.60179e-55", "4.80071e-52", "4.43756e-50", "3.89903e-47", "7.59453e-46",
                                       "1.13198e-43", "1.07245e-41", "1.2694e-40", "4.40141e-38", "4.24869e-37")]

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def prime_powers(x):
    out = []
    for p in range(2, x + 1):
        if all(p % q for q in range(2, int(p**0.5) + 1)):
            pm, m = p, 1
            while pm <= x:
                out.append((p, m))
                m += 1
                pm *= p
    return out


class WeilForm:
    def __init__(self, x, n):
        self.x, self.n = x, n
        self.L = mp.log(x)
        self.w = [2 * mp.pi * a / self.L for a in range(n + 1)]
        self.A = [1 / mp.sqrt(self.L)] + [mp.sqrt(2 / self.L)] * n
        self.pp = prime_powers(x)
        L = self.L
        K2 = lambda u: mp.exp(u / 2) / mp.sinh(u)          # 2 K(u)
        tail = -mp.log(mp.tanh(L / 2))                      # int_L^oo du / sinh u
        # S(a) = int_0^L sin(w_a u) 2K du ; C(a) = int_0^L [(L-u)cos(w_a u) - L e^{-u/2}] 2K du - L*tail
        self.S = [mp.mpf(0)] + [mp.quad(lambda u, a=a: mp.sin(self.w[a] * u) * K2(u), [0, L / 4, L / 2, L])
                                for a in range(1, n + 1)]
        self.C = [mp.quad(lambda u, a=a: ((L - u) * mp.cos(self.w[a] * u) - L * mp.exp(-u / 2)) * K2(u),
                          [0, L / 4, L / 2, L]) - L * tail for a in range(n + 1)]
        self.eg = mp.log(4 * mp.pi) + mp.euler

    def F(self, j, k, u):
        """F_jk(u) = int c_j(t) c_k(t-u) dt, 0 <= u <= L (exact)."""
        L, wj, wk = self.L, self.w[j], self.w[k]
        if j == k:
            t1 = (L - u) * mp.cos(wk * u)
        else:
            t1 = (-1) ** ((j - k) % 2) * (mp.sin(wk * u) - mp.sin(wj * u)) / (wj - wk)
        if j == 0 and k == 0:
            t2 = L - u
        else:
            t2 = -((-1) ** ((j + k) % 2)) * (mp.sin(wk * u) + mp.sin(wj * u)) / (wj + wk)
        return self.A[j] * self.A[k] / 2 * (t1 + t2)

    def arch(self, j, k):
        """int_0^oo (2 F_jk(u) - 2 e^{-u/2} F_jk(0)) K(u) du via the S, C tables."""
        wj, wk = self.w[j], self.w[k]
        s1 = (-1) ** ((j - k) % 2)
        s2 = (-1) ** ((j + k) % 2)
        if j == k:
            t1 = self.C[k]
        else:
            t1 = s1 * (self.S[k] - self.S[j]) / (wj - wk)
        if j == 0 and k == 0:
            t2 = self.C[0]
        else:
            t2 = -s2 * (self.S[k] + self.S[j]) / (wj + wk)
        return self.A[j] * self.A[k] / 2 * (t1 + t2)

    def pole(self, j):
        """c_j^(i/2) = int c_j(t) e^{t/2} dt (real)."""
        L = self.L
        if j == 0:
            return self.A[0] * 2 * mp.sinh(L / 4) * 2
        wj = self.w[j]
        # int_{-L/2}^{L/2} cos(w t) e^{t/2} dt = [e^{t/2}(cos(wt)/2 + w sin(wt))/(1/4 + w^2)]
        val = lambda t: mp.exp(t / 2) * (mp.cos(wj * t) / 2 + wj * mp.sin(wj * t)) / (mp.mpf(1) / 4 + wj**2)
        return self.A[j] * (val(L / 2) - val(-L / 2))

    def matrix(self, with_poles=True):
        n = self.n
        Q = mp.matrix(n + 1, n + 1)
        b = [self.pole(j) for j in range(n + 1)]
        for j in range(n + 1):
            for k in range(j, n + 1):
                F0 = mp.mpf(1) if j == k else mp.mpf(0)
                primes = sum(2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) * self.F(j, k, m * mp.log(p))
                             for p, m in self.pp)
                q = -(self.eg * F0 + self.arch(j, k) + primes)
                if with_poles:
                    q += 2 * b[j] * b[k]
                Q[j, k] = Q[k, j] = q
        return Q

    def ghat(self, v, z):
        """Fourier transform int g(t) e^{-izt} dt of g = sum v_j c_j (even, real)."""
        L = self.L
        tot = v[0] * self.A[0] * (2 * mp.sin(z * L / 2) / z if z != 0 else L)
        for j in range(1, self.n + 1):
            wj = self.w[j]
            tot += v[j] * self.A[j] * (mp.sin((z - wj) * L / 2) / (z - wj) + mp.sin((z + wj) * L / 2) / (z + wj))
        return tot


def explicit_formula_control():
    print("\n[Q1] Explicit-formula control (sign and normalisation), g = cos^2(pi t/L), x = 13")
    W = WeilForm(XCUT, 1)
    Q = W.matrix()
    # cos^2(pi t/L) = 1/2 + 1/2 cos(2 pi t/L) = (L^{1/2}/2) c_0 + (L/2)^{1/2}/2 c_1
    v = [mp.sqrt(W.L) / 2, mp.sqrt(W.L / 2) / 2]
    qw_primes = sum(v[i] * Q[i, j] * v[j] for i in range(2) for j in range(2))
    M = 400
    zs = sum(W.ghat(v, mp.im(mp.zetazero(k))) ** 2 for k in range(1, M + 1))
    gM = mp.im(mp.zetazero(M))
    # tail: |g^(z)| <= c/z^3 for this g; bound c from the last computed value scale (diagnostic);
    # sum_{gamma > g_M} |g^|^2 <~ c^2 * (log(g_M/2pi)/(2pi)) * g_M^-5 / 5
    c = abs(W.ghat(v, gM)) * gM**3 * 4
    tail = c**2 * mp.log(gM / (2 * mp.pi)) / (2 * mp.pi) / (5 * gM**5)
    pole = W.ghat(v, mp.mpc(0, 0.5))
    check(abs(mp.re(pole) - sum(v[j] * W.pole(j) for j in range(2))) < mp.mpf(10) ** (-DPS // 2),
          "pole vector c_j^(i/2) matches the Fourier transform at i/2")
    qw_zeros = 2 * zs                              # zeros come in +-gamma pairs; poles included in QW
    print(f"    QW via primes = {mp.nstr(qw_primes, 20)}")
    print(f"    QW via zeros  = {mp.nstr(qw_zeros, 20)}  (first {M} zeros, tail <~ {mp.nstr(2 * tail, 3)})")
    check(abs(qw_primes - qw_zeros) < 1e-6 + 4 * tail, "prime side and zero side agree (sign/normalisation fixed)")


def main():
    print("=" * 80)
    print(f" W1: Weil-form approximants, x = {XCUT}, N = {N}, dps = {DPS}")
    print("=" * 80)
    explicit_formula_control()

    t0 = time.time()
    W = WeilForm(XCUT, N)
    Q = W.matrix()
    print(f"\n  matrix built in {time.time() - t0:.1f} s")
    t0 = time.time()
    E, V = mp.eigsy(Q)
    order = sorted(range(N + 1), key=lambda i: E[i])
    lam0, lam1 = E[order[0]], E[order[1]]
    v = [V[i, order[0]] for i in range(N + 1)]
    print(f"  eigensolve in {time.time() - t0:.1f} s; lowest eigenvalues {mp.nstr(lam0, 15)}, {mp.nstr(lam1, 15)}")
    floor = mp.mpf(10) ** (-(DPS - 15))
    check(lam0 > -floor, f"[Q2] lowest eigenvalue >= 0 within working precision (Weil positivity at x = {XCUT})")
    check(lam1 - lam0 > 1000 * floor and lam1 > 10 * abs(lam0),
          f"[Q2] lowest eigenvalue simple: ratio lam1/lam0 = {mp.nstr(lam1 / lam0, 4)}, gap resolved above precision")

    print(f"\n[Q3/Q4] zeros of eta^ near the first {KZEROS} zeta ordinates")
    errs = []
    for k in range(1, KZEROS + 1):
        gk = mp.im(mp.zetazero(k))
        r = mp.findroot(lambda z: W.ghat(v, z), gk)
        err = abs(r - gk)
        errs.append(err)
        pub = PUBLISHED[k - 1] if k <= len(PUBLISHED) else None
        print(f"    k = {k:2d}: zeta {mp.nstr(gk, 20)}  eta^ zero {mp.nstr(r, 20)}  |diff| = {mp.nstr(err, 4)}"
              + (f"  (published {mp.nstr(pub, 4)})" if pub is not None else ""))
        check(abs(mp.im(r)) < mp.mpf(10) ** (-DPS // 2), f"k = {k}: zero is real")
    if XCUT == 13 and N >= 100 and DPS >= 70:
        for k in range(1, min(KZEROS, len(PUBLISHED)) + 1):
            rel = abs(errs[k - 1] / PUBLISHED[k - 1] - 1)
            check(rel < mp.mpf("1e-3"),
                  f"[Q4] k = {k}: |diff| {mp.nstr(errs[k - 1], 6)} matches published {mp.nstr(PUBLISHED[k - 1], 6)} (rel {mp.nstr(rel, 2)})")
    check(errs[-1] > errs[0], "agreement degrades with k (as published)")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: Connes' Weil-form approximants replicated (NUMERICAL evidence; Theorem 6.1 is CvS's).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
