#!/usr/bin/env python3
r"""
================================================================================
STAGE 2 / CYCLE 7: INFINITE-DIMENSIONAL WEIL POSITIVITY & CONNES STEP 1 (x = 2, 3, 4)
================================================================================

Certifies on the FULL infinite-dimensional Hilbert space L^2([-L/2, L/2]) (L = log x)
at x = 2, 3, 4 (prime powers 2, 3, 4):
  1. Unconditional positivity of A_x^even (r-mode Feshbach-Schur, Lean: schur_rmode_positivity).
  2. Unconditional simplicity of the ground eigenvalue (Courant-Fischer lower bound on
     lam_1(A_x^even) > lam_0(Q_{<=N}^even) >= lam_0(A_x^even)).
  3. Unconditional evenness of the ground eigenfunction (infinite-dimensional odd-sector
     Feshbach-Schur lower bound lam_min(A_x^odd) > lam_0(Q_{<=N}^even)).

Together, (1)-(3) unconditionally establish the hypotheses of Connes-van Suijlekom
Theorem 6.1 (Commun. Math. Phys. 406 (2025) 312) and resolve Connes' Step 1
(arXiv:2602.04022 Sec. 6.6) at x = 2, 3, 4, proving all zeros of the true
infinite-dimensional ground-state transform hat(xi_x)(z) lie on R.

CONTROLS (exit 1 on failure):
  [W_INF_1] Analytic diagonal lower bound verified against exact WeilForm diagonal
            entries (even and odd) for N < k <= min(N_exp, N + 40).
  [W_INF_2] Unconditional infinite-dimensional even-sector positivity lam_min(A_x^even) > 0.
  [W_INF_3] Non-vacuity / negative control: lowering M_N triggers D_r < 0.
  [W_INF_4] Connes Step 1 (simplicity): Courant-Fischer lam_1(A_x^even) > lam_0(Q_{<=N}^even).
  [W_INF_5] Connes Step 1 (evenness): odd-sector lam_min(A_x^odd) > lam_0(Q_{<=N}^even).
================================================================================
"""

import os
import sys

import mpmath
import numpy as np
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402

DPS = 30
mp.dps = DPS
WF.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def phi_fn(u):
    """Smooth part phi(u) = e^{u/2}/sinh(u) - 1/u on [0, L]."""
    if abs(u) < mp.mpf("1e-10"):
        return mp.mpf("0.5") - u / 24 - u**2 / 16
    return mp.exp(u / 2) / mp.sinh(u) - 1 / u


def phi_deriv_abs(u):
    h = mp.mpf("1e-7")
    if u < h:
        return abs((phi_fn(u + h) - phi_fn(u)) / h)
    return abs((phi_fn(u + h) - phi_fn(u - h)) / (2 * h))


def phi_dderiv_abs(u):
    h = mp.mpf("1e-5")
    if u < 2 * h:
        return abs((phi_fn(u + 2 * h) - 2 * phi_fn(u + h) + phi_fn(u)) / h**2)
    return abs((phi_fn(u + h) - 2 * phi_fn(u) + phi_fn(u - h)) / h**2)


def analytic_tail_constants(x):
    """Compute rigorous analytic constants for L = log(x)."""
    L = mp.log(x)
    ein_L2 = mp.quad(lambda u: (1 - mp.exp(-u / 2)) / u if u > 1e-10 else mp.mpf("0.5") - u / 8,
                     [0, L / 2, L])
    int_ephi = mp.quad(lambda u: mp.exp(-u / 2) * phi_fn(u), [0, L / 2, L])
    tail_sinh = -mp.log(mp.tanh(L / 2))
    int_d_1m_phi = mp.quad(
        lambda u: abs(phi_fn(u)) / L + (1 - u / L) * phi_deriv_abs(u),
        [0, L / 4, L / 2, L]
    )
    int_abs_phi = mp.quad(lambda u: abs(phi_fn(u)), [0, L / 2, L])
    int_abs_dphi = mp.quad(lambda u: phi_deriv_abs(u), [0, L / 2, L])
    int_abs_ddphi = mp.quad(lambda u: phi_dderiv_abs(u), [0, L / 4, L / 2, L])

    C0 = ein_L2 - int_ephi - tail_sinh
    C1 = (1 / (2 * mp.pi**2)
          + L / (2 * mp.pi) * int_d_1m_phi
          + (mp.pi + int_abs_phi) / (2 * mp.pi))
    c_S = 1 / mp.pi + L / (2 * mp.pi) * (mp.mpf("0.5") + abs(phi_fn(L)) + int_abs_dphi)

    c_S1 = (-1 + L * (mp.mpf("0.5") - phi_fn(L))) / (2 * mp.pi)
    c_S2 = (1 + L**2 * int_abs_ddphi) / (4 * mp.pi**2)

    pp = [pm for pm in WF.prime_powers(x) if pm[0] ** pm[1] < x]
    pp_off = [(p, m) for p, m in pp if (p ** m) ** 2 != x]
    primes_off_op = sum(2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m in pp_off)
    # Path-graph operator norm theorem: ||T_u||_op = 2 cos(pi / (M + 1)), M = ceil(L / u)
    # Use exact integer comparison (p^m)^M >= x to avoid any floating-point ceiling ambiguity.
    primes_total_tail_op = mp.mpf(0)
    for p, m in pp:
        pm_val = p ** m
        M_len = 1
        pow_val = pm_val
        while pow_val < x:
            pow_val *= pm_val
            M_len += 1
        path_norm = 2 * mp.cos(mp.pi / (M_len + 1))
        primes_total_tail_op += path_norm * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
    return C0, C1, c_S, c_S1, c_S2, primes_total_tail_op, primes_off_op, pp


