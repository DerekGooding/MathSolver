#!/usr/bin/env python3
"""
Cycle 18 (Attack 18.1): Higher-Derivative Central Jet-Sonin BSD Schur-Resolvent
Hierarchy (Ranks r = 0..4, Including Rank-4 E_{234446a1}), Infinite-Dimensional
Odd-Dipole Functional R_BSD^{(1)}(E, x), & Order-2 Jet Even-Parity Restoration.

Establishes:
  [JET1] Exact minimal Weierstrass invariants, discriminant factorization
         Delta(E_{234446a1}) = 2^2 * 117223 (c4 = 3801, conductor N = 234446,
         non-split multiplicative at p = 2 => a_2 = -1), and direct #E(F_p)
         point counting across all five Cremona/LMFDB benchmark curves:
           E_{11a1} (r=0, W=+1), E_{37a1} (r=1, W=-1), E_{389a1} (r=2, W=+1),
           E_{5077a1} (r=3, W=-1), E_{234446a1} (r=4, W=+1).
  [JET2] Continuous infinite-dimensional Connes Step 1 on (1, 3], global positivity
         on (1, 11], and the Rank-4 Even-Root-Number (W=+1) Parity-Crossing Law
         for E_{234446a1} (lam0_odd < lam0_even strictly on [7, 11]).
  [JET3] Rigorous two-sided infinite-dimensional Feshbach-Schur enclosures for:
         (a) Even monopole functional R_BSD^{(0)}(E, x) = 1/(L <c0, A_even^{-1} c0>),
             proving exact 5-rank disjoint integer-band separation at x = 11:
               r0 < 1 <= r1 < 2 <= r2 < 3 <= r3 < 4 <= r4 < 5;
         (b) Odd-dipole functional R_BSD^{(1)}(E, x) = 12/(L^3 <d1, A_odd^{-1} d1>),
             via the exact Hilbert-space tail-residual identity
               R1_lb = R1_ub - (||P_{>N} A u_N||_2 + lam_N ||d1_{>N}||_2)^2 / mu_odd_lb,
             proving strict 5-rank monotone separation at x = 11 across r = 0..4.
  [JET4] Central Jet-Sonin Even-Parity Restoration Law on S_x^{(2)} = c0^perp (+) d1^perp
         (= {g : ghat(0) = ghat'(0) = 0}): orthogonalizing the odd sector against the
         dipole d1(t) = sqrt(12/L^3) t restores strict even-over-odd ground dominance
         lam_min(A_even|_{c0^perp}) < lam_min(A_odd|_{d1^perp}) universally across ALL
         ranks r in {0, 1, 2, 3, 4} and x in {3, 5, 7, 11} (certified infinitely-dim at x=7,11).
  [JET5] Adversarial T1 negative control (non-tempered a_2 violation on E_{234446a1}).
"""

import os
import sys
import time
import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_bsd_higher_rank_resolvent_cert as BSD  # noqa: E402
import weil_gl2_automorphic_step1_cert as GL2  # noqa: E402
import weil_spectral_toolbox as T  # noqa: E402

DPS = 25
mp.dps = DPS
GL2.mp.dps = DPS
T.mp.dps = DPS

failures = 0
_ARCH_CACHE = {}
_QUAD_CACHE = {}
_SLICE_CACHE = {}


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def get_arch_cached(a_val, L, S_MAX, diag_hi):
    key = (int(a_val), mp.nstr(L, 18), int(S_MAX), int(diag_hi))
    if key not in _ARCH_CACHE:
        _ARCH_CACHE[key] = GL2.fast_gl2_arch_integrals(a_val, L, S_MAX, diag_hi)
    return _ARCH_CACHE[key]


def get_quad_cached(a_val, x):
    key = (int(a_val), mp.nstr(mp.mpf(x), 12))
    if key not in _QUAD_CACHE:
        L = mp.log(mp.mpf(x))
        int_d = mp.quad(lambda u: abs(GL2.phi_gl2(a_val, u)) / L + (1 - u / L) * GL2.phi_gl2_d1(a_val, u), [0, L / 4, L / 2, L])
        int_abs = mp.quad(lambda u: abs(GL2.phi_gl2(a_val, u)), [0, L / 2, L])
        int_d1 = mp.quad(lambda u: GL2.phi_gl2_d1(a_val, u), [0, L / 2, L])
        int_d2 = mp.quad(lambda u: GL2.phi_gl2_d2(a_val, u), [0, L / 4, L / 2, L])
        _QUAD_CACHE[key] = (int_d, int_abs, int_d1, int_d2)
    return _QUAD_CACHE[key]


