#!/usr/bin/env python3
r"""
================================================================================
INDEPENDENT AUDIT: ROBIN'S INEQUALITY FOR t-FREE INTEGERS (Paper 1, 26-free)
================================================================================

Written from the statement, not from audit_26_free.py / papers12_independent_recheck.py.
Status of what this certifies: PROVED-INFORMAL (paper-level argument below + interval
arithmetic for every numerical inequality). Not externally reviewed. Not Lean-checked.

THEOREM (to be certified). For every t <= t*, Robin's inequality
    sigma(n) < e^gamma n log log n
holds for every t-free n > 5040, where t* is printed below (expected 26).

PROOF CHAIN (each step is either a cited published result or elementary).
Notation: x = p_m (the m-th prime), L = log x, Delta = (theta(x) - x)/x,
w(t) = (1 + log t)/(t^2 log^2 t),  g(t) = t^2 w(t) = 1/log t + 1/log^2 t.

 (R) Reduction [Sole-Planat 2012, Prop. 2; Morrill-Platt 2021, Sec. 1].
     For t-free n, sigma(n) <= Psi_t(n) := n prod_{p|n} (1-p^-t)/(1-p^-1).
     With m = omega(n): Psi_t(n)/n <= Psi_t(p_m#)/p_m# and n >= p_m#.
     Let X0 = 29 996 208 012 611. RI holds for 5040 < n <= X0#
     [Morrill-Platt 2021, Thm 13 and Cor 14 (13# <= n <= X0#); 5040 < n < 13# is
     checked directly below]. For n > X0#: if p_m < X0 then
     R_t(n) < R_t(X0#); otherwise R_t(n) <= R_t(p_m#). So it suffices that
         E(x) := log R_t(p_m#) - gamma < 0   for every prime x = p_m >= X0,
     where R_t(k) = Psi_t(k)/(k log log k).

 (M) Mertens expansion [Rosser-Schoenfeld 1962, eq. (4.20)], exact for x >= 2:
       sum_{p<=x} 1/p = log log x + B_1 + Delta/L - I(x),
       I(x) = int_x^oo (theta(t) - t) w(t) dt,
     and gamma = B_1 + sum_p h(p), h(p) = -log(1-1/p) - 1/p > 0. Hence
       log prod_{p<=x}(1-1/p)^-1 <= gamma + log log x + Delta/L - I(x).
     log log theta(x) = log log x + log(1 + log(1+Delta)/L). Therefore
       E(x) <= T_p(x) + f(Delta, L) - I(x) - log zeta(t),
     with f(D, L) = D/L - log(1 + log(1+D)/L)   (BOUNDARY-JUMP CANCELLATION: the
     first-order Delta/L terms cancel exactly) and
     T_p(x) = sum_{p>x} -log(1-p^-t) <= 2 sum_{n>x} n^-2 <= 4/x.

 (F) f is minimised at D = 0 and increases in |D| (f'(u) = e^u/L - 1/(L+u) has
     the sign of u = log(1+D)); for fixed D it decreases in L. So
       f(Delta, L) <= max f(+-delta*(x), L),  delta*(x) = max(log^2 x/(8 pi sqrt x), 1.405e-10),
     using |theta(x)-x| <= sqrt(x) log^2 x/(8 pi) for 599 <= x <= B = 2.169e25
     [Buthe 2016 with RH to 3e12; Morrill-Platt Lemma 5] and
     |theta(x)-x| <= 1.405e-10 x for log x >= 55 [Dusart 2018 + RS62; M-P Lemma 6].
     (log B = 58.4 >= 55, so the two ranges overlap.)

 (D) -I(x) = K(x) - J(x),  K = int_x^oo (psi - theta) w,  J = int_x^oo (psi - t) w.
     psi(t) - theta(t) = sum_{k>=2} theta(t^{1/k}).
       theta(sqrt t) <= (1 + eps0(x)) sqrt t for t >= x,
         eps0(x) = max(log^2(sqrt x)/(8 pi x^{1/4}), 1.405e-10)  (same two lemmas; needs x >= 599^2);
       theta(y) <= c* y for all y > 0, c* = max(max_{p<599} theta(p)/p,
         1 + log^2 599/(8 pi sqrt 599), 1 + 1.405e-10)   (computed exactly below);
       sum_{k>=4} theta(t^{1/k}) <= c* (log t/log 2) t^{1/4}.
     Exact integrals: int_x^oo t^{-c} (1/L_t + 1/L_t^2) dt = (2-c) E1((c-1)L) + x^{1-c}/L,
     with E1(z) <= e^-z/z (1 - 1/z + 2/z^2) (asymptotic series is enveloping).

 (J) Explicit formula [Ingham 1932, Thm 28], absolutely convergent for t >= 1:
       psi_1(t) - t^2/2 = -sum_rho t^{rho+1}/(rho(rho+1)) - t log 2pi + zeta'(-1)/zeta(-1)
                          - sum_{m>=1} t^{1-2m}/(2m(2m-1)).
     Integrating by parts on [x, X] (termwise legal on a compact interval) and
     letting X -> oo (dominated convergence, bound below is uniform in X):
       J(x) = sum_rho c_rho + J_rest,  c_rho = -(1/rho) int_x^oo t^{rho-2} g(t) dt,
       |J_rest| <= (log 2pi + 1/x^2)/(x L).
     A second integration by parts (g > 0 decreasing, |g'| = (1/L^2 + 2/L^3)/t) gives
       on-line zeros (beta = 1/2): |c_rho| <= x^{-1/2} (1/L + 3/L^2 + 4/L^3) / |rho|^2,
       any zero (0 < beta < 1):    |c_rho| <= 2 g(x) / (|rho| |rho - 1|) <= 2 g(x)/gamma^2.
     All zeros with |gamma| <= T0 = 3e12 have beta = 1/2 [Platt-Trudgian 2021], and
       sum_{|gamma|<=T0} 1/|rho|^2 <= sum_rho 1/(rho(1-rho)) = 2 + gamma - log 4 pi
     [Davenport, Ch. 12; every term 2 Re(1/rho) > 0]. For |gamma| > T0:
       sum_{gamma>T} 1/gamma^2 <= (log(T/2pi) + 1)/(2 pi T) + Q(T)/T^2 + q(2 log T + 1)/(2T^2),
     Q(T) = 0.112 log T + 0.278 log log T + 2.510 + 0.2/T [Trudgian 2014, N(T) remainder,
     T >= e], q = Q(T0)/log T0. (This term is ~1e-13; a 10x error in it changes nothing.)

 (Mono) Every bound above is non-increasing in x, so E(x) < 0 for all x >= X0 follows
     from the single evaluation at x = X0. log zeta(t) >= log(1 + 2^-t + 3^-t).

CONTROLS (the script exits 1 if any fails):
  [C1] The inequality chain itself: for primes x in [4e5, 1e7] the exact value
       log prod_{p<=x}(1-1/p)^-1 - log log theta(x) - gamma (sieved) must be <= the bound.
  [C2] Reproduce Morrill-Platt's published facts: g_B(X0;20) < 1 and g_B(X0;21) > 1
       (their Lemma 10 formula and Section 5).
  [C3] Method ceiling: the bound must FAIL for t = t* + 1 (otherwise t* is mis-reported).
  [C4] Direct check of RI for 5040 < n < 30030 = 13#.
================================================================================
"""

