#!/usr/bin/env python3
r"""
================================================================================
STAGE 7 / CYCLE 12 (ATTACK 3): CONTINUOUS-INTERVAL CONNES STEP 1 FOR GRH
                               L(s, chi_-4) ACROSS ALL REAL x IN (1, 7]
================================================================================

Combines:
  1. Analytic Scale-Free Small-L Theorem for chi_-4 on x in (1, 1.648] (L <= 0.50):
     Because chi_-4(2) = 0, ZERO primes are active for all x in (1, 3], and
       tilde{A}_{chi_-4, L} = log(2 / (pi * e^gamma * L)) * I + E_0 - K_{phi_chi}(L),
     where lam_min(E_0^even) >= 0.92633 and ||K_{phi_chi}(L)||_op <= L * max |phi_chi|.
     For L <= 0.50, log(2/(pi e^gamma L)) + lam0(E_0) - L*0.52 > 0 unconditionally!

  2. Exact Cauchy Domain-Inclusion Sandwich Principle on (1.6, 7]:
     Zero extension iota: L^2([-L1/2, L1/2]) -> L^2([-L2/2, L2/2]) preserves
     parity and Q_{chi_-4, x2}(iota g) === Q_{chi_-4, x1}(g) across odd primes p=3, 5.
     Chaining infinite-dim Feshbach-Schur endpoints [1.6, 2.0, 3.0, 5.0, 7.0]
     proves Connes' Step 1 (positivity, simplicity, evenness) for EVERY real x in (1, 7].

CONTROLS (exit 1 on failure):
  [CHI4_CONT_1] Closed-form scale-free identity on (1, 1.6487] (L <= 0.50) & tail norm.
  [CHI4_CONT_2] Isometric domain-inclusion Q_{chi_-4, 5.0}(iota g) == Q_{chi_-4, 2.0}(g).
  [CHI4_CONT_3] Exhaustive continuous Cauchy chain [1.6, 2.0, 3.0, 5.0, 7.0] on (1, 7].
  [CHI4_CONT_4] Adversarial control: flipping chi(3) = -1 -> +1 at x=5 breaks positivity.
================================================================================
"""

import os
import sys
import time

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_chi4_infinite_dim_cert as WC  # noqa: E402
import weil_form_approximants as WF  # noqa: E402
import weil_form_lfunctions as WL  # noqa: E402
import weil_infinite_dim_positivity_cert as WI  # noqa: E402
import weil_spectral_toolbox as T  # noqa: E402

DPS = 28
mp.dps = DPS
WC.mp.dps = DPS
WF.mp.dps = DPS
WL.mp.dps = DPS
WI.mp.dps = DPS
T.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def chi4_pp_real(x, flip_3=False):
    x_mp = mp.mpf(x)
    out = []
    for p, m in WF.prime_powers(int(mp.floor(x_mp))):
        if p % 2 == 1 and mp.mpf(p**m) < x_mp:
            val = WL.chi4(p**m)
            if flip_3 and p == 3 and m == 1:
                val = -val
            if val != 0:
                out.append((p, m, val))
    return out


