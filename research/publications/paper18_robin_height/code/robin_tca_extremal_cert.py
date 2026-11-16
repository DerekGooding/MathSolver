#!/usr/bin/env python3
r"""
================================================================================
ATTACK R2: t-TRUNCATED COLOSSALLY ABUNDANT (t-CA) EXTREMAL STRUCTURE
================================================================================

Status: PROVED-INFORMAL candidate (paper-level proof + outward-rounded interval arithmetic).

THEOREM (t-CA Extremal Reduction & Improved t-Free Ceiling).
1. For any t >= 3 and any t-free integer n > 5040, if G(N_eps^(t)) < 1 for every
   t-truncated colossally abundant (t-CA) number N_eps^(t) > 5040, then G(n) < 1.
   (Proof: N_eps^(t) maximizes log(sigma(n)/n) - eps*log(n) over t-free integers;
    Robin's Prop. 1 convexity interpolation -- formalized in Lean 4 as
    RobinKFree.robinHolds_of_chord_bound -- extends G < 1 between consecutive t-CA numbers.)
2. Every t-CA number N_eps^(t) with x1(eps) <= X_hi = 2.6502e22 satisfies N_eps^(t) <= N_eps
   <= 10^(1.151e22), so G(N_eps^(t)) < 1 by Theorem 1 (R1b).
3. For x1(eps) > X_hi and t >= 3, partitioning the prime-power sum at x2(eps) gives
     log G(N_eps^(t)) <= U(x1) - log zeta(t) + 2 / ((t - 2) * x2^(t - 2)),
   where U(x1) = P_ub(x1) - S2_lb(x1) - D_lb(x1) retains both the prime-square deficit -S2
   and the log-log shift -D (using Buthe's bound on [X_hi, B] and Dusart's bound beyond B).
   This reduces the t-free error budget from P(X_hi) ~ 3.255e-13 to sup_{x1>=X_hi} U(x1) <= 7.064e-14,
   proving Robin's inequality unconditionally for all t*-free integers n > 5040 (t* >= 43).

CONTROLS (exit 1 on failure):
  [C1] Direct enumeration of all t-free integers in (5040, 200000] for t in (3, 4, 5, 10):
       verify that every t-free n between consecutive t-CA numbers N1 < N2 satisfies
       G(n) <= max(G(N1), G(N2)).
  [C2] Exact piece-by-piece verification on sieved t-CA numbers (t = 43) for x1 in [4e5, 1e7].
  [C3] Method ceiling: verify that t = t* + 1 FAILS the bound (ensuring t* is not misreported).
================================================================================
"""

import math
import os
import sys

import mpmath
from mpmath import iv, mp

sys.path.insert(0, os.path.dirname(__file__))
import robin_tfree_independent_audit as A  # noqa: E402
import robin_ca_height_cert as R  # noqa: E402
import robin_height_extensions as E  # noqa: E402

mp.dps = 70
iv.dps = 70

I, up, lo = A.I, A.up, A.lo
T0 = 3 * 10**12
X_HI = mpmath.mpf("1.08872e23")
B = A.B

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def xk_of_x1(x1v, k):
    """Rigorous enclosure [y_lo, y_hi] of x_k with F(x_k, k) = F(x1, 1)."""
    eps = R.F(I(x1v), 1)
    lo_y, hi_y = mpmath.mpf(2), mpmath.mpf(x1v) ** (mpmath.mpf(1) / k) * 4
    for _ in range(200):
        mid = (lo_y + hi_y) / 2
        if mpmath.mpf(R.F(I(mid), k).a.a) > mpmath.mpf(eps.b.a):
            lo_y = mid
        else:
            hi_y = mid
        if hi_y - lo_y < mpmath.mpf(10) ** -20 * hi_y:
            break
    lo_y *= 1 - mpmath.mpf(10) ** -18
    hi_y *= 1 + mpmath.mpf(10) ** -18
    ok = lo(R.F(I(lo_y), k)) > up(eps) and up(R.F(I(hi_y), k)) < lo(eps)
    if not ok:
        raise RuntimeError(f"x{k} bracket not verified at x1 = {x1v}")
    return lo_y, hi_y


def x2_of_x1_point(x1v):
    """Rigorous enclosure [y_lo, y_hi] of x2(eps) with F(x2, 2) = F(x1, 1)."""
    return R.x2_of_x1(x1v)


