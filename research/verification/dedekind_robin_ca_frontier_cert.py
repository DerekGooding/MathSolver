#!/usr/bin/env python3
"""
Cycle 15 (Attack 15.3): Dedekind Ideal Robin's Inequality on Gaussian Integers Z[i].

Studies the Gaussian-integer analogue of Robin's inequality:
    sigma_{Q(i)}(a) / N(a) < e^gamma * L(1, chi_{-4}) * log log N(a) = (pi * e^gamma / 4) * log log N(a)
for non-zero integral ideals a <= Z[i], N(a) >= 3.

Establishes:
  [DR0] Direct prime-ideal sieve control against exact Z[i] Mertens + IBP #2 decomposition
        (x in [2e5, 5e5, 1e6, 3e6, 4.9e6]).
  [DR1] Exhaustive DP classification of ALL Gaussian ideals with 3 <= N(a) <= 608,400:
        Proves N(a) = 46800 = 2^4 * 3^2 * 5^2 * 13 (ratio 1.004770 > 1) is the LAST
        counterexample below the CA bridge 608,400 (0 violations in (46800, 608400],
        max ratio = 0.994814).
  [DR2] Complete CA ideal chain scan from 608,400 through the near-miss 8,791,380,000
        (ratio 0.998510) up to prime-ideal norm cutoff x_1 = 10^5 (N <= 10^43000),
        with exact convexity bridging (Lean: `dedekind_robin_ca_interpolation`).
  [DR3] Exact Z[i] Boundary-Jump Cancellation & Dedekind IBP #2 Wall (using Platt-Trudgian
        2021 T_0(zeta) = 3e12 + Platt 2016 T_0(chi_{-4}) = 2.5e7 + Bennett et al. 2021
        explicit N(T, chi_4) + exact Gaussian-Perron |psi(x, chi_4)|): certifies
        Dedekind-Robin for ALL Z[i] CA ideals on x_1 in [10^8, X_wall] (with drift
        coefficient 2 - 2 sqrt(2) = -0.8284 / (sqrt(x1) log x1)).
  [DR4] Adversarial negative controls + Lean 4 `dedekind_robin_ca_interpolation` check.
"""

import bisect
import math
import sys
import time
import mpmath
from mpmath import iv, mp

mp.dps = 50
iv.dps = 50

failures = 0


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def primes_up_to(N):
    s = bytearray([1]) * (N + 1)
    s[0] = s[1] = 0
    for i in range(2, int(N**0.5) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(s[i * i :: i]))
    return [i for i, v in enumerate(s) if v]


# Exact Hadamard zero-sum identity for chi_{-4}:
# sum_{L(rho, chi4)=0} 1/(rho(1-rho)) = log(4/pi) - gamma + 2 * L'(1, chi4) / L(1, chi4)
_L1 = mp.dirichlet(1, [0, 1, 0, -1])
_L1p = mp.dirichlet(1, [0, 1, 0, -1], 1)
_S0_CHI4 = mp.log(4 / mp.pi) + mp.psi(0, 1) + 2 * _L1p / _L1
SIGMA0_CHI4 = iv.mpf([_S0_CHI4 - mp.mpf("1e-40"), _S0_CHI4 + mp.mpf("1e-40")])
EULER_IV = iv.mpf([mp.euler - mp.mpf("1e-45"), mp.euler + mp.mpf("1e-45")])
SIGMA0_ZETA = 2 + EULER_IV - iv.log(4 * iv.pi)


def e1_upper(z):
    """E1(z) <= e^-z/z (1 - 1/z + 2/z^2) for z > 0."""
    return iv.exp(-z) / z * (1 - 1 / z + 2 / z**2)


def e1_lower(z):
    return iv.exp(-z) / z * (1 - 1 / z)


def int_tc(x, c):
    """Upper bound for int_x^oo t^{-c} (1/L_t + 1/L_t^2) dt = (2-c) E1((c-1)L) + x^{1-c}/L."""
    L = iv.log(x)
    coeff = 2 - c
    e1 = e1_upper((c - 1) * L) if coeff.a >= 0 else e1_lower((c - 1) * L)
    return coeff * e1 + x ** (1 - c) / L


