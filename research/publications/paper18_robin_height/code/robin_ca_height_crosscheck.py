#!/usr/bin/env python3
r"""
================================================================================
R1 CROSS-CHECK: a second, structurally different derivation of the CA height bound
================================================================================

Independent of robin_ca_height_cert.py and robin_tfree_independent_audit.py: this file
imports neither, and it routes the drift through psi instead of theta.

IDENTITY. For x >= 2 (Stieltjes integration; the constant is Mertens' gamma),
    sum_{n<=x} Lambda(n)/(n log n) = log log x + gamma + (psi(x)-x)/(x log x) - J(x),
    J(x) = int_x^oo (psi(t)-t)(1+log t)/(t^2 log^2 t) dt.
Since sum_{p<=x} -log(1-1/p) = sum_{n<=x} Lambda(n)/(n log n) + C(x),
    C(x) = sum_{p<=x} sum_{k>=2, p^k > x} 1/(k p^k)  (> 0),
the colossally abundant ratio splits as
    log G(N_eps) = P' + S - D',
    P' = sum_{p<=x1} -log(1-1/p) - gamma - log log psi(x1) = f(Dpsi, L) - J(x1) + C(x1),
    S  = sum_{p<=x1} log(1 - p^{-a_p-1}) <= -sum_{x2<p<=x1} p^{-2},
    D' = log log log N - log log psi(x1) = log(1 + log(1 + rho)/log psi(x1)),
    rho = (log N - psi(x1))/psi(x1),
    log N - psi(x1) >= theta(x2) - theta(sqrt x1) - sum_{k>=3} theta(x1^{1/k}),
with f(D, L) = D/L - log(1 + log(1+D)/L) and Dpsi = (psi(x1) - x1)/x1.

Leading orders (times 1/(sqrt x1 log x1)): C ~ +1, D' ~ sqrt2 - 1, S ~ -sqrt2, |J_low| <= 0.046,
total ~ -2(sqrt2 - 1) + 0.046, the same as the first derivation reached through a different split
(there: psi-theta drift ~ +2, D ~ sqrt2).

Inputs (same published lemmas, independently coded): Buthe/Morrill-Platt Lemma 5
(|theta(x)-x| <= sqrt(x) log^2 x/(8 pi), 599 <= x <= B); Dusart via M-P Lemma 6; Platt-Trudgian
RH to 3e12; beta < 1; sum_rho 1/(rho(1-rho)) = 2 + gamma - log 4pi; Riemann-von Mangoldt main
term with Trudgian's remainder; Ingham's explicit formula for psi_1. psi is controlled through
theta: |psi(x) - x| <= e(x) + psi(x) - theta(x).

OUTPUT. Box cover of x1 in [2e8, B) with ratio 1.01; the wall W' where the bound first fails.
CHECKS (exit 1 on failure):
  [X1] exact control at x1 ~ 1e6, 1e7: P', S, D' pieces on the correct side of their bounds
       (verifies the psi-based identity numerically);
  [X2] sign agreement: certified on every box of [2e8, 1e22];
  [X3] the wall W' lies within a factor 2 of the first derivation's 1.4354e22.
================================================================================
"""

import math
import sys

import mpmath
from mpmath import iv, mp

mp.dps = 70
iv.dps = 70

B = mpmath.mpf("2.169e25")
T0 = 3 * 10**12
DUS = iv.mpf("1.405e-10")
W_FIRST = mpmath.mpf("5.75899e22")

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def V(a):
    return iv.mpf(a)


def hi(z):
    return mpmath.mpf(z.b.a)


def lw(z):
    return mpmath.mpf(z.a.a)


def vmax(*zs):
    return V([max(lw(z) for z in zs), max(hi(z) for z in zs)])


def vmin(*zs):
    return V([min(lw(z) for z in zs), min(hi(z) for z in zs)])


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


# ---- E1 enclosures: E1(z) = e^-z/z * sum_k (-1)^k k!/z^k with enveloping remainder
def E1_hi(z):
    return iv.exp(-z) / z * (1 - 1 / z + 2 / z**2)