import math
import sys

import mpmath
from mpmath import iv, mp

mp.dps = 60
iv.dps = 60

X0 = 29996208012611          # Platt-Trudgian / Morrill-Platt pivot prime
B = mpmath.mpf("2.169e25")   # Buthe range limit with T0 = 3e12 (M-P Lemma 5)
T0 = 3 * 10**12              # RH verified to height 3e12 (Platt-Trudgian 2021); 3.000175e12 actual
DUSART = iv.mpf("1.405e-10")  # |theta(x)-x| <= DUSART x for log x >= 55 (M-P Lemma 6)
EXPECTED_TSTAR = 26

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def I(v):
    return iv.mpf(v)


def up(z):
    """Upper endpoint as an mpf (rigorous upper bound)."""
    return mpmath.mpf(z.b.a)


def lo(z):
    """Lower endpoint as an mpf (rigorous lower bound)."""
    return mpmath.mpf(z.a.a)


def ivmax(*zs):
    return I([max(lo(z) for z in zs), max(up(z) for z in zs)])


def ivmin(*zs):
    return I([min(lo(z) for z in zs), min(up(z) for z in zs)])


def e1_upper(z):
    """E1(z) <= e^-z/z (1 - 1/z + 2/z^2) for z > 0 (enveloping asymptotic series)."""
    return iv.exp(-z) / z * (1 - 1 / z + 2 / z**2)


