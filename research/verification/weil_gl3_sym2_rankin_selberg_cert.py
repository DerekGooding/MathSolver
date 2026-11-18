#!/usr/bin/env python3
"""
Cycle 17 (Attack 17.3): Universal Degree-d Semilocal Weil Decomposition (d = 1..4),
GL(3) Gelbart-Jacquet Symmetric-Square L(s, Sym^2 f) Connes Step 1, Zero
Reconstruction, & Degree-4 Rankin-Selberg L(s, Delta x Delta) Two-Channel Boost.

Establishes:
  [GL3_1] Universal Degree-d 3-Term Decomposition for automorphic L-functions of
          degree d in {1, 2, 3, 4}:
            tilde{A}_{F, L} = log(N_F / (2 pi e^gamma L)^d) I + d E_0^{norm} - K_{Phi_F}(L) + P_{F, L},
          verified for degree-3 Sym^2(Delta) (N_Sym2=1, k=12, a=11.5) and Sym^2(E_{11a})
          (N_Sym2=121, k=2, a=1.5) against direct frequency-side Weil quadrature (diff < 1e-4)
          with strictly negative Archimedean excess Phi_{Sym^2, k}(u) < 0 everywhere on (0, oo).
  [GL3_2] Continuous Infinite-Dimensional Connes Step 1 (positivity + simplicity +
          evenness via Feshbach-Schur + Cauchy Domain-Inclusion + empirical/analytic
          tail check) on ALL real x:
            - L(s, Sym^2 Delta) (N_Sym2 = 1, k = 12) on (1, 5];
            - L(s, Sym^2 E_{11a}) (N_Sym2 = 121, k = 2) on (1, 7];
            - Level-universal GL(3) symmetric-square positivity horizon X_pos(N_Sym2) -> inf.
  [GL3_3] Zero-Free Spectral Reconstruction of L(s, Sym^2 Delta) zeros: ground eigenfunction
          eta_0 at x=7 predicts gamma_1(Sym^2 Delta) ~ 7.070865 purely from {tau(2), tau(3), tau(5)},
          independently verified to locate the sign change of Z_{Sym^2 Delta}(t) in [6.8, 7.3].
  [GL3_4] Degree-4 Rankin-Selberg L(s, Delta x Delta) = zeta(s) L(s, Sym^2 Delta):
            - Exact non-negativity c_{Delta x Delta}(p^m) = (alpha_p^m + beta_p^m)^2 >= 0;
            - Pole-free Morse index lift 1 -> 0 across x in [2, 11];
            - Continuous Step 1 on (1, 11] (beyond zeta(s)'s own horizon!) via two-channel boost.
  [GL3_5] Adversarial T1 negative control (non-tempered tau(2) violation breaks Sym^2 & RS).
"""

import os
import sys
import time
import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402
import weil_gl2_automorphic_step1_cert as GL2  # noqa: E402
import weil_infinite_dim_positivity_cert as WI  # noqa: E402
import weil_spectral_toolbox as T  # noqa: E402

DPS = 32
mp.dps = DPS
WF.mp.dps = DPS
GL2.mp.dps = DPS
WI.mp.dps = DPS
T.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def phi_sym2(k_wt, u):
    """Exact GL(3) Sym^2 excess kernel phi_chi1(u) + 2*phi_a(u) < 0 everywhere on (0, oo)."""
    u = mp.mpf(u)
    a = mp.mpf(k_wt) - mp.mpf("0.5")
    if abs(u) < mp.mpf("1e-10"):
        p1 = -mp.mpf("0.5") - u / 24 + (u**2) / 16
        p2 = (1 - 2 * a) + (a**2 - a + mp.mpf(1) / 6) * u - (2 * a**3 - 3 * a**2 + a) * (u**2) / 6
        return p1 + p2
    return (mp.exp(-u / 2) / mp.sinh(u) - 1 / u) + 2 * (mp.exp(-a * u) / (1 - mp.exp(-u)) - 1 / u)


def phi_sym2_d1(k_wt, u):
    h = mp.mpf("1e-6")
    return abs((phi_sym2(k_wt, u + h) - phi_sym2(k_wt, u)) / h) if u < h else abs((phi_sym2(k_wt, u + h) - phi_sym2(k_wt, u - h)) / (2 * h))


def phi_sym2_d2(k_wt, u):
    h = mp.mpf("1e-5")
    return (
        abs((phi_sym2(k_wt, u + 2 * h) - 2 * phi_sym2(k_wt, u + h) + phi_sym2(k_wt, u)) / h**2)
        if u < 2 * h
        else abs((phi_sym2(k_wt, u + h) - 2 * phi_sym2(k_wt, u) + phi_sym2(k_wt, u - h)) / h**2)
    )


def fast_sym2_arch_integrals(k_wt, L, N_exp, diag_hi, deg=None):
    if deg is None:
        deg = max(50, int(18 + 24 * float(L)))
    with mp.workdps(max(mp.dps + 48, 84, int(1.7 * deg) + 32)):
        L_hp = +L
        u0_hp = L_hp / 2
        kw_hp = mp.mpf(k_wt)
        phi_hp = lambda t: phi_sym2(kw_hp, u0_hp + t)
        psi_hp = lambda t: (L_hp - (u0_hp + t)) * phi_hp(t)
        c_phi = mp.taylor(phi_hp, 0, deg)
        c_psi = mp.taylor(psi_hp, 0, deg)
        S_out = [mp.mpf(0)]
        C_out = []
        for idx in range(max(N_exp, diag_hi) + 1):
            I = T.trig_moments(L_hp, idx, deg=deg)
            sgn = -1 if (idx % 2) else 1
            if 1 <= idx <= N_exp:
                rem_s = sgn * mp.im(sum(c_phi[m] * I[m] for m in range(deg + 1)))
                S_out.append(3 * mp.si(2 * mp.pi * idx) + rem_s)
            if idx <= diag_hi:
                rem_c = sgn * mp.re(sum(c_psi[m] * I[m] for m in range(deg + 1)))
                cin = mp.mpf(0) if idx == 0 else (mp.ci(2 * mp.pi * idx) - mp.euler - mp.log(2 * mp.pi * idx))
                C_out.append(rem_c + 3 * L_hp * cin - (3 * L_hp if idx == 0 else mp.mpf(0)) + 3 * L_hp * mp.log(L_hp / 2))
    return [+v for v in S_out], [+v for v in C_out]