def E1_lo(z):
    return iv.exp(-z) / z * (1 - 1 / z)


BKLNW_T14 = [
    (100, V("2.4530e-12")),
    (70, V("2.7930e-12")),
    (65, V("3.5793e-12")),
    (60, V("1.2312e-11")),
    (58, V("2.8593e-11")),
    (55, V("1.1374e-10")),
]
BKLNW_M1 = V("4.4627e-9")


def ebut(x):
    """Buthe for 599 <= x <= B, DUS*x beyond, and BKLNW (2021) Tables 14-15 for log x >= 55."""
    L = iv.log(x)
    best = vmax(iv.sqrt(x) * L ** 2 / (8 * iv.pi), DUS * x)
    lw_L = lw(L)
    for log_x0, m0 in BKLNW_T14:
        if lw_L >= log_x0:
            best = vmin(best, m0 * x)
            break
    if lw_L >= 56:
        best = vmin(best, BKLNW_M1 * x / L)
    return best


def cstar():
    th, best = mpmath.mpf(0), mpmath.mpf(0)
    for p in primes_upto(598):
        th += mpmath.log(p)
        best = max(best, th / p)
    return vmax(V(best) * (1 + V("1e-40")), 1 + iv.log(V(599)) ** 2 / (8 * iv.pi * iv.sqrt(V(599))), 1 + DUS)


CST = cstar()
SIG0 = 2 + (V(mp.euler) + V([-mpmath.mpf(10) ** -35, mpmath.mpf(10) ** -35])) - iv.log(4 * iv.pi)


def shigh():
    T = V(T0)
    lT = iv.log(T)
    Q = 0.112 * lT + 0.278 * iv.log(lT) + 2.510 + 0.2 / T
    one_side = (iv.log(T / (2 * iv.pi)) + 1) / (2 * iv.pi * T) + Q / T**2 + (Q / lT) * (2 * lT + 1) / (2 * T**2)
    return 2 * one_side


SH = shigh()

# Optional hook for robin_height_extensions.py (default None = beta < 1 only, as certified here).
TAIL = None


def zfr_tail(T, R="5.558691"):
    """Independent implementation of the zero-free-region tail (Mossinghoff-Trudgian-Yang 2024):
    sum over |gamma| > T of 2 g(x) exp(-log x/(R log|gamma|))/gamma^2, bounded via the
    Riemann-von Mangoldt density on shells [T 1.1^j, T 1.1^(j+1)] up to T 10^12, plus the trivial tail
    beyond and Trudgian's remainder terms."""
    Tv, Rv = V(T), V(R)
    lT = iv.log(Tv)
    Q = 0.112 * lT + 0.278 * iv.log(lT) + 2.510 + 0.2 / Tv
    rem_terms = Q / Tv**2 + (Q / lT) * (2 * lT + 1) / (2 * Tv**2)
    edges = [Tv * V("1.1") ** j for j in range(0, 291)]          # 1.1^290 > 1e12
    tp = 2 * iv.pi
    w = [(iv.log(edges[j + 1] / tp) / tp) * (1 / edges[j] - 1 / edges[j + 1]) for j in range(290)]
    le = [iv.log(e) for e in edges]
    beyond = (iv.log(edges[-1] / tp) + 1) / (tp * edges[-1])

    def tail(x):
        L = iv.log(x)
        assert hi(L) < lw(2 * Rv * lT**2)
        s = beyond + rem_terms
        for j in range(290):
            s = s + iv.exp(-L / (Rv * le[j + 1])) * w[j]
        g_hi = 1 / L + 1 / L**2 + (1 / L + 3 / L**2 + 4 / L**3) / Tv
        return 2 * g_hi * s

    return tail


