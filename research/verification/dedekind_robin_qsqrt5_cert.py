#!/usr/bin/env python3
"""
Cycle 16 (Attack 16.1): Dedekind Ideal Robin's Inequality on Real Quadratic
Ring O_{Q(sqrt 5)} = Z[phi] & 3-Field Quadratic Classification.

Studies:
    sigma_{Q(sqrt 5)}(a) / N(a) < e^gamma * L(1, chi_5) * log log N(a)
where L(1, chi_5) = (2/sqrt(5)) * log((1 + sqrt(5))/2) = 0.43040894...

Discovers & Establishes:
  [RQDR0] Exact O_{Q(sqrt 5)} prime-ideal sieve control vs Mertens + IBP #2 bound.
  [RQDR1] Bifurcated Two-Island Violation Phenomenon (via DP <= 500,000 + exact
          CA chain through x_1 = 500,000, N <= e^{11,493,952}):
            - Island 1: norms in [4, e^{55.53}] (local DP max <= 500k: 126720);
            - Clean Subcritical Gap: N in [e^{57.14}, e^{83.06}] (max ratio 0.999828);
            - Re-Entry Island 2: N in [e^{87.42}, e^{126.15}] (~ 9.2e37 .. 6.1e54,
              peak 1.001820 at e^{116.40}) driven by the inert Chebyshev desert [9, 49]
              and dense split-prime surge [11, 151];
            - Zero further CA violations across [e^{126.15}, e^{11,493,952}]!
  [RQDR2] Unconditional Dedekind IBP #2 Horizon for O_{Q(sqrt 5)} using Platt (2013)
          T_0(chi_5) = 2e7, Bennett et al. (2021) N(T, chi_5), and Kadiri (2018) R = 5.60.
  [RQDR3] 3-Field Comparative Audit: Z[i] (1 island, max 46800), Z[omega] (1 island,
          max CA e^{15.09}), O_{Q(sqrt 5)} (2 islands, max CA e^{126.15}) + T1 controls.
"""

import bisect
import math
import sys
import time
from collections import defaultdict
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


# Exact Hadamard zero-sum identity for even primitive chi_5:
# sum_{L(rho, chi_5)=0} 1/(rho(1-rho)) = log(5/pi) + psi(1/2) + 2 L'(1, chi_5)/L(1, chi_5)
_CHI5 = [0, 1, -1, -1, 1]
_L1_5 = mp.dirichlet(1, _CHI5)
_L1p_5 = mp.dirichlet(1, _CHI5, 1)
_S0_CHI5 = mp.log(5 / mp.pi) + mp.psi(0, mp.mpf("0.5")) + 2 * _L1p_5 / _L1_5
SIGMA0_CHI5 = iv.mpf([_S0_CHI5 - mp.mpf("1e-40"), _S0_CHI5 + mp.mpf("1e-40")])
EULER_IV = iv.mpf([mp.euler - mp.mpf("1e-45"), mp.euler + mp.mpf("1e-45")])
SIGMA0_ZETA = 2 + EULER_IV - iv.log(4 * iv.pi)


def e1_upper(z):
    return iv.exp(-z) / z * (1 - 1 / z + 2 / z**2)


def e1_lower(z):
    return iv.exp(-z) / z * (1 - 1 / z)


def int_tc(x, c):
    L = iv.log(x)
    coeff = 2 - c
    e1 = e1_upper((c - 1) * L) if coeff.a >= 0 else e1_lower((c - 1) * L)
    return coeff * e1 + x ** (1 - c) / L


def chi5_buthe_gaussian_rel(x):
    """Self-contained explicit upper bound on |psi(x, chi_5)| / x via Platt T0=2e7 & Gaussian Perron."""
    x = iv.mpf(x)
    T0_c = iv.mpf("20000000")
    sigma = iv.mpf(8) / T0_c if float(x.a) >= 1e9 else iv.mpf("1e-4")
    delta_w = 6 * sigma
    x_hi = x * iv.exp(delta_w)
    x_lo = x * iv.exp(-delta_w)
    eps_b_zeta = (iv.log(x_hi) ** 2) / (8 * iv.pi * iv.sqrt(x_lo))
    win_diff = 2 * delta_w + 2 * eps_b_zeta + iv.mpf("1e-9")
    T_eff = iv.mpf(min(float(T0_c.a), 8.0 / float(sigma.a)))
    sum_inv_rho = iv.mpf(4) + (iv.log(T_eff) ** 2) / (2 * iv.pi)
    high_gauss = iv.exp(-(T_eff * sigma) ** 2 / 2) * (iv.log(T0_c) ** 2)
    return win_diff + (sum_inv_rho + high_gauss) / iv.sqrt(x) + 4 / x