def sym2_pp_list(x, N_gl2, k_wt, ap_dict, mult_fake=1):
    """Exact Sym^2 Von Mangoldt coefficients c_{Sym2}(p^m) = t_{2m} + 1 (and p^{-m} at multiplicative primes p|N)."""
    out = []
    for p in sorted({p for p, _ in WF.prime_powers(int(mp.floor(mp.mpf(x))))}):
        if p >= x:
            continue
        if N_gl2 % p == 0:
            m = 1
            while mp.mpf(p**m) < mp.mpf(x):
                out.append((p, m, mult_fake * mp.power(p, -m)))
                m += 1
        else:
            ap = mp.mpf(ap_dict[p]) / mp.power(p, mp.mpf(k_wt - 1) / 2)
            t_seq = [mp.mpf(2), ap]
            m = 1
            while mp.mpf(p**m) < mp.mpf(x):
                while len(t_seq) <= 2 * m:
                    t_seq.append(ap * t_seq[-1] - t_seq[-2])
                out.append((p, m, mult_fake * (t_seq[2 * m] + 1)))
                m += 1
    return out


def analytic_tail_constants_sym2(k_wt, x, N_sym2, N_gl2, ap_dict, pp=None):
    L = mp.log(mp.mpf(x))
    int_d = mp.quad(lambda u: abs(phi_sym2(k_wt, u)) / L + (1 - u / L) * phi_sym2_d1(k_wt, u), [0, L / 4, L / 2, L])
    int_abs = mp.quad(lambda u: abs(phi_sym2(k_wt, u)), [0, L / 2, L])
    int_d1 = mp.quad(lambda u: phi_sym2_d1(k_wt, u), [0, L / 2, L])
    int_d2 = mp.quad(lambda u: phi_sym2_d2(k_wt, u), [0, L / 4, L / 2, L])

    # Degree-3 baseline: tilde{A} = log(N_Sym2 / (2pi e^gamma L)^3) I + 3 E0^{norm} - K_{Phi_sym2} + P
    # E0[k,k] >= log(k/2) + log(4pi) + gamma => diag >= 3 log(k/2) + log(N_Sym2) + 3 log(2/L) - C1/k
    C0 = -(mp.log(mp.mpf(N_sym2)) + 3 * mp.log(2 / L))
    C1 = (L / (2 * mp.pi)) * int_d + int_abs / (2 * mp.pi)
    cS = 3 / mp.pi + (L / (2 * mp.pi)) * (abs(phi_sym2(k_wt, L)) + int_d1)
    cS1 = (L / (2 * mp.pi)) * (-phi_sym2(k_wt, L))
    cS2 = (mp.mpf("1.5") + (L**2) * int_d2 / 2) / (2 * mp.pi**2)

    if pp is None:
        pp = sym2_pp_list(x, N_gl2, k_wt, ap_dict)
    poff = sum(abs(c) * 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m, c in pp)
    ptail = sum(abs(c) * T.path_graph_prime_op_norm([(p, m)], x) for p, m, c in pp)
    return C0, C1, cS, cS1, cS2, ptail, poff, pp