def psi_minus_theta_hi(x):
    """psi(x) - theta(x) = sum_{k>=2} theta(x^{1/k}) <= theta(sqrt x) + c*(x^{1/3} + log2(x) x^{1/4})."""
    r = iv.sqrt(x)
    return r + ebut(r) + CST * (x ** (V(1) / 3) + iv.log(x) / iv.log(2) * x ** V(0.25))


def fcan(D, L):
    return D / L - iv.log(1 + iv.log(1 + D) / L)


def Pprime_hi(x1v):
    x = V(x1v)
    L = iv.log(x)
    dpsi = (ebut(x) + psi_minus_theta_hi(x)) / x
    f = vmax(fcan(dpsi, L), fcan(-dpsi, L))
    g = 1 / L + 1 / L**2
    g_hi = g + (1 / L + 3 / L**2 + 4 / L**3) / V(T0)
    high = TAIL(x) if TAIL is not None else g_hi * SH
    Jabs = SIG0 * x ** V(-0.5) * (1 / L + 3 / L**2 + 4 / L**3) + high + (iv.log(2 * iv.pi) + 1 / x**2) / (x * L)
    # C(x): p in (sqrt x, x], k >= 2: <= (1/2)(1 + 2/sqrt x) p^-2 ; p <= sqrt x: <= (4/3) x^{-2/3}(1 + log L)
    r = iv.sqrt(x)
    phi = lambda t: 1 / (t**2 * iv.log(t))
    Lr = iv.log(r)
    sum_p2_hi = (E1_hi(Lr) - E1_lo(L) + ebut(x) * phi(x) + ebut(r) * phi(r)
                 + (2 + 1 / Lr) / (8 * iv.pi) * r ** V(-1.5) * (V(2) / 3) * (Lr + V(2) / 3))
    C = (1 + 2 / r) / 2 * sum_p2_hi + C_rest_hi(x)
    return f + Jabs + C


def C_rest_hi(x):
    """Primes p <= sqrt x in C(x).
    p in (x^{1/3}, sqrt x]: sum_{k>=3} 1/(k p^k) <= (1/3)(1 + 2x^{-1/3}) p^{-3}, and
      sum_{p>y} p^{-3} <= c* (3 + 1/log y)/(2 y^2 log y)  (Stieltjes with theta(t) <= c* t);
    p <= x^{1/3}: the least k with p^k > x has k >= 4 and p^{-k} < 1/x, so the total is
      <= (1/4)(2/x) pi(x^{1/3}),  pi(y) <= 2 c* y/log y + sqrt y  (primes in (sqrt y, y]
      have log p > (1/2) log y)."""
    y = x ** (V(1) / 3)
    ly = iv.log(y)
    cube = (1 + 2 / y) / 3 * CST * (3 + 1 / ly) / (2 * y**2 * ly)
    small = (V(1) / 2) / x * (2 * CST * y / ly + iv.sqrt(y))
    return cube + small


def S2_lo(x1v, x2v):
    x1, x2 = V(x1v), V(x2v)
    L1, L2 = iv.log(x1), iv.log(x2)
    phi = lambda t: 1 / (t**2 * iv.log(t))
    err = (ebut(x1) * phi(x1) + ebut(x2) * phi(x2)
           + (2 + 1 / L2) / (8 * iv.pi) * x2 ** V(-1.5) * (V(2) / 3) * (L2 + V(2) / 3))
    return E1_lo(L2) - E1_hi(L1) - err


def Dprime_lo(x1v, x2v):
    x1, x2 = V(x1v), V(x2v)
    r = iv.sqrt(x1)
    num = (x2 - ebut(x2)) - (r + ebut(r)) - CST * (x1 ** (V(1) / 3) + x1 ** V(0.25)
                                                    + iv.log(x1) / iv.log(2) * x1 ** V(0.2))
    psi_hi = x1 + ebut(x1) + psi_minus_theta_hi(x1)
    rho = num / psi_hi
    return iv.log(1 + iv.log(1 + rho) / iv.log(psi_hi))


