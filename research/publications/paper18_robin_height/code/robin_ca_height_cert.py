#!/usr/bin/env python3
r"""
================================================================================
ATTACK R1: ANALYTIC HEIGHT CERTIFICATE FOR ROBIN'S INEQUALITY ON CA NUMBERS
================================================================================

Status of what this certifies: PROVED-INFORMAL candidate (paper-level argument below,
interval arithmetic for every numerical inequality). Not externally reviewed. Novelty
NOT yet checked against the literature beyond the 2026-11-13 search in STATUS.md.

CLAIM. Robin's inequality G(N) := sigma(N)/(e^gamma N log log N) < 1 holds for every
colossally abundant (CA) number N_eps whose parameter eps has x_1(eps) in [X_LO, X_HI],
where X_HI is printed below. Every CA number with x1(eps) <= 1e9 is checked exactly in
robin_ca_exact_enumeration.py (and every n in (5040, 55440] directly), which overlaps
[X_LO, 1e9]. Since RI on successive CA numbers implies RI between them [Robin 1984, Prop. 1;
as stated in Nazardonyavi-Yakubovich 2014], RI then holds for all 5040 < n <= N_{eps*},
x_1(eps*) = X_HI, i.e. for all n with log n <= theta(X_HI). No external computation of CA
numbers (Briggs 2006, Morrill-Platt 2021) is used; their range is only a cross-check.

CA STRUCTURE [Alaoglu-Erdos 1944; Robin 1984]. For eps > 0 let x_k = x_k(eps) solve
F(x, k) = eps, F(x, k) = log(1 + 1/(x + ... + x^k))/log x. Then v_p(N_eps) >= k iff p <= x_k, so
    log N_eps = sum_k theta(x_k),
    log(sigma(N_eps)/N_eps) = sum_{p<=x_1} -log(1-1/p) + sum_{p<=x_1} log(1 - p^{-a_p-1}).

DECOMPOSITION (exact, then each piece bounded on the correct side).
With L = log x_1 and the same notation as robin_tfree_independent_audit.py:
    log G(N) = [sum_{p<=x1} -log(1-1/p) - gamma - log log theta(x1)]           (P)
             + sum_{p<=x1} log(1 - p^{-a_p-1})                                  (S)
             - [log log log N - log log theta(x1)].                             (D)
 (P) is the primorial bracket: (P) <= f(Delta, L) + K(x1) + |J(x1)|  (identical bound and
     proof as in the t-free audit: Mertens (4.20), boundary-jump cancellation, psi-theta
     drift K, explicit formula for J with RH to 3e12 for low zeros, beta < 1 for high zeros).
 (S) <= sum_{x2 < p <= x1} log(1 - p^{-2}) <= -sum_{x2<p<=x1} p^{-2} =: -S2, all other layers
     are negative and dropped. With phi(t) = 1/(t^2 log t), theta = t + E, |E(t)| <= e(t) :=
     sqrt(t) log^2 t/(8 pi) on [599, B] [Buthe 2016; M-P Lemma 5]:
       S2 >= [E1(log x2) - E1(log x1)] - e(x1)phi(x1) - e(x2)phi(x2) - int_{x2}^oo e|phi'|,
       int_{x2}^oo e|phi'| <= (2 + 1/log x2)/(8 pi) * x2^{-3/2} (2/3)(log x2 + 2/3).
 (D) log N >= theta(x1) + theta(x2), so with r = theta(x2)/theta(x1) >= (x2 - e(x2))/(x1 + e(x1))
     and Lambda1 = log theta(x1) <= log(x1 + e(x1)):
       (D) >= log(1 + log(1 + r)/Lambda1).
 So log G(N_eps) <= U := f + K + |J| - S2_lb - D_lb, and RI holds whenever U < 0.
 (Leading orders: K ~ +2, S2 ~ sqrt 2, D ~ sqrt 2, |J_low| <= 0.0462, all times
  1/(sqrt(x1) log x1): net <= -0.78/(sqrt(x1) log x1). The high-zero tail
  ~ 5.9e-12/log x1 eventually wins; that crossover is the wall.)

BOX COVER. Over x1 in [a, b]: f, K, |J| are non-increasing in x1, so evaluate at a; S2_lb is
evaluated with x1 = a, x2 = x2(b) (smallest interval); D_lb with x2 = x2(a), x1 = b.
x2(eps) is increasing in x1 (both F(., k) decrease), enclosed by verified bisection.
x1 > B needs e(x) replaced by DUSART x (M-P Lemma 6); this script stops at B.

CONTROLS (the script exits 1 if any fails):
  [C1] Exact CA numbers with x1 = p in [4e5, 1e7] (eps = F(p, 1)), piece by piece:
       exact (P) <= bound, exact -(S) >= S2_lb, exact (D) >= D_lb, exact log G <= U, and each
       bound must be tight to within a factor 2 (not vacuous). U itself is positive this low
       (its 1/log x corrections are large); the certified range starts at 1e13.
  [C2] Leading order without the high-zero tail: U * sqrt(x1) log x1 must increase in
       magnitude with x1 and stay above the RH-optimal constant -2(sqrt2-1) = -0.8284
       (catches sign errors in the decomposition).
  [C3] The certified range must overlap the exact enumeration (X_LO < 1e9 = its upper end).
  [C4] Wall control: the script must also find a box where U >= 0 below 1e26
       (the high-zero tail must eventually win; if not, a term has been dropped).
================================================================================
"""