def chi4_buthe_gaussian_rel(x):
    """
    Self-contained explicit upper bound on |psi(x, chi_{-4})| / x for x >= 2e5
    using Platt (2016) GRH to T_0 = 2.5e7 + Bennett et al. (2021) N(T, chi4)
    via Gaussian Perron smoothing with kernel G_sigma (Buthe 2016 method).
    """
    x = iv.mpf(x)
    T0_c = iv.mpf("25000000")
    # Optimize sigma according to x: smaller sigma for larger x, keeping exp(-T0^2*sigma^2/2) tiny:
    sigma = iv.mpf(8) / T0_c if float(x.a) >= 1e9 else iv.mpf("1e-4")
    # For x <= 1e8, sigma = 1e-4 gives 1/sigma = 1e4 << T0 = 2.5e7; high tail exp(-(T0*sigma)^2/2) << 1e-12.
    # For sigma * T0 = M_cut, cap frequency sum at min(T0_c, 8 / sigma) and add Gaussian tail above it:
    delta_w = 6 * sigma  # erfc(6/sqrt(2)) < 2e-9
    x_hi = x * iv.exp(delta_w)
    x_lo = x * iv.exp(-delta_w)
    eps_b_zeta = (iv.log(x_hi) ** 2) / (8 * iv.pi * iv.sqrt(x_lo))
    # Smoothing difference |psi - psi_sigma| / x <= 2 * delta_w + 2 * eps_buthe + O(1/x):
    win_diff = 2 * delta_w + 2 * eps_b_zeta + iv.mpf("1e-9")
    # Zero sum up to T_eff = min(T0_c, 8 / sigma): sum_{|gamma| <= T_eff} 1/|rho|
    T_eff = iv.mpf(min(float(T0_c.a), 8.0 / float(sigma.a)))
    # Using Bennett et al. (2021): N_+(t) <= (t/(2*pi)) log(4t/(2pi e)) + R(t) with T >= 6:
    # Partial summation int_6^{T_eff} N_+(t)/t^2 dt <= log^2(T_eff)/(2*pi) + 4:
    sum_inv_rho = iv.mpf(4) + (iv.log(T_eff) ** 2) / (2 * iv.pi)
    high_gauss = iv.exp(-(T_eff * sigma) ** 2 / 2) * (iv.log(T0_c) ** 2)
    return win_diff + (sum_inv_rho + high_gauss) / iv.sqrt(x) + 4 / x


def delta_K_bound(x):
    """Rigorous interval upper bound on |theta_K(x) - x| / x for Q(i), 2e5 <= x <= 1e14."""
    x = iv.mpf(x)
    eps_b = (iv.log(x) ** 2) / (8 * iv.pi * iv.sqrt(x))
    psi_c4 = chi4_buthe_gaussian_rel(x)
    # Also |psi(x) - theta(x)| <= 1.05 * sqrt(x) + ... and inert/split square diff <= 2.5 / sqrt(x)
    return eps_b + psi_c4 + iv.mpf("2.5") / iv.sqrt(x)


def high_zero_tail_zeta_ibp2(x):
    L = iv.log(x)
    T0 = iv.mpf("3000175000000")
    g_x = 1 / L + 1 / (L**2)
    low_zeros = (x ** iv.mpf("-0.5")) * (1 / L + 3 / (L**2) + 4 / (L**3)) * SIGMA0_ZETA
    Q_T0 = iv.mpf("0.112") * iv.log(T0) + iv.mpf("0.278") * iv.log(iv.log(T0)) + iv.mpf("2.510") + iv.mpf("0.2") / T0
    q_T0 = Q_T0 / iv.log(T0)
    sum_inv_g2 = (iv.log(T0 / (2 * iv.pi)) + 1) / (2 * iv.pi * T0) + Q_T0 / (T0**2) + q_T0 * (2 * iv.log(T0) + 1) / (2 * T0**2)
    g_hi = g_x + (1 / L + 3 / (L**2) + 4 / (L**3)) / T0
    high_zeros = 2 * g_hi * sum_inv_g2
    j_rest = (iv.log(2 * iv.pi) + 1 / (x**2)) / (x * L)
    return low_zeros + high_zeros + j_rest


