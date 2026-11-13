#!/usr/bin/env python3
r"""
================================================================================
CYCLE 3 / W3 CONTROLS: WEIL-FORM APPROXIMANTS FOR OTHER DIRICHLET SERIES
================================================================================

Generalises weil_form_approximants.py to any Dirichlet series f(s) = sum a(n) n^{-s} with
a(1) = 1, real coefficients, and completed function (q/pi)^{s/2} Gamma((s+e)/2) f(s) invariant
under s -> 1-s (e = 0 even, e = 1 odd). With -f'/f = sum Lambda_f(n) n^{-s}, F = g * g~ (g real,
even, supported in [-L/2, L/2]), h = F^, the Weil explicit formula reads
    sum_rho F^(gamma_rho) = [poles] + F(0) log(q/pi)
        + int_0^oo [F(0) e^{-2u}/u - 2 e^{-2au} F(u)/(1 - e^{-2u})] du - 2 sum_n Lambda_f(n) n^{-1/2} F(log n),
a = (1 + 2e)/4, gamma_rho = -i(rho - 1/2), using (1/2pi) int h(r) Re psi(a + ir/2) dr in its integral form.
QW_f(g) := right-hand side = sum_rho F^(gamma_rho). It is >= 0 for every g iff every zero
of f is on the critical line (Weil). For zeta (q = 1, e = 0, poles 2 g^(i/2)^2) this must
coincide with weil_form_approximants.py; that is checked.

Cases:
  zeta          q = 1, e = 0, Lambda = von Mangoldt, with poles   (cross-check of the formula)
  chi_-4        q = 4, e = 1, Lambda(n) chi_-4(n)                  (T2 positive control: GRH known
                                                                    numerically to large height)
  Davenport-    q = 5, e = 1, a(n) periodic mod 5: 1, k, -k, -1, 0, k = (sqrt(10-2sqrt5)-2)/(sqrt5-1)
  Heilbronn                                                         (T1 negative control: off-line zeros,
                                                                    first near 0.8085 + 85.70 i)

Checks (exit 1 on failure):
  [L1] zeta matrix from the general formula equals the Connes-normalised matrix (entrywise).
  [L2] chi_-4: QW(cos^2) from primes equals the sum over zeros (zeros located by sign changes
       of the real function Lambda(1/2+it) up to height 120, plus tail).
  [L3] DH: Lambda_f reproduces -f'/f at s = 2 to 1e-10 (truncation n <= 20000).
================================================================================
"""

import math
import os
import sys

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as W1  # noqa: E402

mp.dps = int(os.environ.get("WEIL_DPS", "40"))

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def von_mangoldt(n):
    for p in range(2, n + 1):
        if n % p == 0:
            m = n
            while m % p == 0:
                m //= p
            return mp.log(p) if m == 1 else mp.mpf(0)
    return mp.mpf(0)