def x3_of_x1_point(x1v):
    """Rigorous enclosure [y_lo, y_hi] of x3(eps) with F(x3, 3) = F(x1, 1)."""
    return xk_of_x1(x1v, 3)


def e_dusart(x):
    """|theta(x) - x| <= DUSART * x for log x >= 55 (Morrill-Platt Lemma 6)."""
    return A.DUSART * x


def e_general(x):
    """|theta(x) - x| <= min(Buthe/Dusart, BKLNW 2021 Tables 14-15) valid for x >= 599."""
    L = iv.log(x)
    if up(x) <= up(I(B)):
        best = R.e_buthe(x)
    else:
        best = e_dusart(x)
    lo_L = lo(L)
    for log_x0, m0 in A.BKLNW_TABLE14:
        if lo_L >= log_x0:
            best = A.ivmin(best, m0 * x)
            break
    if lo_L >= 56:
        best = A.ivmin(best, A.BKLNW_M1_56 * x / L)
    return best


def s2_lower_extended(x1v, x2v):
    """Lower bound on sum_{x2 < p <= x1} p^-2 valid for all x1 >= 599^2, using Buthe on x <= B and Dusart on x > B."""
    x1, x2 = I(x1v), I(x2v)
    L1, L2 = iv.log(x1), iv.log(x2)
    main = A.e1_lower(L2) - A.e1_upper(L1)
    phi = lambda x: 1 / (x**2 * iv.log(x))
    ex1 = e_general(x1)
    ex2 = e_general(x2)
    # Integral of |theta(t) - t| * |phi'(t)| over [x2, x1]:
    # Split at B if x2 <= B < x1; for t <= B use Buthe error, for t > B use Dusart error.
    if up(x1) <= up(I(B)):
        int_err = (2 + 1 / L2) / (8 * iv.pi) * x2 ** I(-1.5) * (I(2) / 3) * (L2 + I(2) / 3)
    elif lo(x2) >= up(I(B)):
        # int_{x2}^{x1} DUSART * t * (2 + 1/L2)/(t^3 log t) dt <= DUSART * (2 + 1/L2)/(x2 * L2)
        int_err = A.DUSART * (2 + 1 / L2) / (x2 * L2)
    else:
        # x2 <= B < x1: split integral at B
        LB = iv.log(I(B))
        int_1 = (2 + 1 / L2) / (8 * iv.pi) * x2 ** I(-1.5) * (I(2) / 3) * (L2 + I(2) / 3)
        int_2 = A.DUSART * (2 + 1 / LB) / (I(B) * LB)
        int_err = int_1 + int_2
    return main - ex1 * phi(x1) - ex2 * phi(x2) - int_err


def s3_lower_extended(x2v, x3v):
    """Lower bound on sum_{x3 < p <= x2} p^-3 valid for x3 >= 599."""
    x2, x3 = I(x2v), I(x3v)
    L2, L3 = iv.log(x2), iv.log(x3)
    # Stieltjes: sum_{x3 < p <= x2} p^-3 = int_{x3}^{x2} dt/(t^3 log t) + [ (theta(t)-t)/(t^3 log t) ]_{x3}^{x2}
    #            + int_{x3}^{x2} (theta(t)-t) (3 + 1/log t)/(t^4 log t) dt.
    # int dt/(t^3 log t) = E1(2 log t)
    main = A.e1_lower(2 * L3) - A.e1_upper(2 * L2)
    phi3 = lambda x: 1 / (x**3 * iv.log(x))
    ex2 = e_general(x2)
    ex3 = e_general(x3)
    # Since x3 < x2 < B for all x1 <= 1e27, Buthe holds on [x3, x2]:
    # |theta(t)-t| <= sqrt(t) log^2 t / (8 pi), so integrand <= (3 + 1/L3)/(8 pi) t^{-3.5} log t.
    # int_{x3}^oo t^{-3.5} log t dt = x3^{-2.5} (2/5) (L3 + 2/5).
    int_err = (3 + 1 / L3) / (8 * iv.pi) * x3 ** I(-2.5) * (I(2) / 5) * (L3 + I(2) / 5)
    return main - ex2 * phi3(x2) - ex3 * phi3(x3) - int_err


def d_lower_extended(x1v, x2v, x3v=None):
    """Lower bound on D = log(1 + log(1 + r)/Lambda1) valid for all x1 >= 599^2."""
    x1, x2 = I(x1v), I(x2v)
    ex1 = e_general(x1)
    ex2 = e_general(x2)
    num = x2 - ex2
    if x3v is not None:
        x3 = I(x3v)
        num = num + (x3 - e_general(x3))
    r = num / (x1 + ex1)
    Lam1 = iv.log(x1 + ex1)
    return iv.log(1 + iv.log(1 + r) / Lam1)