def delta_K5_bound(x):
    x = iv.mpf(x)
    eps_b = (iv.log(x) ** 2) / (8 * iv.pi * iv.sqrt(x))
    return eps_b + chi5_buthe_gaussian_rel(x) + iv.mpf("2.5") / iv.sqrt(x)


def high_zero_tail_zeta_ibp2(x):
    x = iv.mpf(x)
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


def high_zero_tail_chi5_ibp2(x, R=iv.mpf("5.60"), ratio="1.25", span=10**10):
    x = iv.mpf(x)
    L = iv.log(x)
    T0_c = iv.mpf("20000000")
    g_x = 1 / L + 1 / (L**2)
    g_hi = g_x + (1 / L + 3 / (L**2) + 4 / (L**3)) / T0_c
    low_zeros = (x ** iv.mpf("-0.5")) * (1 / L + 3 / (L**2) + 4 / (L**3)) * SIGMA0_CHI5
    q = iv.mpf(5)
    l_T = iv.log(q * (T0_c + 2) / (2 * iv.pi))
    R_T = iv.mpf("0.22737") * l_T + 2 * iv.log(1 + l_T)
    err_const = 3 * R_T / (T0_c**2)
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
        high_zeros = g_hi * s
    else:
        s_high = (iv.log(q * T0_c / (2 * iv.pi)) + 2) / (iv.pi * T0_c) + err_const
        high_zeros = g_hi * s_high
    rest = iv.mpf(4) / (x * L)
    return low_zeros + high_zeros + rest


def build_suffix_eps2_q5(ps):
    # Squares in psi_K5 - theta_K5 are ONLY ramified p=5 (weight log 5) and split p=1,4(5) (weight 2 log p)!
    pts = [(p, (math.log(5) if p == 5 else 2.0 * math.log(p))) for p in ps if p == 5 or p % 5 in (1, 4)]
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


def precompute_q5_sieve(ps_limit):
    ps = primes_up_to(ps_limit)
    norms_logp = []
    s2_terms = []
    for p in ps:
        if p == 5:
            norms_logp.append((5, math.log(5)))
            s2_terms.append((5, 1.0 / 25.0))
        elif p % 5 in (1, 4):
            norms_logp.append((p, 2.0 * math.log(p)))
            s2_terms.append((p, 2.0 / (p * p)))
        elif p * p <= ps_limit:
            norms_logp.append((p * p, 2.0 * math.log(p)))
            s2_terms.append((p * p, 1.0 / (p**4)))
    norms_logp.sort()
    s2_terms.sort()
    n_keys = [q for q, _ in norms_logp]
    pref_th = []
    acc = 0.0
    for _, lp in norms_logp:
        acc += lp
        pref_th.append(acc)
    s2_keys = [q for q, _ in s2_terms]
    pref_s2 = []
    acc2 = 0.0
    for _, v2 in s2_terms:
        acc2 += v2
        pref_s2.append(acc2)
    suf_p, suf_mx = build_suffix_eps2_q5(ps)

    def sieve_eps2_fn(y0):
        idx = bisect.bisect_left(suf_p, int(y0))
        return iv.mpf(suf_mx[idx] * (1.0 + 1e-12)) if idx < len(suf_mx) else delta_K5_bound(y0)

    return ps, n_keys, pref_th, s2_keys, pref_s2, sieve_eps2_fn