import math
import sys

import mpmath
from mpmath import iv, mp

sys.path.insert(0, __import__("os").path.dirname(__file__))
import robin_tfree_independent_audit as A  # noqa: E402  (shared, audited bound pieces)

mp.dps = 70
iv.dps = 70

X_LO = 2 * 10**8          # analytic bound negative without interruption from 1.519e8
B = A.B
RATIO = mpmath.mpf("1.01")
EXACT_HI = 10**9          # robin_ca_exact_enumeration.py covers every CA number with x1 <= 1e9

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


I, up, lo = A.I, A.up, A.lo


def F(x, k):
    s = I(0)
    xp = I(1)
    for _ in range(k):
        xp = xp * x
        s = s + xp
    return iv.log(1 + 1 / s) / iv.log(x)


def x2_of_x1(x1v):
    """Rigorous enclosure [y_lo, y_hi] of x2 with F(x2,2) = F(x1,1)."""
    eps = F(I(x1v), 1)
    lo_y, hi_y = mpmath.mpf(2), mpmath.sqrt(2 * mpmath.mpf(x1v)) * 2
    # float-guided bisection on the midpoint value, then verify the bracket with intervals
    for _ in range(200):
        mid = (lo_y + hi_y) / 2
        if mpmath.mpf(F(I(mid), 2).a.a) > mpmath.mpf(eps.b.a):
            lo_y = mid
        else:
            hi_y = mid
        if hi_y - lo_y < mpmath.mpf(10) ** -20 * hi_y:
            break
    lo_y *= 1 - mpmath.mpf(10) ** -18
    hi_y *= 1 + mpmath.mpf(10) ** -18
    ok = lo(F(I(lo_y), 2)) > up(eps) and up(F(I(hi_y), 2)) < lo(eps)
    if not ok:
        raise RuntimeError(f"x2 bracket not verified at x1 = {x1v}")
    return lo_y, hi_y


def e_buthe(x):
    return iv.sqrt(x) * iv.log(x) ** 2 / (8 * iv.pi)


def positive_part(x1v):
    """f + K + |J| at x1 (non-increasing in x1)."""
    p = A.pieces(x1v)
    p.pop("prime_tail(4/x)")
    tot = I(0)
    for v in p.values():
        tot += v
    return tot


def s2_lower(x1v, x2v):
    x1, x2 = I(x1v), I(x2v)
    L1, L2 = iv.log(x1), iv.log(x2)
    main = A.e1_lower(L2) - A.e1_upper(L1)
    phi = lambda x: 1 / (x**2 * iv.log(x))
    err = (e_buthe(x1) * phi(x1) + e_buthe(x2) * phi(x2)
           + (2 + 1 / L2) / (8 * iv.pi) * x2 ** I(-1.5) * (I(2) / 3) * (L2 + I(2) / 3))
    return main - err


def d_lower(x1v, x2v):
    x1, x2 = I(x1v), I(x2v)
    r = (x2 - e_buthe(x2)) / (x1 + e_buthe(x1))
    Lam1 = iv.log(x1 + e_buthe(x1))
    return iv.log(1 + iv.log(1 + r) / Lam1)


def U_point(x1v):
    x2lo, x2hi = x2_of_x1(x1v)
    return up(positive_part(x1v)) - lo(s2_lower(x1v, x2hi)) - lo(d_lower(x1v, x2lo))


def U_box(a, b):
    x2a_lo, _ = x2_of_x1(a)
    _, x2b_hi = x2_of_x1(b)
    pos = up(positive_part(a))
    s2 = lo(s2_lower(a, x2b_hi))
    d = lo(d_lower(b, x2a_lo))
    return pos - s2 - d


# --------------------------------------------------------------------------- controls
def exact_pieces(p, primes):
    """Exact (P), (S), (D) and log G for the CA number with eps = F(p,1) (largest prime p).

    a_q = max k with F(q,k) >= eps, i.e. v_q(N_eps) >= k iff q <= x_k(eps)."""
    eps = math.log1p(1.0 / p) / math.log(p)
    mert, theta, layer, logN = [], [], [], []
    for q in primes:
        if q > p:
            break
        lq = math.log(q)
        k = 1
        while math.log1p(1.0 / sum(q ** j for j in range(1, k + 2))) / lq >= eps:
            k += 1
        mert.append(-math.log1p(-1.0 / q))
        theta.append(lq)
        logN.append(k * lq)
        layer.append(math.log1p(-(q ** -(k + 1.0))))
    llth = math.log(math.log(math.fsum(theta)))
    P = math.fsum(mert) - float(mp.euler) - llth
    S = math.fsum(layer)
    D = math.log(math.log(math.fsum(logN))) - llth
    return P, S, D, P + S - D