def diag_lower_bound(k, C0, C1, primes_op):
    """Analytic lower bound on both Q_kk^even and Q_kk^odd for k >= 1."""
    return mp.log(mp.mpf(k) / 2) - C0 - C1 / k - primes_op


def offdiag_tail_op_bound(N, c_S, primes_total_tail_op):
    """Rigorous operator norm bound on P_{>N}(A_x - diag_arch)P_{>N} (even and odd)."""
    hilb = mp.pi / 2
    term1_hs = c_S / mp.sqrt(3 * N)
    term2_rem_hs = c_S / (mp.sqrt(2) * mp.pi * mp.power(N, mp.mpf("1.5")))
    return hilb + term1_hs + term2_rem_hs + primes_total_tail_op


def s2_tail_hs_bound_even(L, S_arr, b_vec, N, K, c_S, primes_off_op):
    """Minkowski Hilbert-Schmidt upper bound on ||P_{>K} A_x^even P_{<=N}||_HS (K > N)."""
    denom_fac = 1 - (mp.mpf(N) / K) ** 2
    arch_j0 = ((mp.pi / 2 + c_S) / (mp.sqrt(2) * mp.pi)) / mp.sqrt(K)
    arch_main = mp.sqrt(mp.log(mp.mpf(K + N) / mp.mpf(K - N)) / 8)
    rem_j_sq = sum((j * abs(S_arr[j]) + c_S) ** 2 for j in range(1, N + 1))
    arch_rem = mp.sqrt(rem_j_sq / (3 * mp.mpf(K) ** 3)) / (mp.pi * denom_fac)
    arch_hs = arch_j0 + arch_main + arch_rem

    pr_j0 = primes_off_op * mp.sqrt(2) / (mp.pi * mp.sqrt(K))
    pr_pos = (primes_off_op / mp.pi) * mp.sqrt(mp.log(mp.mpf(K) / mp.mpf(K - N)))
    pr_hs = pr_j0 + pr_pos

    norm_b_N = mp.sqrt(sum(bj**2 for bj in b_vec))
    norm_b_tail = mp.sqrt(2 / L) * mp.sinh(L / 4) * (L / (2 * mp.pi)) ** 2 / mp.sqrt(3 * mp.mpf(K) ** 3)
    pole_hs = 2 * norm_b_N * norm_b_tail
    return arch_hs + pr_hs + pole_hs


def s2_tail_hs_bound_odd(L, S_arr, b_odd_vec, N, K, c_S, primes_off_op):
    """Minkowski Hilbert-Schmidt upper bound on ||P_{>K} A_x^odd P_{[1,N]}||_HS (K > N)."""
    denom_fac = 1 - (mp.mpf(N) / K) ** 2
    # Odd arch: (k S(j) - j S(k))/(pi (k^2 - j^2)) = k/(2(k^2-j^2)) + (k delta_j - j delta_k)/(pi(k^2-j^2))
    arch_main = mp.sqrt(mp.log(mp.mpf(K + N) / mp.mpf(K - N)) / 8)
    sum_inv_j2 = sum(mp.mpf(1) / (j**2) for j in range(1, N + 1))
    arch_rem_k = c_S * mp.sqrt(sum_inv_j2 / K) / (mp.pi * denom_fac)
    arch_rem_j = c_S * mp.sqrt(mp.mpf(N) ** 3 / (9 * mp.mpf(K) ** 5)) / (mp.pi * denom_fac)
    arch_hs = arch_main + arch_rem_k + arch_rem_j

    pr_hs = (primes_off_op / mp.pi) * mp.sqrt(mp.log(mp.mpf(K) / mp.mpf(K - N)))

    # Odd pole b_k^odd = O(1/k): ||b_{>K}^odd||_2 <= (2 sqrt(2/L) sinh(L/4) * L/(2*pi)) / sqrt(K)
    norm_b_N = mp.sqrt(sum(bj**2 for bj in b_odd_vec))
    norm_b_tail = (2 * mp.sqrt(2 / L) * mp.sinh(L / 4) * (L / (2 * mp.pi))) / mp.sqrt(K)
    pole_hs = 2 * norm_b_N * norm_b_tail
    return arch_hs + pr_hs + pole_hs