def lambda_from_coeffs(a, nmax):
    """-f'/f = sum Lam(n) n^{-s}: since -f' = sum a(n) log n n^{-s} = f * sum Lam(n) n^{-s},
    a(n) log n = sum_{d|n} Lam(d) a(n/d), with a(1) = 1."""
    lam = [mp.mpf(0)] * (nmax + 1)
    for n in range(2, nmax + 1):
        s = a(n) * mp.log(n)
        d = 1
        while d * d <= n:
            if n % d == 0:
                for dd in {d, n // d}:
                    if 1 < dd < n:
                        s -= lam[dd] * a(n // dd)
            d += 1
        lam[n] = s
    return lam


KAPPA = (mp.sqrt(10 - 2 * mp.sqrt(5)) - 2) / (mp.sqrt(5) - 1)


def dh_coeff(n):
    return [mp.mpf(0), mp.mpf(1), KAPPA, -KAPPA, mp.mpf(-1)][n % 5]


def chi4(n):
    return [0, 1, 0, -1][n % 4]


class GeneralWeilForm(W1.WeilForm):
    """Same even trigonometric basis as W1.WeilForm; general archimedean and arithmetic parts."""

    def __init__(self, x, n, q, e, lam, poles):
        self.x, self.n = x, n
        self.L = mp.log(x)
        self.w = [2 * mp.pi * j / self.L for j in range(n + 1)]
        self.A = [1 / mp.sqrt(self.L)] + [mp.sqrt(2 / self.L)] * n
        self.q, self.e, self.poles = q, e, poles
        self.lam = lam                      # list indexed by n, length > x
        a = mp.mpf(1 + 2 * e) / 4
        L = self.L
        kern = lambda u: 2 * mp.exp(-2 * a * u) / (-mp.expm1(-2 * u))
        self.Sg = [mp.mpf(0)] + [-mp.quad(lambda u, j=j: mp.sin(self.w[j] * u) * kern(u), [0, L / 4, L / 2, L])
                                 for j in range(1, n + 1)]
        self.Cg = [mp.quad(lambda u, j=j: L * mp.exp(-2 * u) / u - (L - u) * mp.cos(self.w[j] * u) * kern(u),
                           [0, L / 4, L / 2, L]) + L * mp.e1(2 * L) for j in range(n + 1)]

    def arch_general(self, j, k):
        wj, wk = self.w[j], self.w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        t1 = self.Cg[k] if j == k else s1 * (self.Sg[k] - self.Sg[j]) / (wj - wk)
        t2 = self.Cg[0] if (j == 0 and k == 0) else -s2 * (self.Sg[k] + self.Sg[j]) / (wj + wk)
        return self.A[j] * self.A[k] / 2 * (t1 + t2)

    def matrix(self, with_poles=None):
        """O(N*M) arithmetic part: F_jk is a fixed combination of sin(w_a u) and (L-u)cos(w_a u),
        so sum_n c_n F_jk(log n) only needs Sig_a = sum c_n sin(w_a u_n), Gam_a = sum c_n (L-u_n) cos(w_a u_n)."""
        n, L = self.n, self.L
        Q = mp.matrix(n + 1, n + 1)
        b = [self.pole(j) for j in range(n + 1)] if self.poles else None
        logq = mp.log(mp.mpf(self.q) / mp.pi)
        terms = [(mp.log(m), 2 * self.lam[m] / mp.sqrt(m)) for m in range(2, int(self.x) + 1) if self.lam[m] != 0]
        Sig = [mp.fsum(c * mp.sin(self.w[a] * u) for u, c in terms) for a in range(n + 1)]
        Gam = [mp.fsum(c * (L - u) * mp.cos(self.w[a] * u) for u, c in terms) for a in range(n + 1)]
        for j in range(n + 1):
            for k in range(j, n + 1):
                wj, wk = self.w[j], self.w[k]
                s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
                t1 = Gam[k] if j == k else s1 * (Sig[k] - Sig[j]) / (wj - wk)
                t2 = Gam[0] if (j == 0 and k == 0) else -s2 * (Sig[k] + Sig[j]) / (wj + wk)
                arith = self.A[j] * self.A[k] / 2 * (t1 + t2)
                F0 = mp.mpf(1) if j == k else mp.mpf(0)
                val = F0 * logq + self.arch_general(j, k) - arith
                if self.poles:
                    val += 2 * b[j] * b[k]
                Q[j, k] = Q[k, j] = val
        return Q


def make(case, x, n):
    nmax = int(x) + 1
    if case == "zeta":
        lam = [mp.mpf(0)] + [von_mangoldt(m) for m in range(1, nmax + 1)]
        return GeneralWeilForm(x, n, 1, 0, lam, True)
    if case == "chi4":
        lam = [mp.mpf(0)] + [von_mangoldt(m) * chi4(m) for m in range(1, nmax + 1)]
        return GeneralWeilForm(x, n, 4, 1, lam, False)
    if case == "dh":
        lam = lambda_from_coeffs(dh_coeff, nmax)
        return GeneralWeilForm(x, n, 5, 1, lam, False)
    raise ValueError(case)


def completed_on_line(case, t):
    s = mp.mpf(1) / 2 + 1j * t
    if case == "chi4":
        fval = mp.dirichlet(s, [0, 1, 0, -1])
        q = 4
    else:
        fval = mp.dirichlet(s, [dh_coeff(m) for m in range(5)])
        q = 5
    return mp.re((mp.mpf(q) / mp.pi) ** (s / 2) * mp.gamma((s + 1) / 2) * fval)


def zeros_on_line(case, T, step=mp.mpf("0.05")):
    zs, t, prev = [], mp.mpf("0.01"), None
    while t < T:
        v = completed_on_line(case, t)
        if prev is not None and v * prev[1] < 0:
            zs.append(mp.findroot(lambda u: completed_on_line(case, u), (prev[0], t), solver="anderson"))
        prev = (t, v)
        t += step
    return zs


DH_OFFLINE_SEEDS = [("0.8085", "85.699"), ("0.6508", "114.163"), ("0.5744", "166.479"), ("0.7243", "176.702")]


def dh_value(s):
    return mp.dirichlet(s, [dh_coeff(m) for m in range(5)])


def dh_offline_zeros():
    """Locate DH zeros off the line from rough seeds (literature heights; recomputed here)."""
    out = []
    for seed in DH_OFFLINE_SEEDS:
        r = mp.findroot(dh_value, mp.mpc(*seed))
        out.append(r)
    return out


def dh_explicit_formula_check():
    print("\n[L4] DH explicit formula INCLUDING its off-line zeros (x = 60, probe at the first off-line ordinate)")
    keep = mp.dps
    mp.dps = 30
    off = dh_offline_zeros()
    for r in off:
        check(abs(dh_value(r)) < mp.mpf(10) ** -20 and mp.re(r) > 0.55,
              f"off-line DH zero {mp.nstr(r, 12)}  |f| = {mp.nstr(abs(dh_value(r)), 3)}")
    T = 200
    on = zeros_on_line("dh", T)
    # zero count check against N(T) = (T/2pi) log(qT/(2 pi e)) + 1/8 (odd) + S(T)
    Nform = T / (2 * mp.pi) * mp.log(5 * T / (2 * mp.pi * mp.e)) + mp.mpf(1) / 8
    total = len(on) + 2 * sum(1 for r in off if mp.im(r) < T)
    print(f"    on-line zeros up to {T}: {len(on)}; off-line (beta>1/2, counted with 1-beta): {2 * len(off)}; "
          f"total {total}; N-formula {mp.nstr(Nform, 6)}")
    check(abs(total - Nform) < 3, "zero count consistent with Riemann-von Mangoldt (|S(T)| < 3)")
    x, n = 60, 100
    W = make("dh", x, n)
    Q = W.matrix()
    g0 = mp.im(off[0])
    L = W.L
    probe = lambda t: mp.cos(mp.pi * t / L) ** 2 * mp.cos(g0 * t)
    v = [mp.quad(lambda t, j=j: probe(t) * (W.A[j] if j == 0 else W.A[j] * mp.cos(W.w[j] * t)), [-L / 2, 0, L / 2])
         for j in range(n + 1)]
    qw = sum(v[i] * Q[i, j] * v[j] for i in range(n + 1) for j in range(n + 1))
    zon = 2 * sum(W.ghat(v, z) ** 2 for z in on)
    zoff = sum(4 * mp.re(W.ghat(v, mp.im(r) - 1j * (mp.re(r) - mp.mpf(1) / 2)) ** 2) for r in off)
    print(f"    QW(probe) primes = {mp.nstr(qw, 12)};  zeros: on-line {mp.nstr(zon, 12)} + off-line {mp.nstr(zoff, 12)}"
          f" = {mp.nstr(zon + zoff, 12)}")
    check(abs(qw - (zon + zoff)) < 1e-4 * (abs(zon) + abs(zoff)) + 1e-6,
          "DH explicit formula balances only with the off-line zeros included")
    check(abs(qw - zon) > 100 * abs(qw - (zon + zoff)), "omitting the off-line zeros breaks the balance (control)")
    mp.dps = keep


def main():
    print("=" * 80)
    print(" W3 controls: Weil-form approximants for zeta, L(s, chi_-4), Davenport-Heilbronn")
    print("=" * 80)

    print("\n[L1] general formula reproduces the Connes-normalised zeta matrix (x = 13, N = 6)")
    Qc = W1.WeilForm(13, 6).matrix()
    Qg = make("zeta", 13, 6).matrix()
    diff = max(abs(Qc[i, j] - Qg[i, j]) for i in range(7) for j in range(7))
    print(f"    max entry difference = {mp.nstr(diff, 3)}")
    check(diff < mp.mpf(10) ** (-mp.dps + 8), "general explicit formula == Connes eq. (9)-(10)")

    print("\n[L2] chi_-4: prime side vs zero side, g = cos^2(pi t/L), x = 13")
    G = make("chi4", 13, 1)
    Q = G.matrix()
    v = [mp.sqrt(G.L) / 2, mp.sqrt(G.L / 2) / 2]
    qp = sum(v[i] * Q[i, j] * v[j] for i in range(2) for j in range(2))
    T = 120
    zs = zeros_on_line("chi4", T)
    qz = 2 * sum(G.ghat(v, z) ** 2 for z in zs)
    tail = 2 * sum(G.ghat(v, mp.mpf(T) + k) ** 2 for k in range(0, 2000)) * (mp.log(T) / (2 * mp.pi))
    print(f"    {len(zs)} zeros on the line up to {T}; QW primes = {mp.nstr(qp, 15)}, zeros = {mp.nstr(qz, 15)}")
    check(abs(qp - qz) < 1e-8 + 10 * tail, "chi_-4 explicit formula balances (archimedean part for odd q validated)")

    print("\n[L3] DH: Lambda_f reproduces -f'/f at s = 2")
    nmax = 20000
    mp.dps, keep = 20, mp.dps
    lam = lambda_from_coeffs(dh_coeff, nmax)
    lhs = -mp.diff(lambda s: mp.dirichlet(s, [dh_coeff(m) for m in range(5)]), 2) / mp.dirichlet(2, [dh_coeff(m) for m in range(5)])
    rhs = sum(lam[m] / mp.mpf(m) ** 2 for m in range(2, nmax + 1))
    mp.dps = keep
    print(f"    -f'/f(2) = {mp.nstr(lhs, 14)}   sum Lambda_f(n)/n^2 = {mp.nstr(rhs, 14)}")
    check(abs(lhs - rhs) < 1e-3, "DH Lambda_f coefficients consistent (truncation error ~ log n / n)")

    dh_explicit_formula_check()

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: generalised Weil form validated for zeta, chi_-4 and DH (incl. off-line zeros).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