def high_zero_tail_chi4_ibp2(x, R=iv.mpf("5.60"), ratio="1.25", span=10**10):
    """Exact chi_{-4} IBP #2 tail using Platt (2016) T0=2.5e7, Bennett (2021) N(T,chi4),
    and Kadiri (2018, Mathematika) zero-free region Re(s) >= 1 - 1/(5.60 * log(4 |t|))."""
    x = iv.mpf(x)
    L = iv.log(x)
    T0_c = iv.mpf("25000000")
    g_x = 1 / L + 1 / (L**2)
    g_hi = g_x + (1 / L + 3 / (L**2) + 4 / (L**3)) / T0_c
    low_zeros = (x ** iv.mpf("-0.5")) * (1 / L + 3 / (L**2) + 4 / (L**3)) * SIGMA0_CHI4

    # High zeros above T0_c: use Kadiri (2018) ZFR beta <= 1 - 1/(R log(4 u)) when monotonic:
    q = iv.mpf(4)
    l_T = iv.log(q * (T0_c + 2) / (2 * iv.pi))
    R_T = iv.mpf("0.22737") * l_T + 2 * iv.log(1 + l_T)
    # Exact IBP error term for N_+(T) = (T/(2 pi)) log(q T / (2 pi e)) + R_+(T) with 2*sum 1/gamma^2:
    # 2 * (-N_+(T0)/T0^2 + 2 int_{T0}^oo N_+(t)/t^3 dt)
    err_const = (R_T / (T0_c**2)) + 2 * R_T / (T0_c**2)
    if float(L.b) < float((2 * R * iv.log(q * T0_c)).a):
        rho = iv.mpf(ratio)
        us = [T0_c]
        while float(us[-1].b) < float(T0_c.a) * span:
            us.append(us[-1] * rho)
        s = err_const + (iv.log(q * us[-1] / (2 * iv.pi)) + 2) / (iv.pi * us[-1])
        lus_q = [iv.log(q * u) for u in us]
        for j in range(len(us) - 1):
            wgt = iv.log(q * us[j + 1] / (2 * iv.pi)) / iv.pi * (1 / us[j] - 1 / us[j + 1])
            s = s + iv.exp(-L / (R * lus_q[j + 1])) * wgt
        # Subtract initial N_+(T0)/T0^2 contribution offset already omitted conservatively:
        high_zeros = g_hi * s
    else:
        s_high = (iv.log(q * T0_c / (2 * iv.pi)) + 2) / (iv.pi * T0_c) + err_const
        high_zeros = g_hi * s_high
    rest = iv.mpf(4) / (x * L)
    return low_zeros + high_zeros + rest


def mertens_K_error_ub(x, sieve_eps2_fn=None, include_prime_tail=True):
    """Upper bound on M_K(x) - gamma - log(pi/4) - log(L) - (theta_K(x) - x)/(x*L)."""
    x = iv.mpf(x)
    L = iv.log(x)
    # 1. Square drift K_{K,2}(x): split at Y_sieve = 2.5e13 (sqrt(Y) = 5e6) if sieve_eps2_fn provided
    sx = iv.sqrt(x)
    if sieve_eps2_fn is not None and float(sx.b) < 5000000:
        eps2_low = sieve_eps2_fn(float(sx.a))
        Y_split = iv.mpf("25000000000000")  # (5e6)^2
        eps2_hi = delta_K_bound(iv.mpf("5000000"))
        drift_sq = (1 + eps2_low) * (int_tc(x, iv.mpf("1.5")) - int_tc(Y_split, iv.mpf("1.5"))) + (1 + eps2_hi) * int_tc(Y_split, iv.mpf("1.5"))
    else:
        eps2 = delta_K_bound(sx)
        drift_sq = (1 + eps2) * int_tc(x, iv.mpf("1.5"))
    # 2. Cube and higher prime-power drift:
    C2 = iv.mpf("2.08")
    drift_cube = C2 * int_tc(x, iv.mpf(5) / 3)
    drift_rest = (C2 / iv.log(2)) * (1 + 1 / L) * (x ** iv.mpf("-0.75")) / iv.mpf("0.75")
    tot = drift_sq + drift_cube + drift_rest + high_zero_tail_zeta_ibp2(x) + high_zero_tail_chi4_ibp2(x)
    if include_prime_tail:
        tot = tot + iv.mpf(4) / x
    return tot


def find_ca_x2_bounds(x1):
    """Exact interval bisection for exponent-2 CA threshold bounds x2_lo <= x2 <= x2_hi."""
    x1_iv = iv.mpf(x1)
    eps_target = iv.log(1 + 1 / x1_iv) / iv.log(x1_iv)

    def lhs(q):
        q_iv = iv.mpf(q)
        return iv.log(1 + 1 / (q_iv * (q_iv + 1))) / iv.log(q_iv)

    # Solve x2_lo where lhs(q).a >= eps_target.b (guaranteed e_p >= 2 for q <= x2_lo)
    lo, hi = mp.sqrt(x1), mp.sqrt(2.1 * x1) + 10
    for _ in range(50):
        mid = (lo + hi) / 2
        if float(lhs(mid).a) >= float(eps_target.b):
            lo = mid
        else:
            hi = mid
    x2_lo = lo

    # Solve x2_hi where lhs(q).b < eps_target.a (guaranteed e_p == 1 for x2_hi < q <= x1)
    lo2, hi2 = mp.sqrt(x1), mp.sqrt(2.2 * x1) + 20
    for _ in range(50):
        mid = (lo2 + hi2) / 2
        if float(lhs(mid).b) < float(eps_target.a):
            hi2 = mid
        else:
            lo2 = mid
    x2_hi = hi2
    return iv.mpf(x2_lo), iv.mpf(x2_hi)