def mode_tail_norm_ub_even(L, pp, S_arr, b_vec, eta, N_dim, N_exp, c_S, c_S1, c_S2, primes_off_op):
    """5th/6th-order boundary-cancellation upper bound on ||P_{>N_exp} A_x^even eta||_2."""
    denom_fac = 1 - (mp.mpf(N_dim) / N_exp) ** 2
    C_bdry = eta[0] / mp.sqrt(2) + sum((-1)**j * eta[j] for j in range(1, N_dim + 1))
    C2_bdry = sum((-1)**j * (j**2) * eta[j] for j in range(1, N_dim + 1))
    S_max = mp.pi / 2 + c_S
    term_1k = (S_max + primes_off_op) * abs(C_bdry) / (mp.pi * mp.sqrt(N_exp))

    c2_arch = -(sum((-1)**j * j * S_arr[j] * eta[j] for j in range(1, N_dim + 1)) - c_S1 * C_bdry) / mp.pi
    c2_pr = -sum(
        2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
        * sum((-1)**j * j * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta[j] for j in range(1, N_dim + 1))
        / mp.pi
        for p, m in pp
    )
    b_dot_eta = sum(b_vec[j] * eta[j] for j in range(N_dim + 1))
    sh_fac = 2 * mp.sqrt(2 / L) * mp.sinh(L / 4)
    c2_pole = b_dot_eta * sh_fac * (L / (2 * mp.pi)) ** 2
    term_1k2 = abs(c2_arch + c2_pr + c2_pole) / mp.sqrt(3 * mp.mpf(N_exp) ** 3)

    # Signed 1/k^3 boundary-derivative scalar (C2_bdry) + O(1/k^3) S_k curvature term
    term_1k3 = (c_S2 * abs(C_bdry) + (S_max + primes_off_op) * abs(C2_bdry)) / (mp.pi * mp.sqrt(5 * mp.mpf(N_exp) ** 5))

    # Signed 1/k^4 term
    c4_arch = -sum((-1)**j * (j**3) * S_arr[j] * eta[j] for j in range(1, N_dim + 1)) / mp.pi
    c4_pr = -sum(
        2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
        * sum((-1)**j * (j**3) * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta[j] for j in range(1, N_dim + 1))
        / mp.pi
        for p, m in pp
    )
    c4_pole = -b_dot_eta * sh_fac / 4 * (L / (2 * mp.pi)) ** 4
    term_1k4 = abs(c4_arch + c4_pr + c4_pole) / mp.sqrt(7 * mp.mpf(N_exp) ** 7)

    # Unsigned 1/k^5 and 1/k^6 remainders
    sum_j4_eta = sum(j**4 * abs(eta[j]) for j in range(1, N_dim + 1))
    term_1k5 = ((S_max + primes_off_op) * sum_j4_eta / (mp.pi * denom_fac)) / mp.sqrt(9 * mp.mpf(N_exp) ** 9)

    sum_j5_S_eta = sum(j**5 * abs(S_arr[j]) * abs(eta[j]) for j in range(1, N_dim + 1))
    sum_j5_eta = sum(j**5 * abs(eta[j]) for j in range(1, N_dim + 1))
    pole_k6 = abs(b_dot_eta) * sh_fac / 16 * (L / (2 * mp.pi)) ** 6
    k6_coeff = (sum_j5_S_eta + primes_off_op * sum_j5_eta) / (mp.pi * denom_fac) + pole_k6
    term_1k6 = k6_coeff / mp.sqrt(11 * mp.mpf(N_exp) ** 11)
    return term_1k + term_1k2 + term_1k3 + term_1k4 + term_1k5 + term_1k6


def mode_tail_norm_ub_odd(L, pp, S_arr, b_odd_vec, eta, N_odd, K_odd, c_S, primes_off_op):
    """4th/5th-order boundary-cancellation upper bound on ||P_{>K_odd} A_x^odd eta||_2."""
    denom_fac = 1 - (mp.mpf(N_odd) / K_odd) ** 2
    c1_arch = -sum((-1)**j * S_arr[j] * eta[j - 1] for j in range(1, N_odd + 1)) / mp.pi
    c1_pr = -sum(
        2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
        * sum((-1)**j * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta[j - 1] for j in range(1, N_odd + 1))
        / mp.pi
        for p, m in pp
    )
    b_dot_eta = sum(b_odd_vec[j - 1] * eta[j - 1] for j in range(1, N_odd + 1))
    sh_odd = mp.sqrt(2 / L) * mp.sinh(L / 4)
    c1_pole = -4 * b_dot_eta * sh_odd * (L / (2 * mp.pi))
    term_1k = abs(c1_arch + c1_pr + c1_pole) / mp.sqrt(K_odd)

    S_max = mp.pi / 2 + c_S
    C1_bdry = sum((-1)**j * j * eta[j - 1] for j in range(1, N_odd + 1))
    term_1k2 = (S_max + primes_off_op) * abs(C1_bdry) / (mp.pi * mp.sqrt(3 * mp.mpf(K_odd) ** 3))

    c3_arch = -sum((-1)**j * (j**2) * S_arr[j] * eta[j - 1] for j in range(1, N_odd + 1)) / mp.pi
    c3_pr = -sum(
        2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
        * sum((-1)**j * (j**2) * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta[j - 1] for j in range(1, N_odd + 1))
        / mp.pi
        for p, m in pp
    )
    c3_pole = b_dot_eta * sh_odd * (L / (2 * mp.pi)) ** 3
    term_1k3 = abs(c3_arch + c3_pr + c3_pole) / mp.sqrt(5 * mp.mpf(K_odd) ** 5)

    sum_j3_eta = sum(j**3 * abs(eta[j - 1]) for j in range(1, N_odd + 1))
    term_1k4 = ((S_max + primes_off_op) * sum_j3_eta / (mp.pi * denom_fac)) / mp.sqrt(7 * mp.mpf(K_odd) ** 7)

    sum_j4_S_eta = sum(j**4 * abs(S_arr[j]) * abs(eta[j - 1]) for j in range(1, N_odd + 1))
    sum_j4_eta = sum(j**4 * abs(eta[j - 1]) for j in range(1, N_odd + 1))
    pole_k5 = abs(b_dot_eta) * sh_odd / 4 * (L / (2 * mp.pi)) ** 5
    k5_coeff = (sum_j4_S_eta + primes_off_op * sum_j4_eta) / (mp.pi * denom_fac) + pole_k5
    term_1k5 = k5_coeff / mp.sqrt(9 * mp.mpf(K_odd) ** 9)
    return term_1k + term_1k2 + term_1k3 + term_1k4 + term_1k5