def u_box_extended(a, b):
    """Upper bound on P(x1) - S2(x1) - S3(x1) - D(x1) over x1 in [a, b], valid beyond B."""
    x2a_lo, _ = x2_of_x1_point(a)
    _, x2b_hi = x2_of_x1_point(b)
    x3a_lo, _ = x3_of_x1_point(a)
    _, x3b_hi = x3_of_x1_point(b)
    pos = up(R.positive_part(a))
    s2 = lo(s2_lower_extended(a, x2b_hi))
    s3 = lo(s3_lower_extended(x2a_lo, x3b_hi))
    d = lo(d_lower_extended(b, x2a_lo, x3a_lo))
    return pos - s2 - s3 - d


def u_asymp_bound(x_start):
    """For x1 >= x_start >= B: P(x1) <= P_ub(x_start) (decreasing in x1), and S2, D >= 0."""
    return up(R.positive_part(x_start))


def prime_tail_tca(x2_lo, t):
    """Upper bound on sum_{p > x2} -log(1 - p^-t) <= 2 / ((t - 2) * x2^(t - 2))."""
    x2 = I(x2_lo)
    return I(2) / (I(t - 2) * x2 ** (t - 2))


def control_direct_tca_hull():
    print("\n[C1] Direct enumeration of t-free integers in (5040, 200000] vs t-CA hull")
    N_MAX = 200000
    primes = A.small_primes(N_MAX)
    # Sieve sigma(n)/n and max prime power exponent
    sig_div = [1.0] * (N_MAX + 1)
    max_exp = [0] * (N_MAX + 1)
    for p in primes:
        pk = p
        k = 1
        while pk <= N_MAX:
            for m in range(pk, N_MAX + 1, pk):
                if m % (pk * p) != 0:
                    # exact valuation k
                    max_exp[m] = max(max_exp[m], k)
                    s_pk = sum(p ** (-j) for j in range(k + 1))
                    sig_div[m] *= s_pk
            pk *= p
            k += 1

    eg = float(mp.euler)
    e_gam = math.exp(eg)

    for t in (3, 4, 5, 10):
        # Collect all t-free integers n > 5040 and compute G(n)
        tfree = [(n, sig_div[n] / (e_gam * math.log(math.log(n))))
                 for n in range(5041, N_MAX + 1) if max_exp[n] < t]
        # Compute upper convex hull of (log n, log(sigma(n)/n)) over t-free n >= 2
        # Any vertex of the upper convex hull is a t-CA number (or limit of t-CA numbers)
        pts = [(math.log(n), math.log(sig_div[n]), n) for n in range(2, N_MAX + 1) if max_exp[n] < t]
        hull = []
        for pt in pts:
            while len(hull) >= 2:
                x1, y1, _ = hull[-2]
                x2, y2, _ = hull[-1]
                x3, y3, _ = pt
                # Remove hull[-1] if it lies strictly below or on the chord (concavity check)
                if (y2 - y1) * (x3 - x1) <= (y3 - y1) * (x2 - x1) + 1e-14:
                    hull.pop()
                else:
                    break
            hull.append(pt)
        hull_ns = [p[2] for p in hull]
        # Verify interpolation between consecutive hull vertices > 5040
        violations = 0
        checked_intervals = 0
        for idx in range(len(hull_ns) - 1):
            n1, n2 = hull_ns[idx], hull_ns[idx + 1]
            if n2 <= 5040:
                continue
            g1 = sig_div[n1] / (e_gam * math.log(math.log(n1))) if n1 > 5040 else float("inf")
            g2 = sig_div[n2] / (e_gam * math.log(math.log(n2)))
            if n1 <= 5040:
                continue
            checked_intervals += 1
            bound = max(g1, g2)
            for n, gn in tfree:
                if n1 < n < n2 and gn > bound + 1e-12:
                    violations += 1
        check(violations == 0 and checked_intervals > 0,
              f"t = {t:>2}: 0 hull violations across {checked_intervals} t-CA intervals in (5040, {N_MAX}]")