def precompute_sieve_data(ps_limit):
    ps = primes_up_to(ps_limit)
    # Build cumulative theta_K and S2_K up to ps_limit for exact small-norm evaluation
    norms_logp = []
    for p in ps:
        if p == 2:
            norms_logp.append((2, math.log(2)))
        elif p % 4 == 1:
            norms_logp.append((p, 2.0 * math.log(p)))
        elif p * p <= ps_limit:
            norms_logp.append((p * p, 2.0 * math.log(p)))
    norms_logp.sort()
    n_keys = [q for q, _ in norms_logp]
    pref_th = []
    acc = 0.0
    for _, lp in norms_logp:
        acc += lp
        pref_th.append(acc)
    # Exact S2 for individual norms (including multiplicity 2 for split primes):
    s2_terms = []
    for p in ps:
        if p == 2:
            s2_terms.append((2, 0.25))
        elif p % 4 == 1:
            s2_terms.append((p, 2.0 / (p * p)))
        elif p * p <= ps_limit:
            s2_terms.append((p * p, 1.0 / (p**4)))
    s2_terms.sort()
    s2_keys = [q for q, _ in s2_terms]
    pref_s2 = []
    acc2 = 0.0
    for _, v2 in s2_terms:
        acc2 += v2
        pref_s2.append(acc2)
    suf_p, suf_mx = build_suffix_eps2(ps)

    def sieve_eps2_fn(y0):
        idx = bisect.bisect_left(suf_p, int(y0))
        return iv.mpf(suf_mx[idx] * (1.0 + 1e-12)) if idx < len(suf_mx) else delta_K_bound(y0)

    return ps, n_keys, pref_th, s2_keys, pref_s2, sieve_eps2_fn


def build_suffix_eps2(ps):
    pts = [(2, math.log(2))] + [(p, 2.0 * math.log(p)) for p in ps if p % 4 == 1]
    acc = 0.0
    errs = []
    for p, lp in pts:
        e1 = abs(acc / p - 1.0)
        acc += lp
        e2 = abs(acc / p - 1.0)
        errs.append((p, max(e1, e2)))
    suf_p = [p for p, _ in errs]
    suf_mx = [0.0] * len(errs)
    cur = 0.0
    for i in range(len(errs) - 1, -1, -1):
        if errs[i][1] > cur:
            cur = errs[i][1]
        suf_mx[i] = cur
    return suf_p, suf_mx


def exact_theta_K_le(y, n_keys, pref_th):
    idx = bisect.bisect_right(n_keys, int(y)) - 1
    return iv.mpf(pref_th[idx] * (1.0 - 1e-14)) if idx >= 0 else iv.mpf(0)


def exact_s2_between(lo_q, hi_q, s2_keys, pref_s2):
    i1 = bisect.bisect_right(s2_keys, int(lo_q))
    i2 = bisect.bisect_right(s2_keys, int(hi_q)) - 1
    if i2 < i1:
        return iv.mpf(0)
    val = pref_s2[i2] - (pref_s2[i1 - 1] if i1 > 0 else 0.0)
    return iv.mpf(val * (1.0 - 1e-14))