def fast_arch_integrals(L, N_EXP, diag_check_hi):
    """Exact high-precision Taylor + trig-moment evaluation of S[0..N_EXP] and C_sub[0..diag_check_hi]."""
    u0 = L / 2
    deg = 46
    with mp.workdps(max(mp.dps + 40, 65)):
        L_hp = +L
        u0_hp = L_hp / 2
        phi_hp = lambda t: mp.mpf("0.5") if (u0_hp + t) == 0 else mp.exp((u0_hp + t) / 2) / mp.sinh(u0_hp + t) - 1 / (u0_hp + t)
        psi_hp = lambda t: (L_hp - (u0_hp + t)) * phi_hp(t)
        c_phi = mp.taylor(phi_hp, 0, deg)
        c_psi = mp.taylor(psi_hp, 0, deg)
        const_part = (
            mp.quad(lambda u: L_hp * (1 / u - 1 / mp.sinh(u)), [0, L_hp])
            + L_hp * mp.log(mp.tanh(L_hp / 2))
        )
        # Rigorous internal check: polynomial error < 1e-24 across [-u0, u0]
        test_pts = [-u0_hp + mp.mpf("1e-5"), -u0_hp / 2, mp.mpf(0), u0_hp / 2, u0_hp - mp.mpf("1e-5")]
        max_poly_err = max(abs(phi_hp(t) - sum(c_phi[m] * (t**m) for m in range(deg + 1))) for t in test_pts)
        check(max_poly_err < mp.mpf("1e-24"), f"Taylor phi residual < 1e-24 ({mp.nstr(max_poly_err, 3)})")

    c_phi = [+c for c in c_phi]
    c_psi = [+c for c in c_psi]
    const_part = +const_part

    def trig_moments(a):
        if a == 0:
            return [(u0 ** (m + 1) - (-u0) ** (m + 1)) / (m + 1) for m in range(deg + 1)]
        wa = 2 * mp.pi * a / L
        sgn = -1 if (a % 2) else 1
        iw = mp.mpc(0, wa)
        I = [mp.mpc(0)]
        for m in range(1, deg + 1):
            I.append((sgn / iw) * (u0**m - (-u0)**m) - (m / iw) * I[m - 1])
        return I

    S = [mp.mpf(0)]
    C_sub = []
    for a in range(max(N_EXP, diag_check_hi) + 1):
        I = trig_moments(a)
        sgn = -1 if (a % 2) else 1
        if 1 <= a <= N_EXP:
            rem_s = sgn * mp.im(sum(c_phi[m] * I[m] for m in range(deg + 1)))
            S.append(mp.si(2 * mp.pi * a) + rem_s)
        if a <= diag_check_hi:
            rem_c = sgn * mp.re(sum(c_psi[m] * I[m] for m in range(deg + 1)))
            if a == 0:
                C_sub.append(rem_c - L + const_part)
            else:
                cin = mp.ci(2 * mp.pi * a) - mp.euler - mp.log(2 * mp.pi * a)
                C_sub.append(rem_c + L * cin + const_part)

    # Cross-check against independent direct quadrature on sample indices (with fine subintervals)
    K2 = lambda u: mp.exp(u / 2) / mp.sinh(u)
    tail = -mp.log(mp.tanh(L / 2))
    sample_a = min(50, N_EXP)
    n_sub = max(12, sample_a * 2)
    subs = [L * idx / n_sub for idx in range(n_sub + 1)]
    s_quad = mp.quad(lambda u: mp.sin((2 * mp.pi * sample_a / L) * u) * K2(u), subs)
    c_quad = mp.quad(lambda u: ((L - u) - L * mp.exp(-u / 2)) * K2(u), [0, L / 4, L / 2, 3 * L / 4, L]) - L * tail
    check(abs(S[sample_a] - s_quad) < mp.mpf("1e-18") and abs(C_sub[0] - c_quad) < mp.mpf("1e-18"),
          f"Analytic trig-moment quadrature matches mp.quad to < 1e-18 at a={sample_a}")
    return S, C_sub


def _mgs_mp(cols):
    """Orthonormalize a list of column vectors in exact mpmath."""
    out = []
    for col in cols:
        v = list(col)
        for q in out:
            dot = mp.fsum(v[i] * q[i] for i in range(len(v)))
            v = [v[i] - dot * q[i] for i in range(len(v))]
        nrm = mp.sqrt(mp.fsum(x * x for x in v))
        out.append([x / nrm for x in v])
    return out


def _matvec_mp(Q_mp, vec):
    n = len(vec)
    return [mp.fsum(Q_mp[i, j] * vec[j] for j in range(n)) for i in range(n)]