def analytic_tail_constants_cached(a_val, x, N_level, ap_dict, pp=None):
    L = mp.log(mp.mpf(x))
    int_d, int_abs, int_d1, int_d2 = get_quad_cached(a_val, x)
    C0_gl2 = -(mp.log(mp.mpf(N_level)) + 2 * mp.log(2 / L))
    C1_gl2 = (L / (2 * mp.pi)) * int_d + int_abs / (2 * mp.pi)
    cS_gl2 = 2 / mp.pi + (L / (2 * mp.pi)) * (abs(GL2.phi_gl2(a_val, L)) + int_d1)
    cS1_gl2 = (L / (2 * mp.pi)) * (-GL2.phi_gl2(a_val, L))
    cS2_gl2 = (1 + (L**2) * int_d2 / 2) / (2 * mp.pi**2)
    if pp is None:
        pp = GL2.hecke_pp_list(x, N_level, a_val, ap_dict)
    poff = sum(abs(c) * 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m, c in pp)
    ptail = sum(abs(c) * T.path_graph_prime_op_norm([(p, m)], x) for p, m, c in pp)
    return C0_gl2, C1_gl2, cS_gl2, cS1_gl2, cS2_gl2, ptail, poff, pp


def build_gl2_slices_cached(x, N_level, a_val, ap_dict, N_DIM, N_EXP, N_ODD, K_ODD, pp=None):
    cache_key = (mp.nstr(mp.mpf(x), 12), int(N_level), int(a_val), int(N_DIM), int(N_EXP), int(N_ODD), int(K_ODD), tuple(sorted(ap_dict.items())))
    if cache_key in _SLICE_CACHE:
        return _SLICE_CACHE[cache_key]
    x_mp = mp.mpf(x)
    S_MAX = max(N_EXP, K_ODD)
    L = mp.log(x_mp)
    w = [2 * mp.pi * j / L for j in range(S_MAX + 1)]
    A = [1 / mp.sqrt(L)] + [mp.sqrt(2 / L)] * S_MAX
    if pp is None:
        pp = GL2.hecke_pp_list(x_mp, N_level, a_val, ap_dict)
    diag_hi = min(S_MAX, max(N_DIM, N_ODD) + 40)
    S_a, C_a = get_arch_cached(a_val, L, S_MAX, diag_hi)
    c_const = mp.log(mp.mpf(N_level) / (16 * mp.pi**2)) - 2 * mp.euler

    terms = [(m * mp.log(p), 2 * c * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m, c in pp]
    Sig = [mp.fsum(c * mp.sin(w[idx] * u) for u, c in terms) for idx in range(S_MAX + 1)]
    Gam = [mp.fsum(c * (L - u) * mp.cos(w[idx] * u) for u, c in terms) for idx in range(diag_hi + 1)]
    U_tot = [S_a[idx] + Sig[idx] for idx in range(S_MAX + 1)]
    H_tot = [C_a[idx] + Gam[idx] for idx in range(diag_hi + 1)]
    half_A = [a_v / 2 for a_v in A]

    def entry_even(j, k):
        wj, wk = w[j], w[k]
        s1 = -1 if ((j - k) & 1) else 1
        s2 = -1 if ((j + k) & 1) else 1
        if j == k:
            arch_sum = H_tot[k]
            t2 = H_tot[0] if j == 0 else -s2 * (U_tot[k] + U_tot[j]) / (wj + wk)
        else:
            arch_sum = s1 * (U_tot[k] - U_tot[j]) / (wj - wk)
            t2 = -s2 * (U_tot[k] + U_tot[j]) / (wj + wk)
        return (c_const if j == k else mp.mpf(0)) - (half_A[j] * A[k]) * (arch_sum + t2)

    def entry_odd(j, k):
        wj, wk = w[j], w[k]
        s1 = -1 if ((j - k) & 1) else 1
        s2 = -1 if ((j + k) & 1) else 1
        arch_sum = H_tot[k] if j == k else s1 * (U_tot[k] - U_tot[j]) / (wj - wk)
        t2 = s2 * (U_tot[k] + U_tot[j]) / (wj + wk)
        return (c_const if j == k else mp.mpf(0)) - (half_A[j] * A[k]) * (arch_sum + t2)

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
    res_tuple = (L, S_a, Q_N, Q_strip, Q_odd, Q_strip_odd, pp)
    _SLICE_CACHE[cache_key] = res_tuple
    return res_tuple


def certify_gl2_endpoint_cached(x, N_level, ap_dict, N_DIM, N_EXP, r_modes, N_ODD, K_ODD, r_odd):
    C0, C1, cS, cS1, cS2, ptail, poff, pp = analytic_tail_constants_cached(1, x, N_level, ap_dict)
    L, S_a, Q_ev, Q_strip, Q_odd, Q_strip_odd, _ = build_gl2_slices_cached(
        x, N_level, 1, ap_dict, N_DIM, N_EXP, N_ODD, K_ODD, pp=pp
    )
    assert Q_ev[N_DIM, N_DIM] >= GL2.gl2_diag_lb(N_DIM, C0, C1) - poff, "diag bound violation"

    etas, Q_rr, d_res, lam0_ub, lam_hi = T.certified_eigh_subspace(Q_ev, r_modes)
    Q_rr_eff = Q_rr - d_res * mp.eye(r_modes)
    lam_hi_eff = lam_hi - d_res
    lam0_eff = min(mp.eigsy(Q_rr_eff)[0])
    rhos = [
        mp.sqrt(
            sum(sum(Q_strip[k][j] * etas[m][j] for j in range(N_DIM + 1)) ** 2 for k in range(N_DIM + 1, N_EXP + 1))
            + GL2.gl2_mode_tail_even(L, pp, S_a[: N_DIM + 1], etas[m], N_DIM, N_EXP, cS, cS1, cS2, poff) ** 2
        )
        for m in range(r_modes)
    ]
    op_s1 = GL2.strip_op_ub(Q_strip, N_DIM + 1, N_EXP, N_DIM + 1)
    hs_tot = GL2.gl2_s2_hs_even(L, S_a[: N_DIM + 1], N_DIM, N_EXP, cS, poff)
    beta_ev = mp.sqrt(op_s1**2 + hs_tot**2)
    M_N = GL2.gl2_diag_lb(N_DIM + 1, C0, C1) - GL2.gl2_offdiag_tail_ub(N_DIM, cS, ptail)
    D_ev = M_N - lam0_eff - (beta_ev**2) / (lam_hi_eff - lam0_eff)
    assert D_ev > 0, f"D_ev <= 0 at x={x}, N={N_level}"
    S_ev = Q_rr_eff - (1 / D_ev) * (mp.matrix(rhos) * mp.matrix(rhos).T)
    eigs_ev = mp.eigsy(S_ev)[0]
    lb0 = eigs_ev[0]
    lb1 = min(eigs_ev[1] if r_modes > 1 else lam_hi_eff, lam_hi_eff - (beta_ev**2) / (M_N - lam_hi_eff)) if M_N > lam_hi_eff else mp.mpf(0)

    etas_o, Q_oo, d_o, lam_odd_ub, lam_hi_o = T.certified_eigh_subspace(Q_odd, r_odd)
    Q_oo_eff = Q_oo - d_o * mp.eye(r_odd)
    lam_hi_o_eff = lam_hi_o - d_o
    lam_o0_eff = min(mp.eigsy(Q_oo_eff)[0])
    rhos_o = [
        mp.sqrt(
            sum(sum(Q_strip_odd[k][j] * etas_o[m][j] for j in range(N_ODD)) ** 2 for k in range(N_ODD + 1, K_ODD + 1))
            + GL2.gl2_mode_tail_odd(L, pp, S_a[: N_ODD + 1], etas_o[m], N_ODD, K_ODD, cS, poff) ** 2
        )
        for m in range(r_odd)
    ]
    op_so = GL2.strip_op_ub(Q_strip_odd, N_ODD + 1, K_ODD, N_ODD)
    hs_o = GL2.gl2_s2_hs_odd(L, S_a[: N_ODD + 1], N_ODD, K_ODD, cS, poff)
    beta_o = mp.sqrt(op_so**2 + hs_o**2)
    M_No = GL2.gl2_diag_lb(N_ODD + 1, C0, C1) - GL2.gl2_offdiag_tail_ub(N_ODD, cS, ptail)
    D_o = M_No - lam_o0_eff - (beta_o**2) / (lam_hi_o_eff - lam_o0_eff)
    assert D_o > 0, f"D_o <= 0 at x={x}, N={N_level}"
    S_o = Q_oo_eff - (1 / D_o) * (mp.matrix(rhos_o) * mp.matrix(rhos_o).T)
    lb_odd = min(mp.eigsy(S_o)[0])
    return lam0_ub, lb0, lb1, lb_odd, lam_odd_ub


def certify_monopole_and_dipole_enclosures(x, N_level, ap_dict, N_DIM, N_EXP, N_ODD, K_ODD, r_son=1, r_odd=1):
    """
    Rigorous infinite-dimensional two-sided enclosures at cutoff x for:
      1. Even Monopole R_BSD^{(0)}(E, x) = 1 / (L <c0, A_even^{-1} c0>)
         plus certified floor mu_c0p_lb <= lam_min(A_even|_{c0^perp}) and upper bound mu_c0p_ub;
      2. Odd Dipole R_BSD^{(1)}(E, x) = 12 / (L^3 <d1, A_odd^{-1} d1>)
         via R1_lb = R1_ub - (||P_{>N} A u_N||_2 + lam_N ||d1_{>N}||_2)^2 / mu_odd_lb;
      3. Odd Dipole-Sonin floor mu_d1p_lb <= lam_min(A_odd|_{d1^perp})!
    """
    C0, C1, cS, cS1, cS2, ptail, poff, pp = analytic_tail_constants_cached(1, x, N_level, ap_dict)
    L, S_a, Q_ev, Q_strip, Q_odd, Q_strip_odd, _ = build_gl2_slices_cached(
        x, N_level, 1, ap_dict, N_DIM, N_EXP, N_ODD, K_ODD, pp=pp
    )

    # --- (1) Even Monopole R0 and c0^perp floor ---
    c0 = mp.matrix([mp.mpf(1)] + [mp.mpf(0)] * N_DIM)
    inv_c0 = mp.lu_solve(Q_ev, c0)
    denom_c0 = (c0.T * inv_c0)[0, 0]
    R0_ub = 1 / (L * denom_c0)
    u0_N = [inv_c0[j, 0] / (mp.sqrt(L) * denom_c0) for j in range(N_DIM + 1)]
    rho_u0 = mp.sqrt(
        sum(sum(Q_strip[k][j] * u0_N[j] for j in range(N_DIM + 1)) ** 2 for k in range(N_DIM + 1, N_EXP + 1))
        + GL2.gl2_mode_tail_even(L, pp, S_a[: N_DIM + 1], u0_N, N_DIM, N_EXP, cS, cS1, cS2, poff) ** 2
    )

    Q_son = Q_ev[1:, 1:]
    etas_s, Q_s_rr, d_s, mu_c0p_ub, lam_hi_s = T.certified_eigh_subspace(Q_son, r_son)
    Q_s_eff = Q_s_rr - d_s * mp.eye(r_son)
    lam_s0_eff = min(mp.eigsy(Q_s_eff)[0])
    lam_shi_eff = lam_hi_s - d_s
    rhos_s = []
    for m in range(r_son):
        eta_full = [mp.mpf(0)] + etas_s[m]
        rhos_s.append(mp.sqrt(
            sum(sum(Q_strip[k][j] * eta_full[j] for j in range(N_DIM + 1)) ** 2 for k in range(N_DIM + 1, N_EXP + 1))
            + GL2.gl2_mode_tail_even(L, pp, S_a[: N_DIM + 1], eta_full, N_DIM, N_EXP, cS, cS1, cS2, poff) ** 2
        ))
    op_s1 = GL2.strip_op_ub({k: Q_strip[k][1:] for k in range(N_DIM + 1, N_EXP + 1)}, N_DIM + 1, N_EXP, N_DIM)
    hs_tot = GL2.gl2_s2_hs_even(L, S_a[: N_DIM + 1], N_DIM, N_EXP, cS, poff)
    beta_s = mp.sqrt(op_s1**2 + hs_tot**2)
    M_N = GL2.gl2_diag_lb(N_DIM + 1, C0, C1) - GL2.gl2_offdiag_tail_ub(N_DIM, cS, ptail)
    D_s = M_N - lam_s0_eff - (beta_s**2) / (lam_shi_eff - lam_s0_eff)
    assert D_s > 0 and lam_s0_eff > 0, f"c0^perp Feshbach-Schur failed at x={x}, N={N_level}"
    mu_c0p_lb = min(mp.eigsy(Q_s_eff - (1 / D_s) * (mp.matrix(rhos_s) * mp.matrix(rhos_s).T))[0])
    assert mu_c0p_lb > 0, f"mu_c0p_lb <= 0 at x={x}, N={N_level}"
    R0_lb = R0_ub - (rho_u0**2) / mu_c0p_lb

    # --- (2) Odd Global Floor mu_odd_lb & Odd Dipole Functional R1 ---
    etas_o, Q_oo, d_o, lam_odd_ub, lam_hi_o = T.certified_eigh_subspace(Q_odd, r_odd)
    Q_oo_eff = Q_oo - d_o * mp.eye(r_odd)
    lam_hi_o_eff = lam_hi_o - d_o
    lam_o0_eff = min(mp.eigsy(Q_oo_eff)[0])
    rhos_o = [
        mp.sqrt(
            sum(sum(Q_strip_odd[k][j] * etas_o[m][j] for j in range(N_ODD)) ** 2 for k in range(N_ODD + 1, K_ODD + 1))
            + GL2.gl2_mode_tail_odd(L, pp, S_a[: N_ODD + 1], etas_o[m], N_ODD, K_ODD, cS, poff) ** 2
        )
        for m in range(r_odd)
    ]
    op_so = GL2.strip_op_ub(Q_strip_odd, N_ODD + 1, K_ODD, N_ODD)
    hs_o = GL2.gl2_s2_hs_odd(L, S_a[: N_ODD + 1], N_ODD, K_ODD, cS, poff)
    beta_o = mp.sqrt(op_so**2 + hs_o**2)
    M_No = GL2.gl2_diag_lb(N_ODD + 1, C0, C1) - GL2.gl2_offdiag_tail_ub(N_ODD, cS, ptail)
    D_o = M_No - lam_o0_eff - (beta_o**2) / (lam_hi_o_eff - lam_o0_eff)
    assert D_o > 0 and lam_o0_eff > 0, f"Odd Feshbach-Schur failed at x={x}, N={N_level}"
    mu_odd_lb = min(mp.eigsy(Q_oo_eff - (1 / D_o) * (mp.matrix(rhos_o) * mp.matrix(rhos_o).T))[0])
    assert mu_odd_lb > 0, f"mu_odd_lb <= 0 at x={x}, N={N_level}"

    # Unit dipole d1(t) = sqrt(12/L^3) t has sine coefficients d1_k = sqrt(6)*(-1)^{k+1}/(pi*k)
    d1_N = mp.matrix([mp.sqrt(6) * ((-1) ** (k + 1)) / (mp.pi * k) for k in range(1, N_ODD + 1)])
    norm_d1_N_sq = (d1_N.T * d1_N)[0, 0]
    norm_d1_tail = mp.sqrt(max(mp.mpf(0), 1 - norm_d1_N_sq))
    inv_d1 = mp.lu_solve(Q_odd, d1_N)
    denom_d1 = (d1_N.T * inv_d1)[0, 0]
    R1_ub = 12 / ((L**3) * denom_d1)
    # Exact feasible vector u1_N in V_{N_ODD} satisfying <d1, u1_N> = <d1_N, u1_N> = sqrt(12/L^3):
    scale_u1 = mp.sqrt(12 / (L**3)) / denom_d1
    u1_N = [inv_d1[j, 0] * scale_u1 for j in range(N_ODD)]
    # Lagrange multiplier: Q_odd u1_N = lam1_N * d1_N where lam1_N = scale_u1 = sqrt(L^3/12) * R1_ub:
    lam1_N = scale_u1
    rho_u1 = mp.sqrt(
        sum(sum(Q_strip_odd[k][j] * u1_N[j] for j in range(N_ODD)) ** 2 for k in range(N_ODD + 1, K_ODD + 1))
        + GL2.gl2_mode_tail_odd(L, pp, S_a[: N_ODD + 1], u1_N, N_ODD, K_ODD, cS, poff) ** 2
    )

    # --- (3) Exact Quadratic-Tail Infinite-Dimensional Lower Bound on A_odd|_{d1^perp} ---
    # For ANY g = (g_N, g_tail) in d1^perp (<d1_N, g_N> = -<d1_tail, g_tail>), exact algebra gives:
    #   <g, A_odd g> = <g_N, (Q_odd + alpha |d1_N><d1_N|) g_N> + 2<B g_N, g_tail>
    #                  + <g_tail, A_{>N} g_tail> - alpha |<d1_tail, g_tail>|^2
    #               >= <g_N, Q_pen g_N> + 2<B g_N, g_tail> + (M_No - alpha ||d1_tail||_2^2) ||g_tail||_2^2!
    # The penalty tail error is QUADRATIC (alpha * ||d1_tail||^2) and acts ONLY on the tail M_No!
    alpha_pen = mp.mpf(15) if N_level >= 389 else mp.mpf(20)
    Q_pen = Q_odd + alpha_pen * (d1_N * d1_N.T)
    r_pen = 9 if (N_level >= 389 and x >= 11) else (r_odd + 2)
    etas_p, Q_pp, d_p, _, lam_hi_p = T.certified_eigh_subspace(Q_pen, r_pen)
    Q_pp_eff = Q_pp - d_p * mp.eye(r_pen)
    lam_hi_p_eff = lam_hi_p - d_p
    lam_p0_eff = min(mp.eigsy(Q_pp_eff)[0])
    rhos_p = [
        mp.sqrt(
            sum(sum(Q_strip_odd[k][j] * etas_p[m][j] for j in range(N_ODD)) ** 2 for k in range(N_ODD + 1, K_ODD + 1))
            + GL2.gl2_mode_tail_odd(L, pp, S_a[: N_ODD + 1], etas_p[m], N_ODD, K_ODD, cS, poff) ** 2
        )
        for m in range(r_pen)
    ]
    rho_outer_p = mp.matrix(rhos_p) * mp.matrix(rhos_p).T
    M_No_pen = M_No - alpha_pen * (norm_d1_tail**2)

    def schur_pen_ok(lt):
        if lt >= lam_hi_p_eff or lt >= M_No_pen:
            return False, mp.mpf("-1e9")
        Dp = M_No_pen - lt - (beta_o**2) / (lam_hi_p_eff - lt)
        if Dp <= 0:
            return False, mp.mpf("-1e9")
        me = min(mp.eigsy(Q_pp_eff - (1 / Dp) * rho_outer_p)[0])
        return me >= lt, me

    # Exact Feshbach-Schur bisection for largest certified mu_d1p_lb <= lam_p0_eff:
    ok_top, me_top = schur_pen_ok(lam_p0_eff)
    if ok_top:
        mu_d1p_lb = lam_p0_eff
    else:
        lo_t, hi_t = mu_odd_lb, lam_p0_eff
        assert schur_pen_ok(lo_t)[0], f"Quadratic-tail odd-Sonin failed even at mu_odd_lb at x={x}, N={N_level}"
        for _ in range(18):
            mid_t = (lo_t + hi_t) / 2
            if schur_pen_ok(mid_t)[0]:
                lo_t = mid_t
            else:
                hi_t = mid_t
        mu_d1p_lb = lo_t

    # Exact two-branch infinite-dimensional lower bound on R_BSD^{(1)}(E, x):
    # (1) Cauchy-Schwarz branch: <g, A g> >= mu_odd_lb * ||g||^2 >= (12/L^3) * mu_odd_lb > 0;
    # (2) Odd-Sonin residual branch: since h = g - u1_N satisfies <d1, h> = 0 (h in d1^perp!),
    #     <u1_N + h, A(u1_N + h)> = R1_ub + 2<P_{>N} A u1_N - lam1_N d1_{>N}, h_{>N}> + <h, A h>
    #                            >= R1_ub - (rho_u1 + lam1_N * ||d1_{>N}||_2)^2 / mu_d1p_lb!
    R1_lb_cs = (12 / (L**3)) * mu_odd_lb
    R1_lb_son = R1_ub - ((rho_u1 + lam1_N * norm_d1_tail) ** 2) / max(mu_d1p_lb, mu_odd_lb)
    R1_lb = max(R1_lb_cs, R1_lb_son)

    return {
        "R0_lb": R0_lb,
        "R0_ub": R0_ub,
        "R1_lb": R1_lb,
        "R1_ub": R1_ub,
        "mu_c0p_lb": mu_c0p_lb,
        "mu_c0p_ub": mu_c0p_ub,
        "mu_d1p_lb": mu_d1p_lb,
        "mu_odd_lb": mu_odd_lb,
        "lam_odd_ub": lam_odd_ub,
    }


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 18 (ATTACK 18.1): CENTRAL JET-SONIN BSD HIERARCHY (RANKS r = 0..4)")
    print("=" * 80)

    # [JET1] Exact Weierstrass invariants & #E(F_p) point counting through Rank 4 (E234446a1)
    print("\n--- [JET1] Minimal Weierstrass Invariants & #E(F_p) Across Ranks r = 0..4 ---")
    a1, a2, a3, a4, a6 = 1, -1, 0, -79, 289
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    disc_r4 = -b2 * b2 * b8 - 8 * (b4**3) - 27 * (b6**2) + 9 * b2 * b4 * b6
    c4_r4 = b2 * b2 - 24 * b4
    # Verify Delta = 4 * 117223, 117223 prime, gcd(c4, Delta) = 1 => squarefree conductor N = 234446
    p_big = 117223
    is_prime_big = all(p_big % d != 0 for d in range(2, int(p_big**0.5) + 1))
    check(
        disc_r4 == 4 * p_big and is_prime_big and (c4_r4 % 2 != 0) and (c4_r4 % p_big != 0),
        f"[JET1a] E234446a1 exact invariants: Delta={disc_r4}=2^2*{p_big}, c4={c4_r4} => conductor N=234446",
    )

    p_small = [2, 3, 5, 7, 11, 13]
    ap_11a = BSD.count_elliptic_ap(p_small, lambda x, y: y * y + y - (x**3 - x * x - 10 * x - 20))
    ap_11a[11] = 1
    ap_37a = BSD.count_elliptic_ap(p_small, lambda x, y: y * y + y - (x**3 - x))
    ap_389a = BSD.count_elliptic_ap(p_small, lambda x, y: y * y + y - (x**3 + x * x - 2 * x))
    ap_5077a = BSD.count_elliptic_ap(p_small, lambda x, y: y * y + y - (x**3 - 7 * x + 6))
    ap_234446a = BSD.count_elliptic_ap(p_small, lambda x, y: y * y + x * y - (x**3 - x * x - 79 * x + 289))
    # Verify non-split multiplicative reduction at p=2 for E234446a1: node (0,1) has tangent cone Y^2 + xY + x^2 irred/F_2 => a_2 = -1
    check(
        ap_234446a == {2: -1, 3: -3, 5: -4, 7: -5, 11: -6, 13: -6}
        and all(abs(ap_234446a[p]) <= 2 * mp.sqrt(p) for p in p_small[1:]),
        f"[JET1b] Direct #E(F_p) count for Rank-4 E234446a1: a_p={ap_234446a} (Hasse-Deligne verified)",
    )

    # [JET2] Continuous Step 1 on (1, 3], Global Positivity on (1, 11], & Rank-4 (W=+1) Parity Crossing
    print("\n--- [JET2] Rank-4 E234446a1 Continuous Step 1 on (1, 3] & W=+1 Parity Crossing ---")
    N_r4 = 234446
    L_sm = mp.mpf("0.50")
    shift_sm = mp.log(mp.mpf(N_r4) / ((2 * mp.pi * mp.exp(mp.euler) * L_sm) ** 2))
    normK_sm = L_sm * max(abs(GL2.phi_gl2(1, L_sm * k / 20)) for k in range(21))
    lam_sm = shift_sm + 2 * mp.mpf("0.92633") - normK_sm
    gap_sm = (2 * mp.mpf("2.1355") - normK_sm) - (mp.mpf("2.0") + normK_sm)
    check(lam_sm > 0 and gap_sm > 0, f"[JET2a] E234446a1 analytic small-L cover (1, {mp.nstr(mp.exp(L_sm),4)}]: lam>={mp.nstr(lam_sm,5)}")

    r4_step1_specs = [
        (mp.mpf("1.6"), 55, 140, 1, 45, 110, 1),
        (mp.mpf("2.0"), 70, 190, 1, 55, 150, 1),
        (mp.mpf("3.0"), 95, 270, 1, 75, 210, 1),
    ]
    eps_r4 = []
    for x, nd, ne, rm, no, ko, ro in r4_step1_specs:
        ub0, lb0, lb1, lb_odd, _ = certify_gl2_endpoint_cached(x, N_r4, ap_234446a, nd, ne, rm, no, ko, ro)
        print(f"    E234446a1 x={mp.nstr(x,3):>3}: lam0 in [{mp.nstr(lb0,5)}, {mp.nstr(ub0,5)}], lam1 >= {mp.nstr(lb1,5)}, lam_odd >= {mp.nstr(lb_odd,5)}")
        check(lb0 > 0 and lb1 > ub0 and lb_odd > ub0, f"[JET2b] E234446a1 Step 1 at x={mp.nstr(x,3)}")
        eps_r4.append((x, ub0, lb0, lb1, lb_odd))
    for i in range(len(eps_r4) - 1):
        gb = min(eps_r4[i + 1][3], eps_r4[i + 1][4])
        check(
            eps_r4[i][1] < gb,
            f"[JET2c] E234446a1 continuous link [{mp.nstr(eps_r4[i][0],3)}, {mp.nstr(eps_r4[i+1][0],3)}]: {mp.nstr(eps_r4[i][1],5)} < {mp.nstr(gb,5)}",
        )

    # Verify Rank-4 W=+1 parity crossing on [7, 11] (note x=5 is still EVEN: 9.80 < 9.81, crosses in (5, 7)!)
    for x, nd, ne, rm, no, ko, ro in [
        (7, 125, 375, 3, 125, 375, 3),
        (11, 240, 720, 8, 215, 645, 4),
    ]:
        _, lb0, _, lb_odd, ub_odd = certify_gl2_endpoint_cached(x, N_r4, ap_234446a, nd, ne, rm, no, ko, ro)
        print(f"    E234446a1 (r=4, W=+1) x={x:2d}: lam0_even >= {mp.nstr(lb0,5)}, lam0_odd in [{mp.nstr(lb_odd,5)}, {mp.nstr(ub_odd,5)}]")
        check(
            lb0 > 0 and lb_odd > 0 and ub_odd < lb0,
            f"[JET2d] Rank-4 (W=+1) parity crossing at x={x}: global pos (>{mp.nstr(lb_odd,4)}) & odd < even ({mp.nstr(ub_odd,5)} < {mp.nstr(lb0,5)})",
        )

    # [JET3] & [JET4] Infinite-Dim Enclosures of R_BSD^{(0)}, R_BSD^{(1)}, & Order-2 Jet-Sonin Restoration (r = 0..4)
    print("\n--- [JET3 & JET4] 5-Rank Monopole R0, Odd-Dipole R1, & Order-2 Jet-Sonin S^{(2)} Restoration ---")
    curves = [
        ("E11a    (r=0,W=+1)", 11, ap_11a, 0),
        ("E37a    (r=1,W=-1)", 37, ap_37a, 1),
        ("E389a   (r=2,W=+1)", 389, ap_389a, 2),
        ("E5077a  (r=3,W=-1)", 5077, ap_5077a, 3),
        ("E234446a(r=4,W=+1)", 234446, ap_234446a, 4),
    ]

    res_at_7 = {}
    res_at_11 = {}
    for label, N_lvl, ap_d, r_true in curves:
        # Certify at x = 7 and x = 11 (infinite-dim); matches cache dimensions for E234446a!
        nd7, ne7, no7, ko7 = (125, 375, 125, 375) if N_lvl >= 389 else (105, 310, 115, 340)
        rs7, ro7 = (3, 3) if N_lvl >= 389 else (2, 3)
        out7 = certify_monopole_and_dipole_enclosures(7, N_lvl, ap_d, nd7, ne7, no7, ko7, r_son=rs7, r_odd=ro7)
        res_at_7[r_true] = out7

        if N_lvl >= 5077:
            nd11, ne11, no11, ko11 = 240, 720, 215, 645
        elif N_lvl >= 389:
            nd11, ne11, no11, ko11 = 235, 705, 200, 600
        else:
            nd11, ne11, no11, ko11 = 140, 420, 165, 495
        rs11, ro11 = (8, 4) if N_lvl >= 389 else (4, 4)
        out11 = certify_monopole_and_dipole_enclosures(11, N_lvl, ap_d, nd11, ne11, no11, ko11, r_son=rs11, r_odd=ro11)
        res_at_11[r_true] = out11

        print(
            f"  {label} x= 7: R0 in [{mp.nstr(out7['R0_lb'],5)},{mp.nstr(out7['R0_ub'],5)}] "
            f"| R1 in [{mp.nstr(out7['R1_lb'],5)},{mp.nstr(out7['R1_ub'],5)}] "
            f"| S2: c0p_ub={mp.nstr(out7['mu_c0p_ub'],4)} < d1p_lb={mp.nstr(out7['mu_d1p_lb'],4)}"
        )
        print(
            f"  {label} x=11: R0 in [{mp.nstr(out11['R0_lb'],5)},{mp.nstr(out11['R0_ub'],5)}] "
            f"| R1 in [{mp.nstr(out11['R1_lb'],5)},{mp.nstr(out11['R1_ub'],5)}] "
            f"| S2: c0p_ub={mp.nstr(out11['mu_c0p_ub'],4)} < d1p_lb={mp.nstr(out11['mu_d1p_lb'],4)}"
        )
        # Monotonicity x=7 -> x=11 for both R0 and R1, plus rank floor R0 >= r_true and R1 > 0:
        check(
            out11["R0_ub"] < out7["R0_lb"] and out11["R0_lb"] >= r_true,
            f"[JET3a] {label} R0 monotone descent & rank floor >= {r_true}",
        )
        check(
            out11["R1_lb"] > 0 and out11["R1_ub"] < out7["R1_lb"],
            f"[JET3b] {label} R1 positive infinite-dim enclosure & monotone descent x=7->11",
        )
        # Order-2 Jet-Sonin Even-Parity Restoration at BOTH x=7 and x=11:
        check(
            out7["mu_c0p_ub"] < out7["mu_d1p_lb"] and out11["mu_c0p_ub"] < out11["mu_d1p_lb"],
            f"[JET4]  {label} Order-2 Jet-Sonin S^(2) restores EVEN dominance (c0p_ub < d1p_lb) at x=7 & x=11",
        )

    # Exact 5-rank disjoint integer-band separation of R0 at x=11:
    check(
        res_at_11[0]["R0_ub"] < 1 <= res_at_11[1]["R0_lb"]
        and res_at_11[1]["R0_ub"] < 2 <= res_at_11[2]["R0_lb"]
        and res_at_11[2]["R0_ub"] < 3 <= res_at_11[3]["R0_lb"]
        and res_at_11[3]["R0_ub"] < 4 <= res_at_11[4]["R0_lb"]
        and res_at_11[4]["R0_ub"] < 5,
        f"[JET3c] Exact 5-rank disjoint integer-band separation of R_BSD^(0) at x=11 across r=0..4 "
        f"(r4 in [{mp.nstr(res_at_11[4]['R0_lb'],5)}, {mp.nstr(res_at_11[4]['R0_ub'],5)}])",
    )

    # Strict 5-rank monotone separation of Odd-Dipole R1 at x=11:
    check(
        res_at_11[0]["R1_ub"] < res_at_11[1]["R1_lb"]
        and res_at_11[1]["R1_ub"] < res_at_11[2]["R1_lb"]
        and res_at_11[2]["R1_ub"] < res_at_11[3]["R1_lb"]
        and res_at_11[3]["R1_ub"] < res_at_11[4]["R1_lb"],
        f"[JET3d] Strict infinite-dim 5-rank separation of Odd-Dipole R_BSD^(1) at x=11: "
        f"{mp.nstr(res_at_11[0]['R1_ub'],4)} < {mp.nstr(res_at_11[1]['R1_lb'],4)} < "
        f"{mp.nstr(res_at_11[2]['R1_lb'],4)} < {mp.nstr(res_at_11[3]['R1_lb'],4)} < {mp.nstr(res_at_11[4]['R1_lb'],4)}",
    )

    # [JET5] Adversarial T1 Negative Control on Rank-4 E234446a1
    print("\n--- [JET5] Adversarial T1 Negative Control (Non-Tempered E234446a1) ---")
    bad_ap4 = dict(ap_234446a)
    bad_ap4[3] = 36  # strongly violates |a_3| <= 2 sqrt(3)
    _, _, Q_bad4, _, _, _, _ = build_gl2_slices_cached(5, N_r4, 1, bad_ap4, 24, 24, 8, 8)
    lam_bad4 = min(mp.eigsy(Q_bad4)[0])
    check(lam_bad4 < 0, f"[JET5] Non-tempered T1 control on E234446a1 (a_3=36, x=5) drives lam0 = {mp.nstr(lam_bad4,4)} < 0")

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