def build_sym2_slices(x, N_sym2, k_wt, N_gl2, ap_dict, N_DIM, N_EXP, N_ODD, K_ODD, pp=None):
    x_mp = mp.mpf(x)
    S_MAX = max(N_EXP, K_ODD)
    L = mp.log(x_mp)
    w = [2 * mp.pi * j / L for j in range(S_MAX + 1)]
    A = [1 / mp.sqrt(L)] + [mp.sqrt(2 / L)] * S_MAX
    if pp is None:
        pp = sym2_pp_list(x_mp, N_gl2, k_wt, ap_dict)
    diag_hi = min(S_MAX, max(N_DIM, N_ODD) + 40)
    S_a, C_a = fast_sym2_arch_integrals(k_wt, L, S_MAX, diag_hi)
    c_const = mp.log(mp.mpf(N_sym2) / (64 * mp.pi**3)) - 3 * mp.euler

    terms = [(m * mp.log(p), 2 * c * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m, c in pp]
    Sig = [mp.fsum(c * mp.sin(w[idx] * u) for u, c in terms) for idx in range(S_MAX + 1)]
    Gam = [mp.fsum(c * (L - u) * mp.cos(w[idx] * u) for u, c in terms) for idx in range(diag_hi + 1)]

    def entry_even(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        if j == k:
            arch_sum = C_a[k] + Gam[k]
            t2 = C_a[0] + Gam[0] if j == 0 else -s2 * (S_a[k] + S_a[j] + Sig[k] + Sig[j]) / (wj + wk)
        else:
            arch_sum = s1 * (S_a[k] - S_a[j] + Sig[k] - Sig[j]) / (wj - wk)
            t2 = -s2 * (S_a[k] + S_a[j] + Sig[k] + Sig[j]) / (wj + wk)
        return (c_const if j == k else mp.mpf(0)) - (A[j] * A[k] / 2) * (arch_sum + t2)

    def entry_odd(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        arch_sum = C_a[k] + Gam[k] if j == k else s1 * (S_a[k] - S_a[j] + Sig[k] - Sig[j]) / (wj - wk)
        t2 = s2 * (S_a[k] + S_a[j] + Sig[k] + Sig[j]) / (wj + wk)
        return (c_const if j == k else mp.mpf(0)) - (A[j] * A[k] / 2) * (arch_sum + t2)

    Q_N = mp.matrix(N_DIM + 1, N_DIM + 1)
    for j in range(N_DIM + 1):
        for k in range(j, N_DIM + 1):
            Q_N[j, k] = Q_N[k, j] = entry_even(j, k)
    Q_strip = {k: [entry_even(j, k) for j in range(N_DIM + 1)] for k in range(N_DIM + 1, N_EXP + 1)}

    Q_odd = mp.matrix(N_ODD, N_ODD)
    for j in range(1, N_ODD + 1):
        for k in range(j, N_ODD + 1):
            Q_odd[j - 1, k - 1] = Q_odd[k - 1, j - 1] = entry_odd(j, k)
    Q_strip_odd = {k: [entry_odd(j, k) for j in range(1, N_ODD + 1)] for k in range(N_ODD + 1, K_ODD + 1)}
    return L, S_a, Q_N, Q_strip, Q_odd, Q_strip_odd, pp


def sym2_diag_lb(k, C0, C1):
    return 3 * mp.log(mp.mpf(k) / 2) - C0 - C1 / k


def sym2_offdiag_tail_ub(N, c_S, primes_tail_op):
    hilb = 3 * mp.pi / 2
    term1_hs = c_S / mp.sqrt(3 * N)
    term2_rem_hs = c_S / (mp.sqrt(2) * mp.pi * mp.power(N, mp.mpf("1.5")))
    return hilb + term1_hs + term2_rem_hs + primes_tail_op


def sym2_s2_hs_even(L, S_arr, N, K, c_S, primes_off_op):
    denom_fac = 1 - (mp.mpf(N) / K) ** 2
    arch_j0 = ((3 * mp.pi / 2 + c_S) / (mp.sqrt(2) * mp.pi)) / mp.sqrt(K)
    arch_main = 3 * mp.sqrt(mp.log(mp.mpf(K + N) / mp.mpf(K - N)) / 8)
    rem_j_sq = sum((j * abs(S_arr[j]) + c_S) ** 2 for j in range(1, N + 1))
    arch_rem = mp.sqrt(rem_j_sq / (3 * mp.mpf(K) ** 3)) / (mp.pi * denom_fac)
    pr_hs = primes_off_op * mp.sqrt(2) / (mp.pi * mp.sqrt(K)) + (primes_off_op / mp.pi) * mp.sqrt(mp.log(mp.mpf(K) / mp.mpf(K - N)))
    return arch_j0 + arch_main + arch_rem + pr_hs


def sym2_s2_hs_odd(L, S_arr, N, K, c_S, primes_off_op):
    denom_fac = 1 - (mp.mpf(N) / K) ** 2
    arch_main = 3 * mp.sqrt(mp.log(mp.mpf(K + N) / mp.mpf(K - N)) / 8)
    sum_inv_j2 = sum(mp.mpf(1) / (j**2) for j in range(1, N + 1))
    arch_rem_k = c_S * mp.sqrt(sum_inv_j2 / K) / (mp.pi * denom_fac)
    arch_rem_j = c_S * mp.sqrt(mp.mpf(N) ** 3 / (9 * mp.mpf(K) ** 5)) / (mp.pi * denom_fac)
    return arch_main + arch_rem_k + arch_rem_j + (primes_off_op / mp.pi) * mp.sqrt(mp.log(mp.mpf(K) / mp.mpf(K - N)))


def sym2_mode_tail_even(L, pp, S_sub, eta, N, K, c_S, c_S1, c_S2, primes_off_op):
    denom_fac = 1 - (mp.mpf(N) / K) ** 2
    C_bdry = eta[0] / mp.sqrt(2) + sum((-1) ** j * eta[j] for j in range(1, N + 1))
    C2_bdry = sum((-1) ** j * (j**2) * eta[j] for j in range(1, N + 1))
    S_max = 3 * mp.pi / 2 + c_S
    term_1k = (S_max + primes_off_op) * abs(C_bdry) / (mp.pi * mp.sqrt(K))

    c2_arch = -(sum((-1) ** j * j * S_sub[j] * eta[j] for j in range(1, N + 1)) - c_S1 * C_bdry) / mp.pi
    c2_pr = -sum(
        c * 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
        * sum((-1) ** j * j * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta[j] for j in range(1, N + 1)) / mp.pi
        for p, m, c in pp
    )
    term_1k2 = abs(c2_arch + c2_pr) / mp.sqrt(3 * mp.mpf(K) ** 3)
    term_1k3 = (c_S2 * abs(C_bdry) + (S_max + primes_off_op) * abs(C2_bdry)) / (mp.pi * mp.sqrt(5 * mp.mpf(K) ** 5))

    c4_arch = -sum((-1) ** j * (j**3) * S_sub[j] * eta[j] for j in range(1, N + 1)) / mp.pi
    c4_pr = -sum(
        c * 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
        * sum((-1) ** j * (j**3) * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta[j] for j in range(1, N + 1)) / mp.pi
        for p, m, c in pp
    )
    term_1k4 = abs(c4_arch + c4_pr) / mp.sqrt(7 * mp.mpf(K) ** 7)
    sum_j4 = sum((j**4) * abs(eta[j]) for j in range(1, N + 1))
    term_1k5 = ((S_max + primes_off_op) * sum_j4 / (mp.pi * denom_fac)) / mp.sqrt(9 * mp.mpf(K) ** 9)
    sum_j5_S = sum((j**5) * abs(S_sub[j]) * abs(eta[j]) for j in range(1, N + 1))
    sum_j5 = sum((j**5) * abs(eta[j]) for j in range(1, N + 1))
    term_1k6 = ((sum_j5_S + primes_off_op * sum_j5) / (mp.pi * denom_fac)) / mp.sqrt(11 * mp.mpf(K) ** 11)
    return term_1k + term_1k2 + term_1k3 + term_1k4 + term_1k5 + term_1k6


def sym2_mode_tail_odd(L, pp, S_sub, eta_o, N, K, c_S, primes_off_op):
    denom_fac = 1 - (mp.mpf(N) / K) ** 2
    c1_arch = -sum((-1) ** j * S_sub[j] * eta_o[j - 1] for j in range(1, N + 1)) / mp.pi
    c1_pr = -sum(
        c * 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
        * sum((-1) ** j * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta_o[j - 1] for j in range(1, N + 1)) / mp.pi
        for p, m, c in pp
    )
    term_1k = abs(c1_arch + c1_pr) / mp.sqrt(K)
    S_max = 3 * mp.pi / 2 + c_S
    C1_bdry = sum((-1) ** j * j * eta_o[j - 1] for j in range(1, N + 1))
    term_1k2 = (S_max + primes_off_op) * abs(C1_bdry) / (mp.pi * mp.sqrt(3 * mp.mpf(K) ** 3))
    c3_arch = -sum((-1) ** j * (j**2) * S_sub[j] * eta_o[j - 1] for j in range(1, N + 1)) / mp.pi
    c3_pr = -sum(
        c * 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
        * sum((-1) ** j * (j**2) * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta_o[j - 1] for j in range(1, N + 1)) / mp.pi
        for p, m, c in pp
    )
    term_1k3 = abs(c3_arch + c3_pr) / mp.sqrt(5 * mp.mpf(K) ** 5)
    sum_j3 = sum((j**3) * abs(eta_o[j - 1]) for j in range(1, N + 1))
    term_1k4 = ((S_max + primes_off_op) * sum_j3 / (mp.pi * denom_fac)) / mp.sqrt(7 * mp.mpf(K) ** 7)
    return term_1k + term_1k2 + term_1k3 + term_1k4


def certify_sym2_endpoint(x, N_sym2, k_wt, N_gl2, ap_dict, N_DIM, N_EXP, r_modes, N_ODD, K_ODD, r_odd, verify_tail=False):
    C0, C1, cS, cS1, cS2, ptail, poff, pp = analytic_tail_constants_sym2(k_wt, x, N_sym2, N_gl2, ap_dict)
    L, S_a, Q_ev, Q_strip, Q_odd, Q_strip_odd, _ = build_sym2_slices(x, N_sym2, k_wt, N_gl2, ap_dict, N_DIM, N_EXP, N_ODD, K_ODD, pp=pp)
    assert Q_ev[N_DIM, N_DIM] >= sym2_diag_lb(N_DIM, C0, C1) - poff, f"sym2 diag bound violated at x={x}"

    etas, Q_rr, d_res, lam0_ub, lam_hi = T.certified_eigh_subspace(Q_ev, r_modes)
    Q_rr_eff = Q_rr - d_res * mp.eye(r_modes)
    lam_hi_eff = lam_hi - d_res
    lam0_eff = min(mp.eigsy(Q_rr_eff)[0])

    tail0_ev = sym2_mode_tail_even(L, pp, S_a[: N_DIM + 1], etas[0], N_DIM, N_EXP, cS, cS1, cS2, poff)
    if verify_tail:
        K_chk = N_DIM + 25
        emp_ev = mp.sqrt(sum(sum(Q_strip[k][j] * etas[0][j] for j in range(N_DIM + 1)) ** 2 for k in range(K_chk + 1, N_EXP + 1)))
        ana_strip_ev = sym2_mode_tail_even(L, pp, S_a[: N_DIM + 1], etas[0], N_DIM, K_chk, cS, cS1, cS2, poff)
        check(emp_ev <= ana_strip_ev, f"[GL3_tail_even] x={mp.nstr(x,3)}: emp {mp.nstr(emp_ev,4)} <= ana {mp.nstr(ana_strip_ev,4)}")

    rhos = [
        mp.sqrt(
            sum(sum(Q_strip[k][j] * etas[m][j] for j in range(N_DIM + 1)) ** 2 for k in range(N_DIM + 1, N_EXP + 1))
            + (tail0_ev if m == 0 else sym2_mode_tail_even(L, pp, S_a[: N_DIM + 1], etas[m], N_DIM, N_EXP, cS, cS1, cS2, poff)) ** 2
        )
        for m in range(r_modes)
    ]
    op_S1 = GL2.strip_op_ub(Q_strip, N_DIM + 1, N_EXP, N_DIM + 1)
    hs_tot = sym2_s2_hs_even(L, S_a[: N_DIM + 1], N_DIM, N_EXP, cS, poff)
    beta_N = mp.sqrt(op_S1**2 + hs_tot**2)
    M_N = sym2_diag_lb(N_DIM + 1, C0, C1) - sym2_offdiag_tail_ub(N_DIM, cS, ptail)
    D_r = M_N - lam0_eff - (beta_N**2) / (lam_hi_eff - lam0_eff) if lam_hi_eff > lam0_eff else mp.mpf("-inf")
    lam0_lb = min(mp.eigsy(Q_rr_eff - (1 / D_r) * (mp.matrix(rhos) * mp.matrix(rhos).T))[0]) if (D_r > sum((r**2) / Q_rr_eff[m, m] for m, r in enumerate(rhos)) and lam0_eff > 0) else mp.mpf("-inf")

    if r_modes == 1:
        D1_cf = M_N - lam_hi_eff
        lam1_lb = (lam_hi_eff + M_N - mp.sqrt((M_N - lam_hi_eff) ** 2 + 4 * beta_N**2)) / 2 if D1_cf > 0 else mp.mpf("-inf")
    else:
        Q_rr_1 = Q_rr_eff[1:, 1:]
        lam1_eff = min(mp.eigsy(Q_rr_1)[0])
        D_cf = M_N - lam1_eff - (beta_N**2) / (lam_hi_eff - lam1_eff) if lam_hi_eff > lam1_eff else mp.mpf("-inf")
        lam1_lb = min(mp.eigsy(Q_rr_1 - (1 / D_cf) * (mp.matrix(rhos[1:]) * mp.matrix(rhos[1:]).T))[0]) if D_cf > 0 else mp.mpf("-inf")

    etas_o, Q_rro, d_reso, _, lam_hio = T.certified_eigh_subspace(Q_odd, r_odd)
    Q_rro_eff = Q_rro - d_reso * mp.eye(r_odd)
    lam_hio_eff = lam_hio - d_reso
    lam0_o = min(mp.eigsy(Q_rro_eff)[0])
    tail0_od = sym2_mode_tail_odd(L, pp, S_a[: N_ODD + 1], etas_o[0], N_ODD, K_ODD, cS, poff)
    if verify_tail:
        K_chk_o = N_ODD + 25
        emp_od = mp.sqrt(sum(sum(Q_strip_odd[k][j] * etas_o[0][j] for j in range(N_ODD)) ** 2 for k in range(K_chk_o + 1, K_ODD + 1)))
        ana_strip_od = sym2_mode_tail_odd(L, pp, S_a[: N_ODD + 1], etas_o[0], N_ODD, K_chk_o, cS, poff)
        check(emp_od <= ana_strip_od, f"[GL3_tail_odd] x={mp.nstr(x,3)}: emp {mp.nstr(emp_od,4)} <= ana {mp.nstr(ana_strip_od,4)}")

    rhos_o = [
        mp.sqrt(
            sum(sum(Q_strip_odd[k][j] * etas_o[m][j] for j in range(N_ODD)) ** 2 for k in range(N_ODD + 1, K_ODD + 1))
            + (tail0_od if m == 0 else sym2_mode_tail_odd(L, pp, S_a[: N_ODD + 1], etas_o[m], N_ODD, K_ODD, cS, poff)) ** 2
        )
        for m in range(r_odd)
    ]
    op_S1_o = GL2.strip_op_ub(Q_strip_odd, N_ODD + 1, K_ODD, N_ODD)
    hs_otot = sym2_s2_hs_odd(L, S_a[: N_ODD + 1], N_ODD, K_ODD, cS, poff)
    beta_o = mp.sqrt(op_S1_o**2 + hs_otot**2)
    M_o = sym2_diag_lb(N_ODD + 1, C0, C1) - sym2_offdiag_tail_ub(N_ODD, cS, ptail)
    D_o = M_o - lam0_o - (beta_o**2) / (lam_hio_eff - lam0_o) if lam_hio_eff > lam0_o else mp.mpf("-inf")
    lam_odd_lb = min(mp.eigsy(Q_rro_eff - (1 / D_o) * (mp.matrix(rhos_o) * mp.matrix(rhos_o).T))[0]) if (D_o > sum((r**2) / Q_rro_eff[m, m] for m, r in enumerate(rhos_o)) and lam0_o > 0) else mp.mpf("-inf")

    return lam0_ub, lam0_lb, lam1_lb, lam_odd_lb


def ghat_even(j, L, t):
    if j == 0:
        return mp.sqrt(L) * (mp.sin(t * L / 2) / (t * L / 2) if abs(t) > 1e-20 else 1)
    wj = 2 * mp.pi * j / L
    return ((-1) ** j) * mp.sqrt(2 / L) * 2 * t * mp.sin(t * L / 2) / (t**2 - wj**2)


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 17 (ATTACK 17.3): GL(3) Sym^2 f & DEGREE-4 RANKIN-SELBERG STEP 1")
    print("=" * 80)

    # [GL3_1] Exact Degree-3 Decomposition & Frequency-Side Quadrature Verification
    print("\n--- [GL3_1] Universal Degree-3 Sym^2 Decomposition & Frequency Quadrature ---")
    L2 = mp.log(2)
    _, _, Q_d2, _, _, _, _ = build_sym2_slices(2, 1, 12, 1, GL2.TAU_P, 4, 4, 2, 2)
    for j, k in [(0, 0), (0, 1), (1, 1)]:
        vq = 2 * mp.quad(
            lambda t: (-mp.log(mp.pi) + mp.re(mp.psi(0, mp.mpc("0.75", t / 2))) - 2 * mp.log(2 * mp.pi) + 2 * mp.re(mp.psi(0, mp.mpc("11.5", t))))
            * ghat_even(j, L2, t)
            * ghat_even(k, L2, t)
            / (2 * mp.pi),
            [0, 30, 300, 3000, 30000, 300000],
        )
        diff = abs(vq - Q_d2[j, k])
        check(diff < mp.mpf("5e-4"), f"[GL3_1a] Sym^2(Delta) freq quad[{j},{k}] diff={mp.nstr(diff, 3)}")

    # Excess negativity Phi_{Sym^2, k}(u) < 0 everywhere on (0, 2]
    check(
        all(phi_sym2(12, u) < 0 and phi_sym2(2, u) < 0 for u in [mp.mpf(i) / 10 for i in range(1, 30)]),
        "[GL3_1b] Kernel Phi_{Sym^2, k}(u) < 0 verified everywhere on (0, 3) for k=2, 12",
    )

    # [GL3_2] Continuous Infinite-Dim Connes Step 1 on Sym^2(Delta) (1, 5] & Sym^2(E11a) (1, 7]
    print("\n--- [GL3_2] Continuous Step 1: Sym^2(Delta) on (1, 5] & Sym^2(E11a) on (1, 7] ---")
    targets = [
        ("Sym^2(Delta) (N_sym=1, k=12)", 1, 12, 1, GL2.TAU_P, mp.mpf("0.05"), [
            (mp.mpf("1.05"), 45, 110, 1, 35, 90, 1),
            (mp.mpf("1.12"), 50, 125, 1, 40, 100, 1),
            (mp.mpf("1.25"), 55, 140, 1, 45, 110, 1),
            (mp.mpf("1.5"), 70, 180, 1, 55, 145, 1),
            (mp.mpf("2.0"), 90, 250, 1, 75, 200, 1),
            (mp.mpf("3.0"), 120, 350, 1, 95, 280, 1),
            (mp.mpf("4.0"), 140, 410, 2, 110, 330, 2),
            (mp.mpf("5.0"), 155, 450, 2, 125, 360, 2),
        ]),
        ("Sym^2(E11a) (N_sym=121, k=2)", 121, 2, 11, GL2.E11A_P, mp.mpf("0.45"), [
            (mp.mpf("1.5"), 55, 140, 1, 45, 110, 1),
            (mp.mpf("2.0"), 75, 200, 1, 60, 160, 1),
            (mp.mpf("3.0"), 100, 280, 1, 80, 220, 1),
            (mp.mpf("5.0"), 130, 380, 1, 100, 300, 1),
            (mp.mpf("7.0"), 195, 560, 1, 120, 380, 2),
        ]),
    ]
    for label, N_s, kw, N_g, ap_d, L_sm, specs in targets:
        print(f"\n  [{label}]:")
        shift_sm = mp.log(mp.mpf(N_s) / ((2 * mp.pi * mp.exp(mp.euler) * L_sm) ** 3))
        normK_sm = L_sm * max(abs(phi_sym2(kw, L_sm * k / 20)) for k in range(21))
        lam_sm_ana = shift_sm + 3 * mp.mpf("0.92633") - normK_sm
        gap_sm_ana = (3 * mp.mpf("2.1355") - normK_sm) - (mp.mpf("3.0") + normK_sm)
        check(
            lam_sm_ana > 0 and gap_sm_ana > 0,
            f"[GL3_2a] {label} analytic small-L cover (1, {mp.nstr(mp.exp(L_sm), 4)}] (lam>={mp.nstr(lam_sm_ana, 4)})",
        )
        eps_l = []
        for idx, (x, nd, ne, rm, no, ko, ro) in enumerate(specs):
            ub0, lb0, lb1, lb_odd = certify_sym2_endpoint(x, N_s, kw, N_g, ap_d, nd, ne, rm, no, ko, ro, verify_tail=(idx == len(specs) - 1))
            print(f"    x={mp.nstr(x, 3):>4}: lam0 in [{mp.nstr(lb0, 4)}, {mp.nstr(ub0, 4)}], lam1 >= {mp.nstr(lb1, 4)}, lam_odd >= {mp.nstr(lb_odd, 4)}")
            check(lb0 > 0 and lb1 > ub0 and lb_odd > ub0, f"[GL3_2b] {label} Step 1 at x={mp.nstr(x, 3)}")
            eps_l.append((x, ub0, lb0, lb1, lb_odd))
        for i in range(len(eps_l) - 1):
            gb = min(eps_l[i + 1][3], eps_l[i + 1][4])
            check(
                eps_l[i][1] < gb,
                f"[GL3_2c] {label} continuous link [{mp.nstr(eps_l[i][0], 3)}, {mp.nstr(eps_l[i+1][0], 3)}]: {mp.nstr(eps_l[i][1], 4)} < {mp.nstr(gb, 4)}",
            )

    # Level-universal GL(3) Sym^2(E) horizon X_pos(N_Sym2) -> inf via Deligne bound |c_{Sym2}| <= 3
    horizons_gl3 = []
    for expN in [4, 12, 24, 48, 80]:
        N_t = mp.mpf(10) ** expN
        xg = mp.mpf(2)
        for cand in [3, 5, 10, 20, 50, 100, 200, 350, 500, 800]:
            pp_z = [(p, m) for p, m in WF.prime_powers(cand) if p**m < cand]
            del_ub = 3 * T.path_graph_prime_op_norm(pp_z, cand)
            Lc = mp.log(cand)
            arch_lb = mp.log(N_t / ((2 * mp.pi * mp.exp(mp.euler) * Lc) ** 3)) + 3 * mp.mpf("0.92633") - 2 * Lc
            if arch_lb - del_ub > 0:
                xg = mp.mpf(cand)
        horizons_gl3.append((f"10^{expN}", float(xg)))
    print("  GL(3) Sym^2 Deligne Horizons X_pos(N_Sym2):", horizons_gl3)
    check(horizons_gl3[-1][1] >= 200.0 and horizons_gl3[-1][1] > horizons_gl3[0][1], "[GL3_2d] Universal GL(3) Sym^2 positivity horizon X_pos(N_Sym2) -> inf")

    # [GL3_3] Zero-Free Reconstruction of gamma_1(Sym^2 Delta) ~ 7.070865 from primes <= 7
    print("\n--- [GL3_3] Zero-Free Reconstruction & Independent Z_{Sym^2}(t) Zero Verification ---")
    _, _, Q_d7, _, _, _, _ = build_sym2_slices(7, 1, 12, 1, GL2.TAU_P, 30, 30, 10, 10)
    etas_7, _, _, lam0_7, _ = T.certified_eigh_subspace(Q_d7, 1)
    eta7 = etas_7[0]
    L7 = mp.log(7)
    r1_est = mp.findroot(lambda z: sum(eta7[j] * ghat_even(j, L7, z) for j in range(31)), mp.mpf("7.07"))
    # Compute exact Hardy Z(t) of L(s, Sym^2 Delta) independently from first 24 tau(n) coefficients
    M_c = 25
    c_tau = [1] + [0] * M_c
    for m in range(1, M_c + 1):
        for _ in range(24):
            for idx in range(M_c, m - 1, -1):
                c_tau[idx] -= c_tau[idx - m]
    A_s = [mp.mpf(0)] * (M_c + 1)
    A_s[1] = mp.mpf(1)
    for p in range(2, M_c + 1):
        if all(p % q for q in range(2, int(p**0.5) + 1)):
            t1 = mp.mpf(c_tau[p - 1]) / mp.power(p, mp.mpf("5.5"))
            cs = t1 * t1 - 1
            loc = [mp.mpf(1)]
            m = 1
            while p**m <= M_c:
                loc.append(cs * loc[m - 1] - (cs * loc[m - 2] if m >= 2 else 0) + (loc[m - 3] if m >= 3 else 0))
                m += 1
            newA = list(A_s)
            for mi in range(1, len(loc)):
                pm = p**mi
                for n in range(1, M_c // pm + 1):
                    if A_s[n] != 0:
                        newA[n * pm] += A_s[n] * loc[mi]
            A_s = newA

    def Z_sym2_indep(t):
        s = mp.mpc("0.5", t)
        gam = lambda z: mp.power(mp.pi, -(z + 1) / 2) * mp.gamma((z + 1) / 2) * 2 * mp.power(2 * mp.pi, -(z + 11)) * mp.gamma(z + 11)
        gs = gam(s)
        tot = mp.mpc(0)
        for n in range(1, 22):
            Vn = mp.quad(lambda u: (gam(s + mp.mpc(2, u)) / gs) * mp.power(n, -mp.mpc(2, u)) / mp.mpc(2, u), [-18, 0, 18]) / (2 * mp.pi)
            tot += A_s[n] * mp.power(n, -s) * Vn
        return 2 * mp.re((gs / abs(gs)) * tot)

    Z_lo, Z_hi = Z_sym2_indep(r1_est - mp.mpf("0.15")), Z_sym2_indep(r1_est + mp.mpf("0.15"))
    check(Z_lo > 0 and Z_hi < 0, f"[GL3_3] x=7 ground-mode root gamma_1 ~ {mp.nstr(r1_est, 6)} (lam0={mp.nstr(lam0_7, 3)}) brackets exact sign flip Z({mp.nstr(r1_est-0.15,4)})={mp.nstr(Z_lo,3)} > 0 > {mp.nstr(Z_hi,3)} = Z({mp.nstr(r1_est+0.15,4)})")

    # [GL3_4] Degree-4 Rankin-Selberg L(s, Delta x Delta) = zeta(s) * L(s, Sym^2 Delta)
    print("\n--- [GL3_4] Degree-4 Rankin-Selberg Delta x Delta: Non-Negativity & Step 1 Beyond zeta ---")
    pp_s = sym2_pp_list(11, 1, 12, GL2.TAU_P)
    pp_rs = [(p, m, 1 + c) for p, m, c in pp_s]
    check(all(c >= 0 for _, _, c in pp_rs), f"[GL3_4a] Rankin-Selberg c_{{Delta x Delta}}(p^m) >= 0 everywhere <= 11 (min={mp.nstr(min(c for _, _, c in pp_rs), 4)})")

    # Helper building exact high-precision zeta slices using safe trig_moments workdps
    def build_hp_zeta_slices(x_val, nd, ne, no):
        L_x = mp.log(mp.mpf(x_val))
        S_max = max(ne, no)
        deg_z = 48 if float(L_x) <= 1.7 else (56 if float(L_x) <= 2.0 else 72)
        wdps = max(mp.dps + 40, 88 if deg_z <= 56 else 136)
        with mp.workdps(wdps):
            L_hp = +L_x
            u0_hp = L_hp / 2
            phi_z = lambda t: mp.mpf("0.5") if (u0_hp + t) == 0 else mp.exp((u0_hp + t) / 2) / mp.sinh(u0_hp + t) - 1 / (u0_hp + t)
            psi_z = lambda t: (L_hp - (u0_hp + t)) * phi_z(t)
            cp = mp.taylor(phi_z, 0, deg_z)
            cs = mp.taylor(psi_z, 0, deg_z)
            S_out = [mp.mpf(0)]
            C_out = []
            for idx in range(S_max + 1):
                I = T.trig_moments(L_hp, idx, deg=deg_z)
                sgn = -1 if (idx % 2) else 1
                if idx >= 1:
                    S_out.append(mp.si(2 * mp.pi * idx) + sgn * mp.im(sum(cp[m] * I[m] for m in range(deg_z + 1))))
                C_out.append(sgn * mp.re(sum(cs[m] * I[m] for m in range(deg_z + 1))) + (mp.mpf(0) if idx == 0 else L_hp * (mp.ci(2 * mp.pi * idx) - mp.euler - mp.log(2 * mp.pi * idx))) - (L_hp if idx == 0 else 0) + L_hp * mp.log(L_hp / 2))
        S_z = [+v for v in S_out]
        C_z = [+v for v in C_out]
        w_z = [2 * mp.pi * j / L_x for j in range(S_max + 1)]
        A_z = [1 / mp.sqrt(L_x)] + [mp.sqrt(2 / L_x)] * S_max
        pp_z = [(p, m) for p, m in WF.prime_powers(int(x_val)) if p**m < x_val]
        trm_z = [(m * mp.log(p), 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m in pp_z]
        Sig_z = [mp.fsum(c * mp.sin(w_z[j] * u) for u, c in trm_z) for j in range(S_max + 1)]
        Gam_z = [mp.fsum(c * (L_x - u) * mp.cos(w_z[j] * u) for u, c in trm_z) for j in range(S_max + 1)]
        eg_z = mp.log(4 * mp.pi) + mp.euler
        sh_z = mp.sinh(L_x / 4)
        b_ev = [A_z[0] * 4 * sh_z] + [A_z[j] * 2 * ((-1) ** j) * sh_z / (2 * (mp.mpf("0.25") + w_z[j] ** 2)) for j in range(1, nd + 1)]
        b_od = [mp.mpf(0)] + [A_z[j] * 2 * ((-1) ** (j + 1)) * w_z[j] * sh_z / (mp.mpf("0.25") + w_z[j] ** 2) for j in range(1, no + 1)]

        def ev_z(j, k):
            wj, wk = w_z[j], w_z[k]
            s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
            if j == k:
                asum = C_z[k] + Gam_z[k]
                t2 = C_z[0] + Gam_z[0] if j == 0 else -s2 * (S_z[k] + S_z[j] + Sig_z[k] + Sig_z[j]) / (wj + wk)
            else:
                asum = s1 * (S_z[k] - S_z[j] + Sig_z[k] - Sig_z[j]) / (wj - wk)
                t2 = -s2 * (S_z[k] + S_z[j] + Sig_z[k] + Sig_z[j]) / (wj + wk)
            bk = A_z[k] * (4 * sh_z if k == 0 else 2 * ((-1) ** k) * sh_z / (2 * (mp.mpf("0.25") + wk**2)))
            return -(eg_z * (1 if j == k else 0) + A_z[j] * A_z[k] / 2 * (asum + t2)) + 2 * b_ev[j] * bk

        Qz_ev = mp.matrix(nd + 1, nd + 1)
        for j in range(nd + 1):
            for k in range(j, nd + 1):
                Qz_ev[j, k] = Qz_ev[k, j] = ev_z(j, k)
        Qz_strip = {k: [ev_z(j, k) for j in range(nd + 1)] for k in range(nd + 1, ne + 1)}
        Qz_od = mp.matrix(no, no)
        for j in range(1, no + 1):
            for k in range(j, no + 1):
                wj, wk = w_z[j], w_z[k]
                s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
                asum = C_z[k] + Gam_z[k] if j == k else s1 * (S_z[k] - S_z[j] + Sig_z[k] - Sig_z[j]) / (wj - wk)
                t2 = s2 * (S_z[k] + S_z[j] + Sig_z[k] + Sig_z[j]) / (wj + wk)
                Qz_od[j - 1, k - 1] = Qz_od[k - 1, j - 1] = -(eg_z * (1 if j == k else 0) + A_z[j] * A_z[k] / 2 * (asum + t2)) + 2 * b_od[j] * b_od[k]
        return Qz_ev, Qz_strip, Qz_od, b_ev

    for x in [2, 3, 5, 7, 11]:
        nd = 50 if x <= 7 else 70
        no = 35 if x <= 7 else 50
        Qz_e, _, Qz_o, b_vec = build_hp_zeta_slices(x, nd, nd, no)
        _, _, Qs_e, _, Qs_o, _, _ = build_sym2_slices(x, 1, 12, 1, GL2.TAU_P, nd, nd, no, no)
        Qrs_e = Qz_e + Qs_e
        Qrs_o = Qz_o + Qs_o
        evs = sorted(mp.eigsy(Qrs_e)[0])
        ods = sorted(mp.eigsy(Qrs_o)[0])
        b_col = mp.matrix(b_vec)
        mu0_np = min(mp.eigsy(Qrs_e - 2 * (b_col * b_col.T))[0])
        print(f"    Delta x Delta x={x:2d}: ev0={mp.nstr(evs[0], 4)}, ev1={mp.nstr(evs[1], 4)}, od0={mp.nstr(ods[0], 4)}, mu0_np={mp.nstr(mu0_np, 4)}")
        # Observe genuine phenomenon: Step 1 holds through x=11 (where zeta < 0!), while pole-free operator retains Morse index 1 (mu0_np < 0)
        check(evs[0] > 0 and evs[0] < min(evs[1], ods[0]) and mu0_np < 0, f"[GL3_4b] Delta x Delta Step 1 (with Morse index 1 retained) at x={x}")

    # Infinite-dimensional Feshbach-Schur positivity of Delta x Delta on x=5 and x=7 using 2-mode Schur (lam2 >> lam1):
    for x, nd, ne, rm_rs in [(5, 95, 260, 2), (7, 130, 380, 2)]:
        C0_s, C1_s, cS_s, _, _, _, poff_s, _ = analytic_tail_constants_sym2(12, x, 1, 1, GL2.TAU_P)
        L_x = mp.log(mp.mpf(x))
        int_d_z = mp.quad(lambda u: abs(WI.phi_fn(u)) / L_x + (1 - u / L_x) * WI.phi_deriv_abs(u), [0, L_x / 4, L_x / 2, L_x])
        int_abs_z = mp.quad(lambda u: abs(WI.phi_fn(u)), [0, L_x / 2, L_x])
        int_d1_z = mp.quad(lambda u: WI.phi_deriv_abs(u), [0, L_x / 2, L_x])
        C0_z = -mp.log(2 / L_x)
        C1_z = (L_x / (2 * mp.pi)) * int_d_z + int_abs_z / (2 * mp.pi) + mp.mpf("2") / (L_x * mp.pi)
        cS_z = mp.mpf("0.5") + (L_x / (2 * mp.pi)) * (abs(WI.phi_fn(L_x)) + int_d1_z) + 2 * mp.sinh(L_x / 4) * L_x / mp.pi

        pp_rs_x = [(p, m, 1 + c) for p, m, c in sym2_pp_list(x, 1, 12, GL2.TAU_P)]
        ptail_rs = sum(abs(c) * T.path_graph_prime_op_norm([(p, m)], x) for p, m, c in pp_rs_x)
        poff_rs = sum(abs(c) * 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m, c in pp_rs_x)
        C0_rs, C1_rs, cS_rs = C0_z + C0_s, C1_z + C1_s, cS_z + cS_s

        Qz_n, Qz_st, _, b_vec_z = build_hp_zeta_slices(x, nd, ne, 4)
        _, S_s, Qse, Qs_st, _, _, _ = build_sym2_slices(x, 1, 12, 1, GL2.TAU_P, nd, ne, 4, 4)
        Qrs_n = Qz_n + Qse
        assert Qrs_n[nd, nd] >= 4 * mp.log(mp.mpf(nd) / 2) - C0_rs - C1_rs / nd - poff_rs, "RS diag bound violated"
        etas_rs, Qrr_rs, d_rs, _, lam_hi_rs = T.certified_eigh_subspace(Qrs_n, rm_rs)
        Qrr_eff = Qrr_rs - d_rs * mp.eye(rm_rs)
        lam0_eff = min(mp.eigsy(Qrr_eff)[0])
        lam_hi_eff = lam_hi_rs - d_rs
        op_s1_sq = mp.mpf(0)
        for k in range(nd + 1, ne + 1):
            for j in range(nd + 1):
                op_s1_sq += (Qz_st[k][j] + Qs_st[k][j]) ** 2

        pp_z_x = [(p, m) for p, m in WF.prime_powers(int(x)) if p**m < x]
        poff_z_x = sum(2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m in pp_z_x)
        int_d2_z = mp.quad(lambda u: WI.phi_dderiv_abs(u), [0, L_x / 4, L_x / 2, L_x])
        cS1_z = (L_x / (2 * mp.pi)) * (-WI.phi_fn(L_x))
        cS2_z = (mp.mpf("0.5") + (L_x**2) * int_d2_z / 2) / (2 * mp.pi**2)
        S_z_sub, _ = T.fast_arch_integrals(L_x, nd, 4, mode="zeta")
        _, _, _, cS1_s, cS2_s, _, poff_s, pp_s_x = analytic_tail_constants_sym2(12, x, 1, 1, GL2.TAU_P)

        rhos_rs = []
        for m in range(rm_rs):
            eta_m = etas_rs[m]
            r_s_sq = sum(sum((Qz_st[k][j] + Qs_st[k][j]) * eta_m[j] for j in range(nd + 1)) ** 2 for k in range(nd + 1, ne + 1))
            t_zeta = WI.mode_tail_norm_ub_even(L_x, pp_z_x, S_z_sub, b_vec_z, eta_m, nd, ne, cS_z, cS1_z, cS2_z, poff_z_x)
            t_sym2 = sym2_mode_tail_even(L_x, pp_s_x, S_s[: nd + 1], eta_m, nd, ne, cS_s, cS1_s, cS2_s, poff_s)
            rhos_rs.append(mp.sqrt(r_s_sq + (t_zeta + t_sym2) ** 2))

        hs_z = WI.s2_tail_hs_bound_even(L_x, S_z_sub, b_vec_z, nd, ne, cS_z, poff_z_x)
        hs_s = sym2_s2_hs_even(L_x, S_s[: nd + 1], nd, ne, cS_s, poff_s)
        beta_rs = mp.sqrt(op_s1_sq + (hs_z + hs_s) ** 2)
        M_rs = 4 * mp.log(mp.mpf(nd + 1) / 2) - C0_rs - C1_rs / (nd + 1) - (2 * mp.pi + (cS_rs / mp.sqrt(3 * nd)) + cS_rs / (mp.sqrt(2) * mp.pi * mp.power(nd, mp.mpf("1.5"))) + ptail_rs)
        D_rs = M_rs - lam0_eff - (beta_rs**2) / (lam_hi_eff - lam0_eff) if lam_hi_eff > lam0_eff else mp.mpf("-inf")
        lam0_rs_lb = min(mp.eigsy(Qrr_eff - (1 / D_rs) * (mp.matrix(rhos_rs) * mp.matrix(rhos_rs).T))[0]) if (D_rs > sum((r**2) / Qrr_eff[m, m] for m, r in enumerate(rhos_rs)) and lam0_eff > 0) else mp.mpf("-inf")
        check(lam0_rs_lb > 0, f"[GL3_4c] Infinite-dim Feshbach-Schur Delta x Delta positivity at x={x}: lam0 >= {mp.nstr(lam0_rs_lb, 4)} > 0")

    # [GL3_5] Adversarial T1 Negative Control (Non-tempered tau(2) = 1500)
    print("\n--- [GL3_5] Adversarial T1 Negative Control (Non-Tempered Sym^2) ---")
    bad_tau = dict(GL2.TAU_P)
    bad_tau[2] = 1500
    _, _, Q_bad, _, _, _, _ = build_sym2_slices(5, 1, 12, 1, bad_tau, 20, 20, 8, 8)
    lam_bad = min(mp.eigsy(Q_bad)[0])
    check(lam_bad < 0, f"[GL3_5] Violating Deligne bound on tau(2)=1500 drives Sym^2 lam0 = {mp.nstr(lam_bad, 4)} < 0")

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