def control_exact():
    print("\n[C1] Exact CA numbers vs each bound piece")
    primes = A.small_primes(10**7 + 200)
    for target in (400000, 1000000, 3000000, 9900000):
        p = next(q for q in primes if q >= target)
        P, S, D, G = exact_pieces(p, primes)
        x2lo, x2hi = x2_of_x1(p)
        Pb = float(up(positive_part(p)))
        S2b = float(lo(s2_lower(p, x2hi)))
        Db = float(lo(d_lower(p, x2lo)))
        U = Pb - S2b - Db
        print(f"    x1 = {p}: (P) {P:.4e} <= {Pb:.4e} | -(S) {-S:.4e} >= {S2b:.4e} | (D) {D:.4e} >= {Db:.4e}")
        check(P <= Pb and -S >= S2b and D >= Db and G <= U,
              f"x1 = {p:>8}: every piece on the correct side; log G = {G:.4e} <= U = {U:.4e}")
        check(P / Pb > 0.5 and S2b / -S > 0.5 and Db / D > 0.5,
              f"x1 = {p:>8}: tightness (P)/bd = {P / Pb:.3f}, S2_lb/-(S) = {S2b / -S:.3f}, "
              f"D_lb/(D) = {Db / D:.3f} (each > 0.5)")


def main():
    print("=" * 80)
    print(" ATTACK R1: analytic height certificate for RI on CA numbers (RH to 3e12 + beta<1)")
    print("=" * 80)

    print("\n[C2] Leading order (high-zero tail removed): U * sqrt(x1) * log(x1)")
    vals = []
    for x in (10**10, 10**13, 10**16, 10**19, 10**22):
        Lx = I(mpmath.log(x))
        g_hi = 1 / Lx + 1 / Lx**2 + (1 / Lx + 3 / Lx**2 + 4 / Lx**3) / I(A.T0)
        tail = up(g_hi * A.SHIGH)
        c = (U_point(x) - tail) * mpmath.sqrt(x) * mpmath.log(x)
        vals.append(c)
        print(f"    x1 = {x:.0e}: {mpmath.nstr(c, 6)}")
    check(all(vals[i + 1] < vals[i] for i in range(len(vals) - 1)), "magnitude increases with x1")
    check(min(vals) > -0.8285, "never below the RH-optimal constant -2(sqrt2-1) = -0.8284")
    check(vals[-1] < -0.70, "within 0.13 of the limit -0.78 by x1 = 1e22")

    print("\n[Cover] boxes of ratio 1.01 from X_LO = 2e8 upward")
    a = mpmath.mpf(X_LO)
    nbox = 0
    worst = None
    wall = None
    while a < B:
        b = min(a * RATIO, B)
        u = U_box(a, b)
        nbox += 1
        norm = u * mpmath.sqrt(b) * mpmath.log(b)
        if u >= 0:
            wall = a
            break
        worst = norm if worst is None else max(worst, norm)
        if nbox % 400 == 0:
            print(f"    box {nbox:5d}: x1 in [{mpmath.nstr(a, 4)}, {mpmath.nstr(b, 4)}]  U = {mpmath.nstr(u, 4)}")
        a = b
    X_HI = wall if wall is not None else a
    print(f"    certified boxes: {nbox - (1 if wall is not None else 0)};  X_HI = {mpmath.nstr(X_HI, 6)}")
    check(X_LO < EXACT_HI, "[C3] range overlaps the exact enumeration of all CA numbers with x1 <= 1e9")
    check(wall is not None, f"[C4] wall found below B (high-zero tail eventually wins) at x1 ~ {mpmath.nstr(X_HI, 4)}")

    control_exact()

    # consequence
    print("\n[Consequence] (PROVED-INFORMAL if all checks pass)")
    print(f"    RI holds for every CA number with x1(eps) <= {mpmath.nstr(X_HI, 6)},")
    print(f"    hence for all 5040 < n with log n <= theta(X_HI) ~ {mpmath.nstr(X_HI, 4)},")
    digits = X_HI * (1 - mpmath.mpf("1e-5")) / mpmath.log(10)
    print(f"    i.e. n <= 10^({mpmath.nstr(digits, 4)})  [Morrill-Platt: 10^(1.30e13)]")
    for X in (X_HI,):
        t, Ex = A.tstar_at(int(X))
        print(f"    with the t-free reduction at pivot X = {mpmath.nstr(X, 4)}: t* = {t}")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: all checks passed (candidate result; see docstring for status).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