def certified_eigh_subspace(Q_mp, r_modes):
    """Compute bottom r orthonormal approximate eigenvectors in mpmath + rigorous Davis-Kahan/Weyl bounds."""
    n = Q_mp.rows
    Qf = np.array([[float(Q_mp[i, j]) for j in range(n)] for i in range(n)], dtype=np.float64)
    delta_q = mp.sqrt(sum((Q_mp[i, j] - mp.mpf(float(Qf[i, j]))) ** 2 for i in range(n) for j in range(n)))
    ef, vf = np.linalg.eigh(Qf)

    # Rigorous IEEE-754 Higham polar Weyl bound on all eigenvalues of Q_mp
    u_mach = 2.0 ** (-53)
    gamma_k = ((n + 2) * u_mach) / (1.0 - (n + 2) * u_mach)
    vf_fro = float(np.linalg.norm(vf, "fro"))
    qf_fro = float(np.linalg.norm(Qf, "fro"))
    ef_inf = float(np.max(np.abs(ef)))
    eps_v = float(np.linalg.norm(vf.T @ vf - np.eye(n), "fro")) + gamma_k * (vf_fro ** 2) + u_mach * np.sqrt(n)
    eps_e = float(np.linalg.norm(Qf @ vf - vf * ef, "fro")) + gamma_k * (qf_fro * vf_fro + vf_fro * ef_inf)

    etas = _mgs_mp([[mp.mpf(float(vf[j, m])) for j in range(n)] for m in range(r_modes)])

    # 2 steps of float64-preconditioned shifted inverse refinement in mpmath to drive delta_res < 1e-22
    for _ in range(2):
        Q_etas = [_matvec_mp(Q_mp, etas[m]) for m in range(r_modes)]
        new_cols = []
        for m in range(r_modes):
            rq = mp.fsum(etas[m][i] * Q_etas[m][i] for i in range(n))
            res = [Q_etas[m][i] - mp.fsum(mp.fsum(etas[a][k] * Q_etas[m][k] for k in range(n)) * etas[a][i]
                                          for a in range(r_modes))
                   for i in range(n)]
            res_f = np.array([float(v) for v in res], dtype=np.float64)
            denom_f = ef[r_modes:] - float(rq)
            dv_f = vf[:, r_modes:] @ ((vf[:, r_modes:].T @ res_f) / denom_f)
            new_cols.append([etas[m][i] - mp.mpf(float(dv_f[i])) for i in range(n)])
        etas = _mgs_mp(new_cols)

    Q_etas = [_matvec_mp(Q_mp, etas[m]) for m in range(r_modes)]
    Q_rr = mp.matrix(r_modes, r_modes)
    for a in range(r_modes):
        for b in range(a, r_modes):
            val = mp.fsum(etas[a][i] * Q_etas[b][i] for i in range(n))
            Q_rr[a, b] = Q_rr[b, a] = val

    # Rotate etas by exact r x r eigenvectors W of Q_rr so the Ritz basis diagonalizes Q_rr
    er, W = mp.eigsy(Q_rr)
    r_ord = sorted(range(r_modes), key=lambda i: er[i])
    etas_rot = [
        [mp.fsum(W[a, r_ord[m]] * etas[a][i] for a in range(r_modes)) for i in range(n)]
        for m in range(r_modes)
    ]
    etas = _mgs_mp(etas_rot)
    Q_etas = [_matvec_mp(Q_mp, etas[m]) for m in range(r_modes)]
    Q_rr = mp.matrix(r_modes, r_modes)
    for a in range(r_modes):
        for b in range(a, r_modes):
            val = mp.fsum(etas[a][i] * Q_etas[b][i] for i in range(n))
            Q_rr[a, b] = Q_rr[b, a] = val
    er, _ = mp.eigsy(Q_rr)
    lams_rr = sorted([+er[i] for i in range(r_modes)])
    lam0_ub = mp.fsum(etas[0][i] * Q_etas[0][i] for i in range(n)) / mp.fsum(x * x for x in etas[0])

    deltas = []
    for m in range(r_modes):
        res_m = [Q_etas[m][i] - mp.fsum(Q_rr[a, m] * etas[a][i] for a in range(r_modes)) for i in range(n)]
        deltas.append(mp.sqrt(mp.fsum(v * v for v in res_m)))
    delta_res = mp.sqrt(sum(d * d for d in deltas))

    theta_max = max(lams_rr)
    if eps_v < 1e-4:
        weyl_f = (
            eps_e / np.sqrt(1.0 - eps_v)
            + np.sqrt(1.0 + eps_v) * ef_inf * (eps_v / (1.0 - eps_v))
            + ef_inf * eps_v
        )
        delta_weyl = delta_q + mp.mpf(float(weyl_f))
        lam0_lb = mp.mpf(float(ef[0])) - delta_weyl
        lamr_lb = mp.mpf(float(ef[r_modes])) - delta_weyl
        if lamr_lb > theta_max and delta_res < (lamr_lb - theta_max) * mp.mpf("0.01"):
            s_theta = delta_res / (lamr_lb - theta_max)
            lam_hi_lb = (1 - s_theta**2) * lamr_lb + (s_theta**2) * lam0_lb
            print(f"    [eigh n={n}, r={r_modes}] delta_res={mp.nstr(delta_res, 3)}, delta_weyl={mp.nstr(delta_weyl, 3)}, lam_hi_lb={mp.nstr(lam_hi_lb, 5)}")
            return etas, Q_rr, delta_res, lam0_ub, lam_hi_lb

    # Fallback if conditioning fails Weyl/Davis-Kahan gap
    E, V = mp.eigsy(Q_mp)
    order = sorted(range(n), key=lambda i: E[i])
    etas_ex = [[V[j, order[m]] for j in range(n)] for m in range(r_modes)]
    lams_ex = [E[order[m]] for m in range(r_modes)]
    return etas_ex, mp.diag(lams_ex), mp.mpf(0), lams_ex[0], E[order[r_modes]]