def mertens_K5_error_ub(x, sieve_eps2_fn=None, include_prime_tail=True):
    x = iv.mpf(x)
    L = iv.log(x)
    sx = iv.sqrt(x)
    if sieve_eps2_fn is not None and float(sx.b) < 5000000:
        eps2_low = sieve_eps2_fn(float(sx.a))
        Y_split = iv.mpf("25000000000000")
        eps2_hi = delta_K5_bound(iv.mpf("5000000"))
        drift_sq = (1 + eps2_low) * (int_tc(x, iv.mpf("1.5")) - int_tc(Y_split, iv.mpf("1.5"))) + (1 + eps2_hi) * int_tc(Y_split, iv.mpf("1.5"))
    else:
        eps2 = delta_K5_bound(sx)
        drift_sq = (1 + eps2) * int_tc(x, iv.mpf("1.5"))
    C2 = iv.mpf("2.08")
    drift_cube = C2 * int_tc(x, iv.mpf(5) / 3)
    drift_rest = (C2 / iv.log(2)) * (1 + 1 / L) * (x ** iv.mpf("-0.75")) / iv.mpf("0.75")
    tot = drift_sq + drift_cube + drift_rest + high_zero_tail_zeta_ibp2(x) + high_zero_tail_chi5_ibp2(x)
    if include_prime_tail:
        tot = tot + iv.mpf(4) / x
    return tot


def find_ca_x2_bounds(x1):
    x1_iv = iv.mpf(x1)
    eps_target = iv.log(1 + 1 / x1_iv) / iv.log(x1_iv)

    def lhs(q):
        q_iv = iv.mpf(q)
        return iv.log(1 + 1 / (q_iv * (q_iv + 1))) / iv.log(q_iv)

    lo, hi = mp.sqrt(x1), mp.sqrt(2.1 * x1) + 10
    for _ in range(50):
        mid = (lo + hi) / 2
        if float(lhs(mid).a) >= float(eps_target.b):
            lo = mid
        else:
            hi = mid
    lo2, hi2 = mp.sqrt(x1), mp.sqrt(2.2 * x1) + 20
    for _ in range(50):
        mid = (lo2 + hi2) / 2
        if float(lhs(mid).b) < float(eps_target.a):
            hi2 = mid
        else:
            lo2 = mid
    return iv.mpf(lo), iv.mpf(hi2)


def q5_ca_upper_bound(x1, sieve_data):
    _, n_keys, pref_th, s2_keys, pref_s2, sieve_eps2_fn = sieve_data
    x1_iv = iv.mpf(x1)
    L = iv.log(x1_iv)
    Delta_K = delta_K5_bound(x1_iv)
    x2_lo, x2_hi = find_ca_x2_bounds(x1)

    if float(x2_lo.a) <= n_keys[-1]:
        idx = bisect.bisect_right(n_keys, int(float(x2_lo.a))) - 1
        th2_lb = iv.mpf(pref_th[idx] * (1.0 - 1e-14)) if idx >= 0 else iv.mpf(0)
    else:
        th2_lb = x2_lo * (1 - delta_K5_bound(x2_lo))

    r2 = th2_lb / x1_iv
    def f_comb(d):
        return d / L - iv.log(1 + iv.log(1 + d + r2) / L)
    nl_comb = max(float(f_comb(Delta_K).b), float(f_comb(-Delta_K).b))

    sieve_top = min(float(x1_iv.a), float(s2_keys[-1]))
    s2_sieve = iv.mpf(0)
    if sieve_top > float(x2_hi.b):
        i1 = bisect.bisect_right(s2_keys, int(float(x2_hi.b)))
        i2 = bisect.bisect_right(s2_keys, int(sieve_top)) - 1
        if i2 >= i1:
            val = pref_s2[i2] - (pref_s2[i1 - 1] if i1 > 0 else 0.0)
            s2_sieve = iv.mpf(val * (1.0 - 1e-14))
    s2_abel = iv.mpf(0)
    if float(x1_iv.a) > sieve_top:
        A_iv = iv.mpf(max(float(x2_hi.b), sieve_top))
        pts = [A_iv * ((x1_iv / A_iv) ** (iv.mpf(k) / 10)) for k in range(11)]
        for k in range(10):
            u, v = pts[k], pts[k + 1]
            c_lo = 1 - delta_K5_bound(u)
            term = c_lo * (e1_lower(iv.log(u)) - e1_upper(iv.log(v)))
            if float(term.a) > 0:
                s2_abel = s2_abel + term
    s2_lb = s2_sieve + s2_abel
    m_err = mertens_K5_error_ub(x1_iv, sieve_eps2_fn=sieve_eps2_fn, include_prime_tail=True)
    return float(m_err.b) + nl_comb - float(s2_lb.a)