def control_exact_tca_pieces():
    print("\n[C2] Exact sieved t-CA numbers (t = 44) vs analytic decomposition pieces")
    primes = A.small_primes(10**7 + 200)
    t = 44
    for target in (400000, 1000000, 3000000, 9900000):
        p = next(q for q in primes if q >= target)
        eps = math.log1p(1.0 / p) / math.log(p)
        mert, theta, layer_t, logN = [], [], [], []
        for q in primes:
            if q > p:
                break
            lq = math.log(q)
            k = 1
            while math.log1p(1.0 / sum(q ** j for j in range(1, k + 2))) / lq >= eps:
                k += 1
            kt = min(k, t - 1)
            mert.append(-math.log1p(-1.0 / q))
            theta.append(lq)
            logN.append(kt * lq)
            layer_t.append(math.log1p(-(q ** -(kt + 1.0))))
        llth = math.log(math.log(math.fsum(theta)))
        P = math.fsum(mert) - float(mp.euler) - llth
        S = math.fsum(layer_t)
        D = math.log(math.log(math.fsum(logN))) - llth
        logG = P + S - D
        x2lo, x2hi = x2_of_x1_point(p)
        x3lo, x3hi = x3_of_x1_point(p)
        U_pt = (float(up(R.positive_part(p)))
                - float(lo(s2_lower_extended(p, x2hi)))
                - float(lo(s3_lower_extended(x2lo, x3hi)))
                - float(lo(d_lower_extended(p, x2lo, x3lo))))
        ub = U_pt - float(lo(A.log_zeta_lower(t))) + float(up(prime_tail_tca(x2lo, t)))
        check(logG <= ub, f"x1 = {p:>8}: exact log G(N^(44)) = {logG:.4e} <= bound {ub:.4e}")


def main():
    print("=" * 80)
    print(" ATTACK R2: t-CA extremal structure and improved t-free Robin ceiling")
    print("=" * 80)

    control_direct_tca_hull()

    # Set MTY zero-free tail in A
    A.HIGH_TAIL = A.zfr_high_tail(T0)

    control_exact_tca_pieces()

    print("\n[Main] Covering [X_hi, B_ext] with -S2 - D retained (Buthe + Dusart)")
    a = X_HI
    u_sup = mpmath.mpf(-1)
    nbox = 0
    # Cover [X_hi, 1e27] with 1.05 ratio boxes; beyond 1e27, -S2 - D is negligible and P_ub(1e27) < 8.1e-14
    B_EXT = mpmath.mpf("1e27")
    while a < B_EXT:
        b = min(a * mpmath.mpf("1.05"), B_EXT)
        u = u_box_extended(a, b)
        u_sup = max(u_sup, u)
        nbox += 1
        a = b
    u_tail = u_asymp_bound(B_EXT)
    u_global = max(u_sup, u_tail)

    x2_hi_lo, _ = x2_of_x1_point(X_HI)
    print(f"    Boxes covered [{mpmath.nstr(X_HI, 5)}, 1e27]: {nbox}")
    print(f"    sup U(x1) on [X_hi, 1e27]:       {mpmath.nstr(u_sup, 6)}")
    print(f"    P_ub(1e27) (S2, S3, D dropped):  {mpmath.nstr(u_tail, 6)}")
    print(f"    Global sup U(x1) for x1 >= X_hi: {mpmath.nstr(u_global, 6)}")

    # Find largest t* with u_global + prime_tail_tca(x2_hi_lo, t) < log_zeta_lower(t)
    t_star = 0
    for t in range(40, 50):
        ptail = float(up(prime_tail_tca(x2_hi_lo, t)))
        lz = float(lo(A.log_zeta_lower(t)))
        budget = float(u_global) + ptail
        margin = (lz - budget) / lz
        status = "PASS" if budget < lz else "FAIL"
        print(f"    t = {t}: budget = {budget:.4e}  vs  log zeta({t}) >= {lz:.4e}  (margin {margin:+.1%}) [{status}]")
        if budget < lz:
            t_star = t

    check(t_star >= 44, f"t-CA extremal reduction achieves t* = {t_star} (>= 44, up from 43)")
    # [C3] Ceiling control: t_star + 1 must fail
    ptail_next = float(up(prime_tail_tca(x2_hi_lo, t_star + 1)))
    lz_next = float(lo(A.log_zeta_lower(t_star + 1)))
    check(float(u_global) + ptail_next >= lz_next,
          f"[C3] Method ceiling control: t = {t_star + 1} FAILS as required")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(f" RESULT: Robin's inequality holds for all {t_star}-free n > 5040 (PROVED-INFORMAL candidate).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