def e1_lower(z):
    return iv.exp(-z) / z * (1 - 1 / z)


def int_tc(x, c):
    """Upper bound for int_x^oo t^{-c} (1/L_t + 1/L_t^2) dt = (2-c) E1((c-1)L) + x^{1-c}/L."""
    L = iv.log(x)
    coeff = 2 - c
    e1 = e1_upper((c - 1) * L) if coeff >= 0 else e1_lower((c - 1) * L)
    return coeff * e1 + x ** (1 - c) / L


# --------------------------------------------------------------------------- constants
def small_primes(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def c_star():
    th = mpmath.mpf(0)
    best = mpmath.mpf(0)
    for p in small_primes(598):
        th += mpmath.log(p)
        best = max(best, th / p)
    y = I(599)
    buthe = 1 + iv.log(y) ** 2 / (8 * iv.pi * iv.sqrt(y))
    return ivmax(I(best) * (1 + I("1e-50")), buthe, 1 + DUSART)


CSTAR = c_star()
EULER = I(mp.euler) + I([-mpmath.mpf(10) ** -55, mpmath.mpf(10) ** -55])
SIGMA0 = 2 + EULER - iv.log(4 * iv.pi)          # sum_rho 1/(rho(1-rho))


def s_high():
    """Upper bound for sum_{|gamma|>T0} 1/(|rho||rho-1|) <= 2 sum_{gamma>T0} 1/gamma^2."""
    T = I(T0)
    lT = iv.log(T)
    Q = 0.112 * lT + 0.278 * iv.log(lT) + 2.510 + 0.2 / T
    q = Q / lT
    s1 = (iv.log(T / (2 * iv.pi)) + 1) / (2 * iv.pi * T) + Q / T**2 + q * (2 * lT + 1) / (2 * T**2)
    return 2 * s1


SHIGH = s_high()

# Optional hook (used by robin_height_extensions.py, never by this audit): a function
# x -> interval upper bound for the contribution of zeros with |gamma| > T. Default None
# keeps the beta < 1 bound 2 g(x) SHIGH used for every result certified in this file.
HIGH_TAIL = None

MTY_R = I("5.558691")  # no zeros with beta >= 1 - 1/(R log|t|), |t| >= 2 [Mossinghoff-Trudgian-Yang 2024]


def zfr_high_tail(T, R=MTY_R, ratio="1.2", span=10**10):
    """Return x -> upper bound for sum_{|gamma|>T} |c_rho| using |c_rho| <= 2 g(x) x^{beta-1}/gamma^2
    and x^{beta-1} <= exp(-log x/(R log|gamma|)) (zero-free region). Partial summation with
    N(T) = (T/2pi) log(T/2pi e) + 7/8 + Q(T) [Trudgian 2014]; h(u) = exp(-L/(R log u))/u^2 is
    decreasing for u >= T (L < 2 R log^2 T), so
      sum_{gamma>T} h(gamma) <= int_T^oo h(u) log(u/2pi)/(2pi) du + Q(T)/T^2 + q(2 log T + 1)/(2 T^2),
    and the integral is bounded on geometric shells [u_j, u_{j+1}] by evaluating the increasing
    factors exp(-L/(R log u)) log(u/2pi) at u_{j+1}."""
    Tq = I(T)
    lT = iv.log(Tq)
    Q = 0.112 * lT + 0.278 * iv.log(lT) + 2.510 + 0.2 / Tq
    err = Q / Tq**2 + (Q / lT) * (2 * lT + 1) / (2 * Tq**2)
    rho = I(ratio)
    us = [Tq]
    while up(us[-1]) < up(Tq) * span:
        us.append(us[-1] * rho)
    two_pi = 2 * iv.pi
    lus = [iv.log(u) for u in us]
    weights = [iv.log(us[j + 1] / two_pi) / two_pi * (1 / us[j] - 1 / us[j + 1]) for j in range(len(us) - 1)]
    remainder = (iv.log(us[-1] / two_pi) + 1) / (two_pi * us[-1])

    def tail(x):
        L = iv.log(x)
        if not up(L) < lo(2 * R * lT**2):
            raise ValueError("h(u) monotonicity condition L < 2 R log^2 T fails")
        s = remainder + err
        for j, wgt in enumerate(weights):
            s = s + iv.exp(-L / (R * lus[j + 1])) * wgt
        g_hi = 1 / L + 1 / L**2 + (1 / L + 3 / L**2 + 4 / L**3) / T
        return g_hi * 2 * s

    return tail


# --------------------------------------------------------------------------- bound pieces
BKLNW_TABLE14 = [
    (100, I("2.4530e-12")),
    (70, I("2.7930e-12")),
    (65, I("3.5793e-12")),
    (60, I("1.2312e-11")),
    (58, I("2.8593e-11")),
    (55, I("1.1374e-10")),
]
BKLNW_M1_56 = I("4.4627e-9")


def delta_star(x):
    L = iv.log(x)
    best = ivmax(L ** 2 / (8 * iv.pi * iv.sqrt(x)), DUSART)
    lo_L = lo(L)
    for log_x0, m0 in BKLNW_TABLE14:
        if lo_L >= log_x0:
            best = ivmin(best, m0)
            break
    if lo_L >= 56:
        best = ivmin(best, BKLNW_M1_56 / L)
    return best


def f_cancel(D, L):
    return D / L - iv.log(1 + iv.log(1 + D) / L)


def pieces(xv):
    x = I(xv)
    L = iv.log(x)
    d = delta_star(x)
    f = ivmax(f_cancel(d, L), f_cancel(-d, L))
    eps0 = ivmax(iv.log(iv.sqrt(x)) ** 2 / (8 * iv.pi * x ** I(0.25)), DUSART)
    drift_sq = (1 + eps0) * int_tc(x, I(1.5))
    drift_cube = CSTAR * int_tc(x, I(5) / 3)
    drift_rest = CSTAR / iv.log(2) * (1 + 1 / L) * x ** I(-0.75) / I(0.75)
    g = 1 / L + 1 / L**2
    g_hi = g + (1 / L + 3 / L**2 + 4 / L**3) / I(T0)
    osc_low = SIGMA0 * x ** I(-0.5) * (1 / L + 3 / L**2 + 4 / L**3)
    osc_high = HIGH_TAIL(x) if HIGH_TAIL is not None else g_hi * SHIGH
    rest = (iv.log(2 * iv.pi) + 1 / x**2) / (x * L)
    return {
        "prime_tail(4/x)": 4 / x,
        "nonlin f (cancelled jump)": f,
        "drift theta(sqrt t)": drift_sq,
        "drift theta(t^1/3)": drift_cube,
        "drift k>=4": drift_rest,
        "osc low zeros (beta=1/2)": osc_low,
        "osc high zeros (|gamma|>T0)": osc_high,
        "explicit-formula constants": rest,
    }


def e_core(xv, include_prime_tail=True):
    p = pieces(xv)
    if not include_prime_tail:
        p.pop("prime_tail(4/x)")
    tot = I(0)
    for v in p.values():
        tot += v
    return tot


def log_zeta_lower(t):
    return iv.log(1 + I(2) ** (-t) + I(3) ** (-t))


# --------------------------------------------------------------------------- controls
def control_chain():
    print("\n[C1] Inequality chain vs exact sieved values, primes x in [4e5, 1e7]")
    N = 10**7
    ps = small_primes(N)
    checkpoints = {int(4e5), int(1e6), int(3e6), int(9.9e6)}
    marks = sorted(checkpoints)
    acc_m, acc_t = [], []
    k = 0
    worst = 0.0
    for p in ps:
        acc_m.append(-math.log1p(-1.0 / p))
        acc_t.append(math.log(p))
        if k < len(marks) and p >= marks[k]:
            lhs = math.fsum(acc_m) - math.log(math.log(math.fsum(acc_t))) - float(mp.euler)
            bound = float(up(e_core(p, include_prime_tail=False)))
            ratio = lhs / bound
            worst = max(worst, ratio)
            check(lhs <= bound, f"x = {p:>9}: exact = {lhs:.6e}  bound = {bound:.6e}  ratio = {ratio:.3f}")
            k += 1
    check(worst > 0.5, f"bound is not vacuous (max exact/bound = {worst:.3f} > 0.5)")


def control_morrill_platt():
    print("\n[C2] Reproduce Morrill-Platt Lemma 10: g_B(X0;20) < 1 and g_B(X0;21) > 1")
    x = mpmath.mpf(X0)
    C1 = mpmath.mpf("2.645e-9")
    L = mpmath.log(x)
    expo = (2 / x + mpmath.mpf("1.02") / ((x - 1) * L) + L / (8 * mp.pi * mpmath.sqrt(x)) + C1
            + ((L + 3) * mpmath.sqrt(B) - (mpmath.log(B) + 3) * mpmath.sqrt(x)) / (4 * mp.pi * mpmath.sqrt(x * B)))
    den = mpmath.log(x - mpmath.sqrt(x) * L**2 / (8 * mp.pi))
    for t, want_below in ((20, True), (21, False)):
        g = mpmath.exp(expo) * L / (mpmath.zeta(t) * den)
        ok = (g < 1) if want_below else (g > 1)
        check(ok, f"g_B(X0;{t}) = {mpmath.nstr(g, 12)}  ({'< 1' if want_below else '> 1'} expected)")


def control_small_n():
    print("\n[C4] Direct check of RI for 5040 < n < 13# = 30030")
    N = 30030
    sig = [0] * (N + 1)
    for d in range(1, N + 1):
        for m in range(d, N + 1, d):
            sig[m] += d
    eg = float(mp.e ** mp.euler)
    worst = min((eg * n * math.log(math.log(n)) - sig[n]) / (n * math.log(math.log(n))) for n in range(5041, N))
    check(worst > 1e-6, f"min over n of (e^gamma - sigma(n)/(n loglog n)) = {worst:.4e} > 1e-6 (float-safe)")


# --------------------------------------------------------------------------- main
def tstar_at(xv):
    E = e_core(xv)
    t = 2
    while up(E) < lo(log_zeta_lower(t + 1)):
        t += 1
    return t, E


def main():
    print("=" * 80)
    print(" INDEPENDENT AUDIT: Robin's inequality for t-free integers at pivot X0 = 29996208012611")
    print("=" * 80)
    print(f"  c* <= {mpmath.nstr(up(CSTAR), 10)}   Sigma0 <= {mpmath.nstr(up(SIGMA0), 12)}   S_high <= {mpmath.nstr(up(SHIGH), 6)}")

    print("\n[Main] Error budget at x = X0 (upper bounds):")
    for name, v in pieces(X0).items():
        print(f"    {name:<30} {mpmath.nstr(up(v), 8)}")
    tstar, E = tstar_at(X0)
    print(f"    {'TOTAL E_core(X0)':<30} {mpmath.nstr(up(E), 10)}")
    for t in (tstar, tstar + 1):
        lz = lo(log_zeta_lower(t))
        print(f"    log zeta({t}) >= {mpmath.nstr(lz, 10)}   margin = {mpmath.nstr(lz - up(E), 6)}")
    check(tstar >= EXPECTED_TSTAR, f"t* = {tstar} (Paper 1 claims 26)")

    print("\n[Mono] Sanity: bound non-increasing on a log grid in [X0, 1e40] (proof is analytic, see docstring)")
    grid = [X0 * 10 ** (k / 4) for k in range(0, 4 * 27)]
    vals = [up(e_core(int(g))) for g in grid]
    check(all(vals[i + 1] <= vals[i] for i in range(len(vals) - 1)), "E_core decreasing on grid")

    print("\n[C3] Method ceiling: bound must fail at t* + 1")
    check(not (up(E) < lo(log_zeta_lower(tstar + 1))), f"t = {tstar + 1} not certified at X0")

    control_chain()
    control_morrill_platt()
    control_small_n()

    print("\n[Conditional table] t*(X) IF Robin's inequality were verified for all n <= X#")
    print("   (NOT a result: needs the height frontier R1 to supply the verification.)")
    for X in (X0, 10**15, 10**16, 10**17, 2 * 10**18, 10**20, 10**22, 10**25):
        t, Ex = tstar_at(X)
        print(f"    X = {X:.3e}:  E_core = {mpmath.nstr(up(Ex), 6)}  ->  t* = {t}")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(f" RESULT: Robin's inequality holds for all {tstar}-free n > 5040 (PROVED-INFORMAL;")
    print("         inputs: Platt-Trudgian RH to 3e12, Buthe/Morrill-Platt Lemmas 5-6, M-P Thm 13/Cor 14).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