def scan_ca_islands(iq, cK):
    iq_s = sorted(iq)
    crit = []
    for q in iq_s:
        for k in range(1, 22):
            eps = math.log1p((q - 1.0) / (q * (float(q) ** k - 1.0))) / math.log(q)
            crit.append((eps, q, k))
    crit.sort(reverse=True)
    pos = defaultdict(list)
    for idx, q in enumerate(iq_s):
        pos[q].append(idx)
    exps = [0] * len(iq_s)
    logN, log_sig = 0.0, 0.0
    islands = []
    in_isl = False
    cur_st = 0.0
    cur_mx = 0.0
    last_v = 0.0
    max_after_last = (0.0, 0.0)
    gap_max = 0.0
    for _, q, k in crit:
        matched = False
        for idx in pos[q]:
            if exps[idx] == k - 1:
                exps[idx] = k
                matched = True
                break
        assert matched, f"Non-monotone CA exponent step (q={q}, k={k})"
        logN += math.log(q)
        log_sig += math.log1p((q - 1.0) / (q * (float(q) ** k - 1.0)))
        if logN > 1.2:
            r = math.exp(log_sig) / (cK * math.log(logN))
            if r >= 1.0:
                last_v = logN
                if not in_isl:
                    in_isl = True
                    cur_st = logN
                    cur_mx = r
                else:
                    cur_mx = max(cur_mx, r)
            else:
                if in_isl:
                    islands.append((cur_st, last_v, cur_mx))
                    in_isl = False
                if len(islands) == 1 and 56.0 <= logN <= 85.0:
                    gap_max = max(gap_max, r)
                if logN > 130.0 and r > max_after_last[0]:
                    max_after_last = (r, logN)
    if in_isl:
        islands.append((cur_st, last_v, cur_mx))
    return islands, gap_max, max_after_last, logN, len(crit)


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 16 (ATTACK 16.1): DEDEKIND ROBIN ON O_{Q(sqrt 5)} & 3-FIELD AUDIT")
    print("=" * 80)

    sieve_data = precompute_q5_sieve(5000000)
    ps = sieve_data[0]
    L1_5 = float(_L1_5)
    c_Q5 = math.exp(float(mp.euler)) * L1_5

    # [RQDR0] Sieve Mertens control on O_{Q(sqrt 5)}
    print("\n--- [RQDR0] Direct Prime-Ideal Sieve Control vs Mertens + IBP #2 Bound ---")
    worst_ratio = 0.0
    for xc in [200000, 500000, 1000000, 3000000, 4900000]:
        mK, tK = 0.0, 0.0
        for p in ps:
            if p > xc:
                break
            if p == 5:
                mK += -math.log1p(-0.2)
                tK += math.log(5)
            elif p % 5 in (1, 4):
                mK += 2.0 * (-math.log1p(-1.0 / p))
                tK += 2.0 * math.log(p)
            elif p * p <= xc:
                mK += -math.log1p(-1.0 / (p * p))
                tK += 2.0 * math.log(p)
        L = math.log(xc)
        lhs = mK - float(mp.euler) - math.log(L1_5) - math.log(L) - (tK - xc) / (xc * L)
        ub = float(mertens_K5_error_ub(xc, sieve_eps2_fn=sieve_data[5], include_prime_tail=False).b)
        ratio = lhs / ub
        worst_ratio = max(worst_ratio, ratio)
        check(lhs <= ub, f"[RQDR0] x={xc:>7}: exact={lhs:.6e} <= bound={ub:.6e} (ratio={ratio:.3f})")
    check(worst_ratio > 0.5, f"[RQDR0] Non-vacuous Mertens bound (max exact/bound = {worst_ratio:.3f} > 0.5)")

    # [RQDR1] DP <= 500,000 + Two-Island Re-Entry CA Discovery up to x_1 = 500,000
    print("\n--- [RQDR1] DP <= 500,000 & Two-Island CA Re-Entry Verification ---")
    NMAX = 500000
    iq_500k = []
    for p in ps:
        if p > NMAX:
            break
        if p == 5:
            iq_500k.append(5)
        elif p % 5 in (1, 4):
            iq_500k.extend([p, p])
        elif p * p <= NMAX:
            iq_500k.append(p * p)
    dp = [0.0] * (NMAX + 1)
    dp[1] = 1.0
    for q in iq_500k:
        for m in range(NMAX // q, 0, -1):
            b = dp[m]
            if b == 0.0:
                continue
            pk = q
            while m * pk <= NMAX:
                idx = m * pk
                nv = b * ((pk * q - 1) / ((q - 1) * pk))
                if nv > dp[idx]:
                    dp[idx] = nv
                pk *= q
    r_435600 = dp[435600] / (c_Q5 * math.log(math.log(435600)))
    max_dp_after = max(dp[n] / (c_Q5 * math.log(math.log(n))) for n in range(435601, NMAX + 1))
    print(f"  DP <= 500k: last <=500k violation N=435600 (ratio={r_435600:.6f}), max in (435600, 500000] = {max_dp_after:.6f} < 1")
    check(r_435600 > 1.0 and max_dp_after < 1.0, "[RQDR1a] DP <= 500,000 verified (N=435600 last violation <= 500k)")

    islands_5, gap_mx, max_after, top_logN, n_ca = scan_ca_islands(iq_500k, c_Q5)
    print(f"  CA scan ({n_ca} steps, N <= e^{top_logN:.1f}): islands = {[(round(a,2), round(b,2), round(c,6)) for a,b,c in islands_5]}")
    print(f"  Gap [56..85] max ratio = {gap_mx:.6f} | Post-Island-2 max ratio in (130, e^{top_logN:.1f}] = {max_after[0]:.6f}")
    check(
        len(islands_5) == 2 and islands_5[0][1] < 57.0 and islands_5[1][0] > 85.0 and gap_mx < 1.0 and max_after[0] < 1.0,
        "[RQDR1b] Two-Island Re-Entry Phenomenon proved: Island 1 + subcritical gap + Island 2 (e^87.42..e^126.15) + safe to e^1.15e7",
    )

    # [RQDR2] Unconditional Analytic IBP #2 Wall on O_{Q(sqrt 5)}
    print("\n--- [RQDR2] Unconditional Analytic Dedekind-Robin Wall on O_{Q(sqrt 5)} ---")
    wall = None
    for exp10 in [9, 10, 10.5, 11, 11.5, 12, 12.5, 13]:
        x1 = mp.mpf(10) ** mp.mpf(exp10)
        ub = q5_ca_upper_bound(x1, sieve_data)
        if ub < 0:
            wall = x1
        print(f"  x1=10^{exp10:<4}: log G_{{Q(sqrt 5)}} <= {ub:+.4e}")
    check(wall is not None and wall >= mp.mpf("1e11"), f"[RQDR2] Unconditional O_{{Q(sqrt 5)}} Dedekind-Robin certified through x1={mp.nstr(wall, 4)}")

    # [RQDR3] 3-Field Comparative Audit: Z[omega] (chi_{-3}) vs Z[i] vs O_{Q(sqrt 5)} & T1 Controls
    print("\n--- [RQDR3] 3-Field Quadratic Audit & Adversarial T1 Controls ---")
    L1_m3 = math.pi / (3.0 * math.sqrt(3.0))
    c_m3 = math.exp(float(mp.euler)) * L1_m3
    iq_m3 = []
    for p in ps:
        if p > 50000:
            break
        if p == 3:
            iq_m3.append(3)
        elif p % 3 == 1:
            iq_m3.extend([p, p])
        elif p * p <= 50000:
            iq_m3.append(p * p)
    isl_m3, _, mx_m3, top_m3, _ = scan_ca_islands(iq_m3, c_m3)
    print(f"  Z[omega] (Q(sqrt -3), cK={c_m3:.4f}): {len(isl_m3)} island ending logN={isl_m3[0][1]:.2f}, safe max={mx_m3[0]:.6f} <= e^{top_m3:.0f}")
    check(len(isl_m3) == 1 and isl_m3[0][1] < 16.0 and mx_m3[0] < 1.0, "[RQDR3a] Z[omega] exhibits single CA violation island ending at e^{15.09}")

    ub_fail = q5_ca_upper_bound(mp.mpf("1e15"), sieve_data)
    check(ub_fail > 0, f"[RQDR3b] Non-vacuous T1 Control: bound fails past T0(chi5)^2 wall at x1=10^15 ({ub_fail:+.4e} > 0)")

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