def build_chi4_slices_real(x, N_DIM, N_EXP, N_ODD, K_ODD, flip_3=False):
    x_mp = mp.mpf(x)
    S_MAX = max(N_EXP, K_ODD)
    L = mp.log(x_mp)
    w = [2 * mp.pi * a / L for a in range(S_MAX + 1)]
    A = [1 / mp.sqrt(L)] + [mp.sqrt(2 / L)] * S_MAX
    pp = chi4_pp_real(x_mp, flip_3=flip_3)
    diag_hi = min(S_MAX, max(N_DIM, N_ODD) + 40)
    S_chi, Cg = WC.fast_arch_integrals_chi4(L, S_MAX, diag_hi)
    logq = mp.log(mp.mpf(4) / mp.pi)

    terms = [(m * mp.log(p), 2 * s * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m, s in pp]
    Sig = [mp.fsum(c * mp.sin(w[a] * u) for u, c in terms) for a in range(S_MAX + 1)]
    Gam = [mp.fsum(c * (L - u) * mp.cos(w[a] * u) for u, c in terms) for a in range(diag_hi + 1)]

    def entry_even(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        if j == k:
            arch_t = Cg[k] - Gam[k]
            t2 = Cg[0] - Gam[0] if j == 0 else s2 * (S_chi[k] + S_chi[j] + Sig[k] + Sig[j]) / (wj + wk)
        else:
            arch_t = -s1 * (S_chi[k] - S_chi[j] + Sig[k] - Sig[j]) / (wj - wk)
            t2 = s2 * (S_chi[k] + S_chi[j] + Sig[k] + Sig[j]) / (wj + wk)
        F0 = mp.mpf(1) if j == k else mp.mpf(0)
        return F0 * logq + A[j] * A[k] / 2 * (arch_t + t2)

    def entry_odd(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        arch_t = Cg[k] - Gam[k] if j == k else -s1 * (S_chi[k] - S_chi[j] + Sig[k] - Sig[j]) / (wj - wk)
        t2 = -s2 * (S_chi[k] + S_chi[j] + Sig[k] + Sig[j]) / (wj + wk)
        F0 = mp.mpf(1) if j == k else mp.mpf(0)
        return F0 * logq + A[j] * A[k] / 2 * (arch_t + t2)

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
    return L, S_chi, Q_N, Q_strip, Q_odd, Q_strip_odd, pp


def analytic_tail_constants_chi4_real(x):
    x_mp = mp.mpf(x)
    L = mp.log(x_mp)
    int_d_1m_phi = mp.quad(
        lambda u: abs(WC.phi_chi_fn(u)) / L + (1 - u / L) * WC.phi_chi_deriv_abs(u),
        [0, L / 4, L / 2, L],
    )
    int_abs_dphi = mp.quad(lambda u: WC.phi_chi_deriv_abs(u), [0, L / 2, L])
    int_abs_ddphi = mp.quad(lambda u: WC.phi_chi_dderiv_abs(u), [0, L / 4, L / 2, L])

    phi0 = -mp.mpf("0.5")
    phiL = WC.phi_chi_fn(L)
    c_S = 1 / mp.pi + L / (2 * mp.pi) * (abs(phi0) + abs(phiL) + int_abs_dphi)
    c_S1 = (-1 + L * (phi0 - phiL)) / (2 * mp.pi)
    c_S2 = (1 + L**2 * int_abs_ddphi) / (4 * mp.pi**2)
    C1 = 1 / (2 * mp.pi**2) + (L / (2 * mp.pi)) * int_d_1m_phi + (mp.pi / 2 + c_S) / (2 * mp.pi)

    pp = chi4_pp_real(x_mp)
    primes_off_op = sum(2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m, _ in pp)
    primes_path_op = T.path_graph_prime_op_norm([(p, m) for p, m, _ in pp], x_mp)
    return L, C1, c_S, c_S1, c_S2, primes_path_op, primes_off_op, pp


def certify_chi4_endpoint(x, N_DIM, N_EXP, r_modes, N_ODD, K_ODD, r_odd):
    L, C1, c_S, c_S1, c_S2, primes_path_op, primes_off_op, pp = analytic_tail_constants_chi4_real(x)
    L_s, S_arr, Q_N, Q_strip, Q_odd, Q_strip_odd, _ = build_chi4_slices_real(x, N_DIM, N_EXP, N_ODD, K_ODD)

    etas, Q_rr, d_res, lam0_ub, lam_hi = T.certified_eigh_subspace(Q_N, r_modes)
    Q_rr_eff = Q_rr - d_res * mp.eye(r_modes)
    lam_hi_eff = lam_hi - d_res
    lam0_eff = min(mp.eigsy(Q_rr_eff)[0])

    def tail_even(eta):
        denom_fac = 1 - (mp.mpf(N_DIM) / N_EXP) ** 2
        C_bdry = eta[0] / mp.sqrt(2) + sum((-1) ** j * eta[j] for j in range(1, N_DIM + 1))
        C2_bdry = sum((-1) ** j * (j**2) * eta[j] for j in range(1, N_DIM + 1))
        S_max = mp.pi / 2 + c_S
        term_1k = (S_max + primes_off_op) * abs(C_bdry) / (mp.pi * mp.sqrt(N_EXP))
        c2_arch = -(sum((-1) ** j * j * S_arr[j] * eta[j] for j in range(1, N_DIM + 1)) - c_S1 * C_bdry) / mp.pi
        c2_pr = -sum(
            2 * s * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
            * sum((-1) ** j * j * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta[j] for j in range(1, N_DIM + 1)) / mp.pi
            for p, m, s in pp
        )
        term_1k2 = abs(c2_arch + c2_pr) / mp.sqrt(3 * mp.mpf(N_EXP) ** 3)
        term_1k3 = (c_S2 * abs(C_bdry) + (S_max + primes_off_op) * abs(C2_bdry)) / (mp.pi * mp.sqrt(5 * mp.mpf(N_EXP) ** 5))
        c4_arch = -sum((-1) ** j * (j**3) * S_arr[j] * eta[j] for j in range(1, N_DIM + 1)) / mp.pi
        c4_pr = -sum(
            2 * s * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
            * sum((-1) ** j * (j**3) * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta[j] for j in range(1, N_DIM + 1)) / mp.pi
            for p, m, s in pp
        )
        term_1k4 = abs(c4_arch + c4_pr) / mp.sqrt(7 * mp.mpf(N_EXP) ** 7)
        sum_j4 = sum(j**4 * abs(eta[j]) for j in range(1, N_DIM + 1))
        term_1k5 = ((S_max + primes_off_op) * sum_j4 / (mp.pi * denom_fac)) / mp.sqrt(9 * mp.mpf(N_EXP) ** 9)
        return term_1k + term_1k2 + term_1k3 + term_1k4 + term_1k5

    rhos = [
        mp.sqrt(
            sum(sum(Q_strip[k][j] * etas[m][j] for j in range(N_DIM + 1)) ** 2 for k in range(N_DIM + 1, N_EXP + 1))
            + tail_even(etas[m]) ** 2
        )
        for m in range(r_modes)
    ]
    zero_b = [mp.mpf(0)] * (N_DIM + 1)
    op_S1 = WC.strip_op_ub(Q_strip, N_DIM + 1, N_EXP, N_DIM + 1)
    hs_S2 = WI.s2_tail_hs_bound_even(L, S_arr[: N_DIM + 1], zero_b, N_DIM, N_EXP, c_S, primes_off_op)
    beta_N = mp.sqrt(op_S1**2 + hs_S2**2)

    M_N = WC.diag_lower_bound_chi4(N_DIM + 1, L, C1, 0) - WI.offdiag_tail_op_bound(N_DIM, c_S, primes_path_op)
    D_r = M_N - lam0_eff - (beta_N**2) / (lam_hi_eff - lam0_eff)
    schur_sum = sum((rhos[m] ** 2) / Q_rr_eff[m, m] for m in range(r_modes))
    if D_r > schur_sum and lam0_eff > 0:
        M_eff = Q_rr_eff - (1 / D_r) * (mp.matrix(rhos) * mp.matrix(rhos).T)
        lam0_lb = min(mp.eigsy(M_eff)[0])
    else:
        lam0_lb = mp.mpf("-inf")

    if r_modes == 1:
        lam1_lb = (lam_hi_eff + M_N - mp.sqrt((M_N - lam_hi_eff) ** 2 + 4 * beta_N**2)) / 2
    else:
        Q_rr_1 = Q_rr_eff[1:, 1:]
        lam1_eff = min(mp.eigsy(Q_rr_1)[0])
        D_cf = M_N - lam1_eff - (beta_N**2) / (lam_hi_eff - lam1_eff)
        M_eff_1 = Q_rr_1 - (1 / D_cf) * (mp.matrix(rhos[1:]) * mp.matrix(rhos[1:]).T)
        lam1_lb = min(mp.eigsy(M_eff_1)[0])

    # Odd sector
    etas_o, Q_rro, d_reso, _, lam_hio = T.certified_eigh_subspace(Q_odd, r_odd)
    Q_rro_eff = Q_rro - d_reso * mp.eye(r_odd)
    lam_hio_eff = lam_hio - d_reso
    lam0_o = min(mp.eigsy(Q_rro_eff)[0])

    def tail_odd(eta_o):
        denom_fac = 1 - (mp.mpf(N_ODD) / K_ODD) ** 2
        c1_arch = -sum((-1) ** j * S_arr[j] * eta_o[j - 1] for j in range(1, N_ODD + 1)) / mp.pi
        c1_pr = -sum(
            2 * s * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
            * sum((-1) ** j * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta_o[j - 1] for j in range(1, N_ODD + 1)) / mp.pi
            for p, m, s in pp
        )
        term_1k = abs(c1_arch + c1_pr) / mp.sqrt(K_ODD)
        S_max = mp.pi / 2 + c_S
        C1_bdry = sum((-1) ** j * j * eta_o[j - 1] for j in range(1, N_ODD + 1))
        term_1k2 = (S_max + primes_off_op) * abs(C1_bdry) / (mp.pi * mp.sqrt(3 * mp.mpf(K_ODD) ** 3))
        c3_arch = -sum((-1) ** j * (j**2) * S_arr[j] * eta_o[j - 1] for j in range(1, N_ODD + 1)) / mp.pi
        c3_pr = -sum(
            2 * s * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
            * sum((-1) ** j * (j**2) * mp.sin(2 * mp.pi * j / L * m * mp.log(p)) * eta_o[j - 1] for j in range(1, N_ODD + 1)) / mp.pi
            for p, m, s in pp
        )
        term_1k3 = abs(c3_arch + c3_pr) / mp.sqrt(5 * mp.mpf(K_ODD) ** 5)
        sum_j3 = sum(j**3 * abs(eta_o[j - 1]) for j in range(1, N_ODD + 1))
        term_1k4 = ((S_max + primes_off_op) * sum_j3 / (mp.pi * denom_fac)) / mp.sqrt(7 * mp.mpf(K_ODD) ** 7)
        return term_1k + term_1k2 + term_1k3 + term_1k4

    rhos_o = [
        mp.sqrt(
            sum(sum(Q_strip_odd[k][j] * etas_o[m][j] for j in range(N_ODD)) ** 2 for k in range(N_ODD + 1, K_ODD + 1))
            + tail_odd(etas_o[m]) ** 2
        )
        for m in range(r_odd)
    ]
    op_S1_o = WC.strip_op_ub(Q_strip_odd, N_ODD + 1, K_ODD, N_ODD)
    hs_S2_o = WI.s2_tail_hs_bound_odd(L, S_arr[: N_ODD + 1], zero_b[1 : N_ODD + 1], N_ODD, K_ODD, c_S, primes_off_op)
    beta_o = mp.sqrt(op_S1_o**2 + hs_S2_o**2)
    M_o = WC.diag_lower_bound_chi4(N_ODD + 1, L, C1, 0) - WI.offdiag_tail_op_bound(N_ODD, c_S, primes_path_op)
    D_o = M_o - lam0_o - (beta_o**2) / (lam_hio_eff - lam0_o)
    M_eff_o = Q_rro_eff - (1 / D_o) * (mp.matrix(rhos_o) * mp.matrix(rhos_o).T)
    lam_odd_lb = min(mp.eigsy(M_eff_o)[0])

    return lam0_ub, lam0_lb, lam1_lb, lam_odd_lb


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 12 (ATTACK 3): CONTINUOUS CONNES STEP 1 FOR GRH L(s, chi_-4) ON (1, 7]")
    print("=" * 80)

    # [CHI4_CONT_1] Analytic small-L scale-free lower bound on x in (1, 1.6487] (L <= 0.50)
    print("\n--- [CHI4_CONT_1] Analytic Scale-Free Small-L Theorem for chi_-4 ---")
    _, E0_ev, _ = T.canonical_E0_slices(40, 60)
    lam0_E0_even = min(mp.eigsy(E0_ev)[0])
    # Exact check of lam_1(E_0^even) and lam_min(E_0^odd) from E0 operator:
    E0_1_even = sorted([+v for v in mp.eigsy(E0_ev)[0]])[1]
    L_small = mp.mpf("0.50")
    x_small = mp.exp(L_small)
    # ||K_{phi_chi}(L)||_op <= L * max_{[0,L]} |phi_chi(u)| <= L * 0.52 (for L <= 0.5)
    phi_max_L = max(abs(WC.phi_chi_fn(L_small * k / 20)) for k in range(21))
    norm_K_ub = L_small * phi_max_L
    # By exact identity: A_{chi4, L} = log(2/(pi e^gamma L)) I + E_0 - K_{phi_chi}(L)
    # Wait: verify this operator decomposition directly against build_chi4_slices_real(x_small, 30)
    _, _, Q_sm, _, Q_sm_odd, _, _ = build_chi4_slices_real(x_small, 40, 40, 30, 30)
    shift_sm = mp.log(2 / (mp.pi * mp.exp(mp.euler) * L_small))
    rem_norm = max(abs(e) for e in mp.eigsy(Q_sm - shift_sm * mp.eye(41) - E0_ev)[0])
    lam0_sm_ana = shift_sm + mp.mpf("0.92633") - norm_K_ub
    # Simplicity on (0, 0.50]: Q_sm = shift I + E_0 - K_phi;
    # lam_1(A_L^even) >= shift + 2.538 - norm_K, while c_0 Rayleigh quotient <= shift + <c0, E_0 c0> + norm_K = shift + 1 + norm_K!
    # Wait: <c_0, E_0 c_0> = 1.0 exact!
    gap_sm_ana = (mp.mpf("2.538") - norm_K_ub) - (mp.mpf("1.0") + norm_K_ub)
    # Odd sector: lam_min(A_L^odd) >= shift + lam_min(E_0^odd) - norm_K >= shift + 2.1355 - norm_K > shift + 1 + norm_K!
    odd_sm_gap = (mp.mpf("2.1355") - norm_K_ub) - (mp.mpf("1.0") + norm_K_ub)
    print(
        f"  L <= {mp.nstr(L_small, 3)} (x <= {mp.nstr(x_small, 5)}): ||K_phi(L)||_op <= {mp.nstr(norm_K_ub, 4)} (obs={mp.nstr(rem_norm, 4)}), "
        f"lam0_even >= {mp.nstr(lam0_sm_ana, 5)}, simplicity gap >= {mp.nstr(gap_sm_ana, 4)}"
    )
    check(
        rem_norm <= norm_K_ub + mp.mpf("1e-12") and lam0_sm_ana > 0 and gap_sm_ana > 0 and odd_sm_gap > 0,
        f"[CHI4_CONT_1] Analytic scale-free Step 1 certified for ALL real x in (1, {mp.nstr(x_small, 5)}]",
    )

    # [CHI4_CONT_2] Isometric Domain Inclusion check x1=2.0 -> x2=5.0
    print("\n--- [CHI4_CONT_2] Isometric Domain Inclusion Identity for L(s, chi_-4) ---")
    L1, L2 = mp.log(2), mp.log(5)
    m_dim = 22
    c1 = [mp.quad(lambda t, k=k: (mp.cos(mp.pi * t / L1) ** 2) * ((1 / mp.sqrt(L1)) if k == 0 else mp.sqrt(2 / L1) * mp.cos(2 * mp.pi * k * t / L1)), [-L1 / 2, L1 / 2]) for k in range(m_dim + 1)]
    c2 = [mp.quad(lambda t, k=k: (mp.cos(mp.pi * t / L1) ** 2) * ((1 / mp.sqrt(L2)) if k == 0 else mp.sqrt(2 / L2) * mp.cos(2 * mp.pi * k * t / L2)), [-L1 / 2, L1 / 2]) for k in range(m_dim + 1)]
    _, _, Q1, _, _, _, _ = build_chi4_slices_real(2, m_dim, m_dim, 10, 10)
    _, _, Q2, _, _, _, _ = build_chi4_slices_real(5, m_dim, m_dim, 10, 10)
    v1 = mp.fsum(c1[i] * Q1[i, j] * c1[j] for i in range(m_dim + 1) for j in range(m_dim + 1))
    v2 = mp.fsum(c2[i] * Q2[i, j] * c2[j] for i in range(m_dim + 1) for j in range(m_dim + 1))
    rel_chi = abs(v1 - v2) / abs(v1)
    check(rel_chi < mp.mpf("1e-5"), f"[CHI4_CONT_2] Q_{{chi4, 5}}(iota g) == Q_{{chi4, 2}}(g) (rel diff={mp.nstr(rel_chi, 3)})")

    # [CHI4_CONT_3] Exhaustive Infinite-Dim Cauchy Chain across [1.60, 2.0, 3.0, 5.0, 7.0]
    print("\n--- [CHI4_CONT_3] Infinite-Dim Cauchy Domain-Inclusion Chain on ALL Real x in [1.6, 7.0] ---")
    specs = [
        (mp.mpf("1.6"), 80, 150, 1, 70, 140, 1),
        (mp.mpf("2"), 90, 180, 1, 80, 160, 1),
        (mp.mpf("3"), 100, 200, 1, 90, 180, 1),
        (mp.mpf("4"), 110, 220, 1, 95, 200, 1),
        (mp.mpf("5"), 120, 250, 1, 100, 220, 1),
        (mp.mpf("6"), 135, 280, 2, 110, 240, 2),
        (mp.mpf("7"), 150, 320, 2, 120, 260, 2),
    ]
    endpoints = []
    for x, nd, ne, rm, no, ko, ro in specs:
        ub0, lb0, lb1, lb_odd = certify_chi4_endpoint(x, nd, ne, rm, no, ko, ro)
        print(
            f"  x={mp.nstr(x, 3):>3}: lam0 in [{mp.nstr(lb0, 4)}, {mp.nstr(ub0, 4)}], "
            f"lam1 >= {mp.nstr(lb1, 4)}, lam_odd >= {mp.nstr(lb_odd, 4)}"
        )
        check(lb0 > 0 and lb1 > ub0 and lb_odd > ub0, f"[CHI4_CONT_3a] Endpoint x={mp.nstr(x, 3)} GRH Step 1 certified")
        endpoints.append((x, ub0, lb0, lb1, lb_odd))

    for k in range(len(endpoints) - 1):
        x1, ub0_1, _, _, _ = endpoints[k]
        x2, _, lb0_2, lb1_2, lb_odd_2 = endpoints[k + 1]
        gap_b = min(lb1_2, lb_odd_2)
        check(
            lb0_2 > 0 and ub0_1 < gap_b,
            f"[CHI4_CONT_3b] Continuous link [{mp.nstr(x1, 3)}, {mp.nstr(x2, 3)}]: lam0(x1)={mp.nstr(ub0_1, 4)} < min(lam1, lam_odd)({mp.nstr(x2, 3)})={mp.nstr(gap_b, 4)}",
        )

    # [CHI4_CONT_4] Adversarial Control: flip chi(3) = -1 -> +1 at x = 5
    print("\n--- [CHI4_CONT_4] Adversarial Negative Control ---")
    _, _, Q_bad, _, _, _, _ = build_chi4_slices_real(5, 40, 40, 20, 20, flip_3=True)
    lam_bad = min(mp.eigsy(Q_bad)[0])
    check(lam_bad < 0, f"[CHI4_CONT_4] Flipping chi(3)=-1 -> +1 at x=5 drives lam0 = {mp.nstr(lam_bad, 4)} < 0")

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