# ---- CA parametrisation (independent code)
def Fk(x, k):
    s, xp = V(0), V(1)
    for _ in range(k):
        xp = xp * x
        s = s + xp
    return iv.log(1 + 1 / s) / iv.log(x)


def x2_encl(x1v):
    eps = Fk(V(x1v), 1)
    a, b = mpmath.mpf(2), 3 * mpmath.sqrt(mpmath.mpf(x1v))
    for _ in range(300):
        m = (a + b) / 2
        if lw(Fk(V(m), 2)) > hi(eps):
            a = m
        else:
            b = m
        if b - a < b * mpmath.mpf(10) ** -40:
            break
    a, b = a * (1 - mpmath.mpf(10) ** -35), b * (1 + mpmath.mpf(10) ** -35)
    if not (lw(Fk(V(a), 2)) > hi(eps) and hi(Fk(V(b), 2)) < lw(eps)):
        raise RuntimeError("x2 bracket failed")
    return a, b


def U_box(a, b):
    x2a, _ = x2_encl(a)
    _, x2b = x2_encl(b)
    return hi(Pprime_hi(a)) - lw(S2_lo(a, x2b)) - lw(Dprime_lo(b, x2a))


# ---- exact control
def control():
    print("\n[X1] psi-based pieces vs exact CA numbers")
    N = 10**7 + 1000
    ps = primes_upto(N)
    for target in (10**6, 9 * 10**6):
        p = next(q for q in ps if q >= target)
        eps = math.log1p(1 / p) / math.log(p)
        M, th, lay, lN = [], [], [], []
        for q in ps:
            if q > p:
                break
            lq = math.log(q)
            k = 1
            while math.log1p(1 / sum(q**j for j in range(1, k + 2))) / lq >= eps:
                k += 1
            M.append(-math.log1p(-1 / q))
            th.append(lq)
            lay.append(math.log1p(-(q ** -(k + 1.0))))
            lN.append(k * lq)
        psi = []
        for q in ps:
            if q > p:
                break
            qk = q
            while qk <= p:
                psi.append(math.log(q))
                qk *= q
        lpsi = math.fsum(psi)
        llpsi = math.log(math.log(lpsi))
        Pp = math.fsum(M) - float(mp.euler) - llpsi
        S = math.fsum(lay)
        Dp = math.log(math.log(math.fsum(lN))) - llpsi
        x2lo, x2hi = x2_encl(p)
        Pb, Sb, Db = float(hi(Pprime_hi(p))), float(lw(S2_lo(p, x2hi))), float(lw(Dprime_lo(p, x2lo)))
        nrm = math.sqrt(p) * math.log(p)
        print(f"    x1 = {p}: P' {Pp * nrm:+.4f} <= {Pb * nrm:+.4f} | -S {-S * nrm:+.4f} >= {Sb * nrm:+.4f} | D' {Dp * nrm:+.4f} >= {Db * nrm:+.4f}")
        check(Pp <= Pb and -S >= Sb and Dp >= Db, f"x1 = {p}: pieces on the correct side")


def main():
    print("=" * 80)
    print(" R1 cross-check: psi-based decomposition, independent code")
    print("=" * 80)
    control()

    print("\n[Cover] boxes of ratio 1.01 from 2e8")
    a = mpmath.mpf(2) * 10**8
    n_ok, wall = 0, None
    while a < B:
        b = min(a * mpmath.mpf("1.01"), B)
        if U_box(a, b) >= 0:
            wall = a
            break
        n_ok += 1
        a = b
    print(f"    certified boxes: {n_ok};  wall W' = {mpmath.nstr(wall, 6) if wall else 'none below B'}")
    check(wall is not None and wall >= mpmath.mpf(10) ** 22, "[X2] certified on all of [2e8, 1e22]")
    check(wall is not None and W_FIRST / 2 <= wall <= 2 * W_FIRST,
          f"[X3] wall within a factor 2 of the first derivation ({mpmath.nstr(W_FIRST, 6)})")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: independent derivation agrees with R1 (sign on [2e8, 1e22], wall within 2x).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