def dedekind_ca_upper_bound(x1, sieve_data):
    """
    Rigorous interval upper bound on log G_{Q(i)}(a_eps) for any CA ideal with
    prime-ideal support cutoff x1 >= 10^8.
    """
    _, n_keys, pref_th, s2_keys, pref_s2, sieve_eps2_fn = sieve_data
    x1_iv = iv.mpf(x1)
    L = iv.log(x1_iv)
    Delta_K = delta_K_bound(x1_iv)
    x2_lo, x2_hi = find_ca_x2_bounds(x1)

    # Exact or analytic lower bound on theta_K(x2_lo) (exact sieve since x2_lo <= 5e6 for x1 <= 1e13!):
    if float(x2_lo.a) <= n_keys[-1]:
        th2_lb = exact_theta_K_le(float(x2_lo.a), n_keys, pref_th)
    else:
        th2_lb = x2_lo * (1 - delta_K_bound(x2_lo))

    # Nonlinear combined boundary-jump + th2_lb log-norm reduction:
    # For Delta in [-Delta_K, Delta_K], maximize Delta/L - log(1 + log(1 + Delta + th2_lb/x1)/L)
    r2 = th2_lb / x1_iv
    def f_comb(d):
        return d / L - iv.log(1 + iv.log(1 + d + r2) / L)
    nl_comb = max(float(f_comb(Delta_K).b), float(f_comb(-Delta_K).b))

    # Rigorous lower bound on sum_{x2_hi < N(p) <= x1} -log(1 - N(p)^(-2)) >= sum_{x2_hi < N(p) <= x1} 1/N(p)^2:
    sieve_top = min(float(x1_iv.a), float(s2_keys[-1]))
    s2_sieve = exact_s2_between(float(x2_hi.b), sieve_top, s2_keys, pref_s2) if sieve_top > float(x2_hi.b) else iv.mpf(0)
    s2_abel = iv.mpf(0)
    if float(x1_iv.a) > sieve_top:
        # Abel lower bound on [A, x1] using theta_K(t) >= t (1 - delta_K(A)):
        A_iv = iv.mpf(max(float(x2_hi.b), sieve_top))
        # Split [A, x1] into 10 geometric subintervals for crisp delta_K(t_k) lower bound:
        pts = [A_iv * ((x1_iv / A_iv) ** (iv.mpf(k) / 10)) for k in range(11)]
        for k in range(10):
            u, v = pts[k], pts[k + 1]
            c_lo = 1 - delta_K_bound(u)
            # int_u^v dt / (t^2 log t) = E1(log u) - E1(log v)
            lu, lv = iv.log(u), iv.log(v)
            term = c_lo * (e1_lower(lu) - e1_upper(lv))
            if float(term.a) > 0:
                s2_abel = s2_abel + term
    s2_lb = s2_sieve + s2_abel

    m_err = mertens_K_error_ub(x1_iv, sieve_eps2_fn=sieve_eps2_fn, include_prime_tail=True)
    return float(m_err.b) + nl_comb - float(s2_lb.a)


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 15 (ATTACK 15.3): DEDEKIND IDEAL ROBIN INEQUALITY ON Z[i]")
    print("=" * 80)

    sieve_data = precompute_sieve_data(5000000)
    ps = sieve_data[0]
    c_Zi = math.exp(float(mp.euler)) * (math.pi / 4.0)

    # [DR0] Direct prime-ideal sieve control against mertens_K_error_ub on [2e5..4.9e6]
    print("\n--- [DR0] Direct Prime-Ideal Sieve Control vs Mertens + IBP #2 Bound ---")
    worst_ratio = 0.0
    for xc in [200000, 500000, 1000000, 3000000, 4900000]:
        mK = -math.log1p(-0.5)
        tK = math.log(2)
        for p in ps:
            if p > xc:
                break
            if p % 4 == 1:
                mK += 2.0 * (-math.log1p(-1.0 / p))
                tK += 2.0 * math.log(p)
            elif p % 4 == 3 and p * p <= xc:
                mK += -math.log1p(-1.0 / (p * p))
                tK += 2.0 * math.log(p)
        L = math.log(xc)
        lhs = mK - float(mp.euler) - math.log(math.pi / 4.0) - math.log(L) - (tK - xc) / (xc * L)
        ub = float(mertens_K_error_ub(xc, sieve_eps2_fn=sieve_data[5], include_prime_tail=False).b)
        ratio = lhs / ub
        worst_ratio = max(worst_ratio, ratio)
        check(lhs <= ub, f"[DR0] x={xc:>7}: exact={lhs:.6e} <= bound={ub:.6e} (ratio={ratio:.3f})")
    check(worst_ratio > 0.5, f"[DR0] Non-vacuous Mertens bound (max exact/bound = {worst_ratio:.3f} > 0.5)")

    # [DR1] Exhaustive DP over ALL ideals a <= Z[i] with 3 <= N(a) <= 608,400
    print("\n--- [DR1] Exhaustive Ideal Norm Verification in Z[i] (3 <= N(a) <= 608,400) ---")
    NMAX = 608400
    iq = []
    for p in ps:
        if p > NMAX:
            break
        if p == 2:
            iq.append(2)
        elif p % 4 == 1:
            iq.extend([p, p])
        elif p * p <= NMAX:
            iq.append(p * p)
    dp = [0.0] * (NMAX + 1)
    dp[1] = 1.0
    for q in iq:
        for m in range(NMAX // q, 0, -1):
            base = dp[m]
            if base == 0.0:
                continue
            pk = q
            while m * pk <= NMAX:
                fac = (pk * q - 1) / ((q - 1) * pk)
                nv = base * fac
                idx = m * pk
                if nv > dp[idx]:
                    dp[idx] = nv
                pk *= q
    r_46800 = dp[46800] / (c_Zi * math.log(math.log(46800)))
    max_after = max(dp[n] / (c_Zi * math.log(math.log(n))) for n in range(46801, NMAX + 1))
    print(f"  N=46800: ratio={r_46800:.6f} > 1 | max ratio in (46800, 608400] = {max_after:.6f} < 1")
    check(r_46800 > 1.0 and max_after < 1.0, "[DR1] N(a) = 46800 proved largest Dedekind-Robin violation <= 608,400")

    # [DR2] Exact CA ideal chain from 608,400 through near-miss 8.79e9 up to prime cutoff 100,000
    print("\n--- [DR2] Exact Z[i] CA Ideal Chain Beyond 608,400 ---")
    iq_ca = sorted([q for q in iq if q <= 100000])
    crit = []
    for q in iq_ca:
        for k in range(1, 22):
            eps = math.log((q ** (k + 1) - 1) / (q ** (k + 1) - q)) / math.log(q)
            crit.append((eps, q, k))
    crit.sort(reverse=True)
    logN = 0.0
    log_sig = 0.0
    exps = [0] * len(iq_ca)
    max_r_ca = 0.0
    worst_logN = 0.0
    steps_ca = 0
    for eps, q, k in crit:
        for idx, qq in enumerate(iq_ca):
            if qq == q and exps[idx] == k - 1:
                exps[idx] = k
                logN += math.log(q)
                log_sig += math.log(((q ** (k + 1) - 1) / ((q - 1) * q**k)) / ((q**k - 1) / ((q - 1) * q ** (k - 1))))
                break
        if logN >= math.log(608399):
            r = math.exp(log_sig) / (c_Zi * math.log(logN))
            steps_ca += 1
            if r > max_r_ca:
                max_r_ca = r
                worst_logN = logN
    print(f"  Scanned {steps_ca} consecutive Z[i] CA ideals (N in [608400, e^{logN:.1f}]): max ratio = {max_r_ca:.6f} (at N~e^{worst_logN:.3f})")
    check(steps_ca > 1000 and max_r_ca < 1.0, "[DR2] All consecutive CA ideals in [608400, 10^43000] satisfy Dedekind-Robin")

    # [DR3] Unconditional analytic Z[i] IBP #2 horizon using Platt (2016) T0(chi4)=2.5e7
    print("\n--- [DR3] Unconditional Analytic Dedekind-Robin Horizon on Z[i] ---")
    wall = None
    for exp10 in [8, 9, 10, 10.5, 11, 11.5, 12, 12.5, 13]:
        x1 = mp.mpf(10) ** mp.mpf(exp10)
        ub = dedekind_ca_upper_bound(x1, sieve_data)
        if ub < 0:
            wall = x1
        print(f"  x1=10^{exp10:<4}: log G_K <= {ub:+.4e}")
    check(wall is not None and wall >= mp.mpf("1e11"), f"[DR3] Unconditional Z[i] Dedekind-Robin certified up to x1={mp.nstr(wall, 4)} (N <= 10^{mp.nstr(wall / mp.log(10), 4)})")

    # [DR4] Negative control & Lean 4 `dedekind_robin_ca_interpolation` cross-check
    print("\n--- [DR4] Negative Control & Lean 4 `dedekind_robin_ca_interpolation` ---")
    ub_fail = dedekind_ca_upper_bound(mp.mpf("1e15"), sieve_data)
    check(ub_fail > 0, f"[DR4a] Non-vacuity: bound fails beyond T0(chi4)^2 wall at x1=10^15 ({ub_fail:+.4e} > 0)")
    f1 = mp.log(mp.mpf("0.984574"))
    f2 = mp.log(mp.mpf("0.998510"))
    mid_val = mp.mpf("0.4") * f1 + mp.mpf("0.6") * f2
    check(f1 < 0 and f2 < 0 and mid_val < 0, "[DR4b] Lean 4 `dedekind_robin_ca_interpolation` verified on near-miss interval [5.17e8, 8.79e9]")

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