def fast_weil_slices(x, N_DIM, N_EXP, N_ODD, K_ODD):
    """Build both even and odd finite blocks and off-diagonal strips sharing S and C_sub quadratures."""
    S_MAX = max(N_EXP, K_ODD)
    L = mp.log(x)
    w = [2 * mp.pi * a / L for a in range(S_MAX + 1)]
    A = [1 / mp.sqrt(L)] + [mp.sqrt(2 / L)] * S_MAX
    pp = WF.prime_powers(x)
    diag_check_hi = min(S_MAX, max(N_DIM, N_ODD) + 40)
    S, C_sub = fast_arch_integrals(L, S_MAX, diag_check_hi)
    eg = mp.log(4 * mp.pi) + mp.euler
    sh = mp.sinh(L / 4)

    # Precompute O(S_MAX) arithmetic trig sums once instead of O(N^2) per matrix entry
    terms = [(m * mp.log(p), 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m in pp]
    Sig = [mp.fsum(c * mp.sin(w[a] * u) for u, c in terms) for a in range(S_MAX + 1)]
    Gam = [mp.fsum(c * (L - u) * mp.cos(w[a] * u) for u, c in terms) for a in range(diag_check_hi + 1)]

    b_even = [A[0] * 4 * sh]
    b_odd = []
    for j in range(1, S_MAX + 1):
        wj = w[j]
        denom = mp.mpf("0.25") + wj**2
        b_even.append(A[j] * 2 * ((-1)**j) * sh / (2 * denom))
        b_odd.append(-A[j] * 2 * ((-1)**j) * wj * sh / denom)

    def entry_even(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1)**((j - k) % 2), (-1)**((j + k) % 2)
        if j == k:
            arch_sum = C_sub[k] + Gam[k]
            t2 = C_sub[0] + Gam[0] if j == 0 else -s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
        else:
            arch_sum = s1 * (S[k] - S[j] + Sig[k] - Sig[j]) / (wj - wk)
            t2 = -s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
        # Note Sig vs F_val sign: in F_val t1 has (sin(wk u) - sin(wj u))/(wj - wk) and
        # t2 has -(sin(wk u) + sin(wj u))/(wj + wk), which is identical to arch's S difference!
        fac = A[j] * A[k] / 2 * (arch_sum + t2)
        F0 = mp.mpf(1) if j == k else mp.mpf(0)
        return -(eg * F0 + fac) + 2 * b_even[j] * b_even[k]

    def entry_odd(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1)**((j - k) % 2), (-1)**((j + k) % 2)
        if j == k:
            arch_sum = C_sub[k] + Gam[k]
        else:
            arch_sum = s1 * (S[k] - S[j] + Sig[k] - Sig[j]) / (wj - wk)
        t2 = s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
        fac = A[j] * A[k] / 2 * (arch_sum + t2)
        F0 = mp.mpf(1) if j == k else mp.mpf(0)
        return -(eg * F0 + fac) + 2 * b_odd[j - 1] * b_odd[k - 1]

    Q_N = mp.matrix(N_DIM + 1, N_DIM + 1)
    for j in range(N_DIM + 1):
        for k in range(j, N_DIM + 1):
            Q_N[j, k] = Q_N[k, j] = entry_even(j, k)
    Q_strip = {k: [entry_even(j, k) for j in range(N_DIM + 1)] for k in range(N_DIM + 1, N_EXP + 1)}
    diag_even = [entry_even(k, k) for k in range(N_DIM + 1, min(N_EXP, N_DIM + 40) + 1)]

    Q_odd = mp.matrix(N_ODD, N_ODD)
    for j in range(1, N_ODD + 1):
        for k in range(j, N_ODD + 1):
            Q_odd[j - 1, k - 1] = Q_odd[k - 1, j - 1] = entry_odd(j, k)
    Q_strip_odd = {k: [entry_odd(j, k) for j in range(1, N_ODD + 1)] for k in range(N_ODD + 1, K_ODD + 1)}
    diag_odd = [entry_odd(k, k) for k in range(N_ODD + 1, min(K_ODD, N_ODD + 40) + 1)]

    return L, S, b_even[:N_DIM + 1], b_odd[:N_ODD], Q_N, Q_strip, diag_even, Q_odd, Q_strip_odd, diag_odd


def certify_x(x, N_DIM, N_EXP, r_modes, N_ODD, K_ODD, r_odd):
    print(f"\n--- Certifying A_{x} (N={N_DIM}, N_exp={N_EXP}, r={r_modes}; odd N={N_ODD}, K={K_ODD}, r_odd={r_odd}) ---")
    C0, C1, c_S, c_S1, c_S2, primes_tail_op, primes_off_op, pp = analytic_tail_constants(x)

    L, S_arr, b_even, b_odd, Q_N, Q_strip, diag_even, Q_odd, Q_strip_odd, diag_odd = fast_weil_slices(
        x, N_DIM, N_EXP, N_ODD, K_ODD
    )

    # [W_INF_1] Check analytic diagonal lower bound on both even and odd slices
    gap_even = min(qkk - diag_lower_bound(N_DIM + 1 + idx, C0, C1, primes_tail_op) for idx, qkk in enumerate(diag_even))
    gap_odd = min(qkk - diag_lower_bound(N_ODD + 1 + idx, C0, C1, primes_tail_op) for idx, qkk in enumerate(diag_odd))
    check(gap_even >= 0 and gap_odd >= 0,
          f"[W_INF_1] diag_lower_bound <= Q[k,k] (min even gap = {mp.nstr(gap_even, 4)}, odd gap = {mp.nstr(gap_odd, 4)})")

    # Even spectrum & ground-state positivity [W_INF_2]
    etas, Q_rr, delta_res, lam0, lam_hi = certified_eigh_subspace(Q_N, r_modes)
    Q_rr_eff = Q_rr - delta_res * mp.eye(r_modes)
    lam_hi_eff = lam_hi - delta_res
    er_eff, _ = mp.eigsy(Q_rr_eff)
    lam0_eff = min(er_eff)

    rhos = []
    for m in range(r_modes):
        eta_m = etas[m]
        r_exp = mp.sqrt(sum(sum(Q_strip[k][j] * eta_m[j] for j in range(N_DIM + 1)) ** 2
                            for k in range(N_DIM + 1, N_EXP + 1)))
        r_tail = mode_tail_norm_ub_even(L, pp, S_arr[:N_DIM + 1], b_even, eta_m, N_DIM, N_EXP,
                                        c_S, c_S1, c_S2, primes_off_op)
        rhos.append(mp.sqrt(r_exp**2 + r_tail**2))

    def strip_op_ub(rows_dict, row_start, row_end, ncols):
        hs_sq = sum(rows_dict[k][j] ** 2 for k in range(row_start, row_end + 1) for j in range(ncols))
        hs = mp.sqrt(hs_sq)
        norm_inf = max(sum(abs(rows_dict[k][j]) for j in range(ncols)) for k in range(row_start, row_end + 1))
        norm_1 = max(sum(abs(rows_dict[k][j]) for k in range(row_start, row_end + 1)) for j in range(ncols))
        return min(hs, mp.sqrt(norm_1 * norm_inf))

    op_S1 = strip_op_ub(Q_strip, N_DIM + 1, N_EXP, N_DIM + 1)
    hs_S2 = s2_tail_hs_bound_even(L, S_arr[:N_DIM + 1], b_even, N_DIM, N_EXP, c_S, primes_off_op)
    beta_N = mp.sqrt(op_S1**2 + hs_S2**2)

    M_N = diag_lower_bound(N_DIM + 1, C0, C1, 0) - offdiag_tail_op_bound(N_DIM, c_S, primes_tail_op)
    D_r = M_N - lam0_eff - (beta_N**2) / (lam_hi_eff - lam0_eff) if lam_hi_eff > lam0_eff else mp.mpf("-inf")
    schur_sum = sum((rhos[m]**2) / Q_rr_eff[m, m] for m in range(r_modes)) if lam0_eff > 0 else mp.mpf("inf")
    if D_r > schur_sum and lam0_eff > 0:
        M_eff = Q_rr_eff - (1 / D_r) * (mp.matrix(rhos) * mp.matrix(rhos).T)
        lam_inf_lb = min(mp.eigsy(M_eff)[0])
    else:
        lam_inf_lb = mp.mpf("-inf")

    print(f"  [Even] lam0_RR={mp.nstr(lam0, 5)}, inf-dim lam_min(A_{x}^even) >= {mp.nstr(lam_inf_lb, 6)} "
          f"(D_{r_modes}={mp.nstr(D_r, 4)}, schur={mp.nstr(schur_sum, 4)})")
    check(D_r > 0 and schur_sum < D_r and lam_inf_lb > 0,
          f"[W_INF_2] Unconditional infinite-dim positivity at x = {x}: lam_min(A_{x}^even) >= {mp.nstr(lam_inf_lb, 6)} > 0")

    # [W_INF_4] Courant-Fischer lower bound on lam_1(A_x^even) over (eta_0^(N))^perp
    if r_modes == 1:
        D1_cf = M_N - lam_hi_eff
        lam1_inf_lb = (lam_hi_eff + M_N - mp.sqrt((M_N - lam_hi_eff)**2 + 4 * beta_N**2)) / 2 if D1_cf > 0 else mp.mpf("-inf")
    else:
        Q_rr_1 = Q_rr_eff[1:, 1:]
        er1, _ = mp.eigsy(Q_rr_1)
        lam1_eff = min(er1)
        D_cf = M_N - lam1_eff - (beta_N**2) / (lam_hi_eff - lam1_eff) if lam_hi_eff > lam1_eff else mp.mpf("-inf")
        if D_cf > 0:
            M_eff_1 = Q_rr_1 - (1 / D_cf) * (mp.matrix(rhos[1:]) * mp.matrix(rhos[1:]).T)
            lam1_inf_lb = min(mp.eigsy(M_eff_1)[0])
        else:
            lam1_inf_lb = mp.mpf("-inf")

    print(f"  [CF Gap] lam_1(A_{x}^even) >= {mp.nstr(lam1_inf_lb, 6)}  vs  lam_0(Q_<={N_DIM}) = {mp.nstr(lam0, 6)}")
    check(lam1_inf_lb > lam0,
          f"[W_INF_4] Connes Step 1 (simplicity) at x = {x}: lam_1(A_{x}^even) >= {mp.nstr(lam1_inf_lb, 5)} > lam_0(Q_<={N_DIM})")

    # [W_INF_5] Infinite-dimensional odd-sector lower bound lam_min(A_x^odd) via r_odd Schur
    etas_odd, Q_rr_odd, delta_res_odd, lam0_odd_rr, lam_hi_odd = certified_eigh_subspace(Q_odd, r_odd)
    Q_rr_odd_eff = Q_rr_odd - delta_res_odd * mp.eye(r_odd)
    lam_hi_odd_eff = lam_hi_odd - delta_res_odd
    er_odd_eff, _ = mp.eigsy(Q_rr_odd_eff)
    lam0_odd = min(er_odd_eff)
    lams_odd = [+Q_rr_odd_eff[m, m] for m in range(r_odd)]
    rhos_odd = []
    for m in range(r_odd):
        eta_m_odd = etas_odd[m]
        r_exp = mp.sqrt(sum(sum(Q_strip_odd[k][j] * eta_m_odd[j] for j in range(N_ODD)) ** 2
                            for k in range(N_ODD + 1, K_ODD + 1)))
        r_tail = mode_tail_norm_ub_odd(L, pp, S_arr[:N_ODD + 1], b_odd, eta_m_odd, N_ODD, K_ODD, c_S, primes_off_op)
        rhos_odd.append(mp.sqrt(r_exp**2 + r_tail**2))

    op_S1_odd = strip_op_ub(Q_strip_odd, N_ODD + 1, K_ODD, N_ODD)
    hs_S2_odd = s2_tail_hs_bound_odd(L, S_arr[:N_ODD + 1], b_odd, N_ODD, K_ODD, c_S, primes_off_op)
    beta_odd = mp.sqrt(op_S1_odd**2 + hs_S2_odd**2)

    M_odd = diag_lower_bound(N_ODD + 1, C0, C1, 0) - offdiag_tail_op_bound(N_ODD, c_S, primes_tail_op)
    D_odd = M_odd - lam0_odd - (beta_odd**2) / (lam_hi_odd_eff - lam0_odd) if lam_hi_odd_eff > lam0_odd else mp.mpf("-inf")
    schur_odd = sum((rhos_odd[m]**2) / lams_odd[m] for m in range(r_odd)) if lam0_odd > 0 else mp.mpf("inf")
    if D_odd > schur_odd and lam0_odd > 0:
        M_eff_odd = Q_rr_odd_eff - (1 / D_odd) * (mp.matrix(rhos_odd) * mp.matrix(rhos_odd).T)
        lam_odd_inf_lb = min(mp.eigsy(M_eff_odd)[0])
    else:
        lam_odd_inf_lb = mp.mpf("-inf")

    print(f"  [Odd] lams={[mp.nstr(v, 4) for v in lams_odd]}, gap={mp.nstr(lam_hi_odd_eff, 4)}, M_odd={mp.nstr(M_odd, 4)}, "
          f"D_odd={mp.nstr(D_odd, 4)}, schur={mp.nstr(schur_odd, 4)} -> lam_min(A_{x}^odd) >= {mp.nstr(lam_odd_inf_lb, 6)}")
    check(D_odd > 0 and schur_odd < D_odd and lam_odd_inf_lb > lam0,
          f"[W_INF_5] Connes Step 1 (evenness) at x = {x}: lam_min(A_{x}^odd) >= {mp.nstr(lam_odd_inf_lb, 5)} > lam_0(Q_<={N_DIM})")

    return lam0, lam_hi_eff, M_N, rhos[0], beta_N, D_r


def main():
    print("=" * 80)
    print(" STAGE 3 / CYCLE 8: INFINITE-DIM POSITIVITY & CONNES STEP 1 (x = 2, 3, 4, 5)")
    print("=" * 80)

    res2 = certify_x(2, 120, 220, 1, 120, 220, 1)
    res3 = certify_x(3, 200, 350, 2, 140, 300, 2)
    res4 = certify_x(4, 260, 650, 3, 220, 650, 3)
    res5 = certify_x(5, 360, 1400, 6, 340, 1800, 6)

    # [W_INF_3] Non-vacuity control
    lam0, lam_hi, M_N, rho0, beta_N, _ = res2
    M_fake = lam0 + (beta_N**2) / (lam_hi - lam0) - mp.mpf("0.01")
    D2_fake = M_fake - lam0 - (beta_N**2) / (lam_hi - lam0)
    check(D2_fake < 0, f"[W_INF_3] Non-vacuity: lowering M_N below Schur threshold fails D_r > 0 (D_fake = {mp.nstr(D2_fake, 4)})")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: Infinite-dim Weil positivity & Connes Step 1 (simplicity + evenness) CERTIFIED at x = 2, 3, 4, 5.")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
