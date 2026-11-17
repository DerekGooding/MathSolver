#!/usr/bin/env python3
r"""
================================================================================
STAGE 6 / CYCLE 11: CONTINUOUS-INTERVAL CONNES STEP 1 ON ALL REAL x IN (2, 5]
================================================================================

Combines Cycle 9's canonical scale-free representation on L^2([-1/2, 1/2]) with
the **Exact Cauchy Domain-Inclusion Sandwich Principle**:
  For every 1 < x_1 <= x_2 (L_1 = log x_1 <= L_2 = log x_2), zero extension
  iota: L^2([-L_1/2, L_1/2]) -> L^2([-L_2/2, L_2/2]) is an isometric embedding
  preserving parity AND the exact Weil quadratic form Q_{W, x_2}(iota g) === Q_{W, x_1}(g)
  (even across prime-power jumps, because F_g(m log p) = 0 for all p^m >= x_1).

By Courant-Fischer min-max on subspaces, if on each link [x_k, x_{k+1}] we verify
at the endpoints alone:
  (i)  0 < lam_0^inf_lb(x_{k+1})   (infinite-dim positivity at right endpoint)
  (ii) lam_0^ub(x_k) < min(lam_1^inf_lb(x_{k+1}), lam_min^inf_lb(A_{x_{k+1}}^odd))
then for EVERY REAL x in [x_k, x_{k+1}]:
  0 < lam_0(x_{k+1}) <= lam_0(x) <= lam_0(x_k) < min(lam_1(x_{k+1}), lam_odd(x_{k+1}))
                                               <= min(lam_1(x), lam_odd(x)),
unconditionally establishing Connes' Step 1 (positivity, simplicity, evenness)
across the entire continuous real interval (2, 5] (and (1, 5] with Cycle 9).

CONTROLS (exit 1 on failure):
  [CP2_1] Closed-form analytic rescaled shift matrix tilde{T}_{log 2 / L} and its
          exact L-derivative verified against build_even_zeta_blocks across (2, 3].
  [CP2_2] Isometric domain-inclusion form identity Q_{W, x2}(iota g) == Q_{W, x1}(g)
          verified directly across prime jumps (x1=2.0 -> x2=3.5).
  [CP2_3] Unconditional infinite-dim Cauchy Domain-Inclusion Chain across
          [2.0, 2.45, 3.0, 3.5, 4.0, 5.0], closing ALL real x in (2, 5].
  [CP2_4] Non-vacuity negative control: pushing an invalid chain without p=3 past
          x = 3 fails positivity / sandwich criteria.
================================================================================
"""

import os
import sys
import time

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402
import weil_infinite_dim_positivity_cert as WI  # noqa: E402
import weil_spectral_toolbox as T  # noqa: E402

DPS = 30
mp.dps = DPS
WF.mp.dps = DPS
WI.mp.dps = DPS
T.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def prime_powers_real(x):
    """All (p, m) with p^m < x for any real x > 1."""
    x_mp = mp.mpf(x)
    return [(p, m) for (p, m) in WF.prime_powers(int(mp.floor(x_mp))) if mp.mpf(p**m) < x_mp]


def analytic_tail_constants_real(x):
    """Exact Cycle 7/8 analytic tail constants valid for any real x > 1."""
    x_mp = mp.mpf(x)
    L = mp.log(x_mp)
    ein_L2 = mp.quad(lambda u: (1 - mp.exp(-u / 2)) / u if u > 1e-10 else mp.mpf("0.5") - u / 8, [0, L / 2, L])
    int_ephi = mp.quad(lambda u: mp.exp(-u / 2) * WI.phi_fn(u), [0, L / 2, L])
    tail_sinh = -mp.log(mp.tanh(L / 2))
    int_d_1m_phi = mp.quad(lambda u: abs(WI.phi_fn(u)) / L + (1 - u / L) * WI.phi_deriv_abs(u), [0, L / 4, L / 2, L])
    int_abs_phi = mp.quad(lambda u: abs(WI.phi_fn(u)), [0, L / 2, L])
    int_abs_dphi = mp.quad(lambda u: WI.phi_deriv_abs(u), [0, L / 2, L])
    int_abs_ddphi = mp.quad(lambda u: WI.phi_dderiv_abs(u), [0, L / 4, L / 2, L])

    C0 = ein_L2 - int_ephi - tail_sinh
    C1 = 1 / (2 * mp.pi**2) + L / (2 * mp.pi) * int_d_1m_phi + (mp.pi + int_abs_phi) / (2 * mp.pi)
    c_S = 1 / mp.pi + L / (2 * mp.pi) * (mp.mpf("0.5") + abs(WI.phi_fn(L)) + int_abs_dphi)
    c_S1 = (-1 + L * (mp.mpf("0.5") - WI.phi_fn(L))) / (2 * mp.pi)
    c_S2 = (1 + L**2 * int_abs_ddphi) / (4 * mp.pi**2)

    pp = prime_powers_real(x_mp)
    primes_off_op = sum(2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2) for p, m in pp)
    primes_tail_op = T.path_graph_prime_op_norm(pp, x_mp)
    return C0, C1, c_S, c_S1, c_S2, primes_tail_op, primes_off_op, pp


def build_both_sectors(x, N_DIM, N_EXP, N_ODD, K_ODD):
    """Build even & odd Feshbach-Schur blocks for arbitrary real x > 1."""
    x_mp = mp.mpf(x)
    S_MAX = max(N_EXP, K_ODD)
    L = mp.log(x_mp)
    w = [2 * mp.pi * a / L for a in range(S_MAX + 1)]
    A = [1 / mp.sqrt(L)] + [mp.sqrt(2 / L)] * S_MAX
    pp = prime_powers_real(x_mp)
    diag_hi = min(S_MAX, max(N_DIM, N_ODD) + 40)
    S, C_sub = T.fast_arch_integrals(L, S_MAX, diag_hi, mode="zeta")
    eg = mp.log(4 * mp.pi) + mp.euler
    sh = mp.sinh(L / 4)

    terms = [(m * mp.log(p), 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m in pp]
    Sig = [mp.fsum(c * mp.sin(w[a] * u) for u, c in terms) for a in range(S_MAX + 1)]
    Gam = [mp.fsum(c * (L - u) * mp.cos(w[a] * u) for u, c in terms) for a in range(diag_hi + 1)]

    b_even = [A[0] * 4 * sh]
    b_odd = []
    for j in range(1, S_MAX + 1):
        wj = w[j]
        denom = mp.mpf("0.25") + wj**2
        b_even.append(A[j] * 2 * ((-1) ** j) * sh / (2 * denom))
        b_odd.append(-A[j] * 2 * ((-1) ** j) * wj * sh / denom)

    def entry_even(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        if j == k:
            arch_sum = C_sub[k] + Gam[k]
            t2 = C_sub[0] + Gam[0] if j == 0 else -s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
        else:
            arch_sum = s1 * (S[k] - S[j] + Sig[k] - Sig[j]) / (wj - wk)
            t2 = -s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
        F0 = mp.mpf(1) if j == k else mp.mpf(0)
        return -(eg * F0 + A[j] * A[k] / 2 * (arch_sum + t2)) + 2 * b_even[j] * b_even[k]

    def entry_odd(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        arch_sum = C_sub[k] + Gam[k] if j == k else s1 * (S[k] - S[j] + Sig[k] - Sig[j]) / (wj - wk)
        t2 = s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
        F0 = mp.mpf(1) if j == k else mp.mpf(0)
        return -(eg * F0 + A[j] * A[k] / 2 * (arch_sum + t2)) + 2 * b_odd[j - 1] * b_odd[k - 1]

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
    return L, S, b_even[: N_DIM + 1], b_odd[:N_ODD], Q_N, Q_strip, Q_odd, Q_strip_odd


def certify_endpoint(x, N_DIM, N_EXP, r_modes, N_ODD, K_ODD, r_odd):
    """Return certified (lam0_ub, lam0_lb, lam1_lb, lam_odd_lb) on full L^2([-L/2, L/2])."""
    C0, C1, c_S, c_S1, c_S2, primes_tail_op, primes_off_op, pp = analytic_tail_constants_real(x)
    L, S_arr, b_even, b_odd, Q_N, Q_strip, Q_odd, Q_strip_odd = build_both_sectors(
        x, N_DIM, N_EXP, N_ODD, K_ODD
    )

    def strip_op_ub(rows_dict, row_start, row_end, ncols):
        hs = mp.sqrt(sum(rows_dict[k][j] ** 2 for k in range(row_start, row_end + 1) for j in range(ncols)))
        norm_inf = max(sum(abs(rows_dict[k][j]) for j in range(ncols)) for k in range(row_start, row_end + 1))
        norm_1 = max(sum(abs(rows_dict[k][j]) for k in range(row_start, row_end + 1)) for j in range(ncols))
        return min(hs, mp.sqrt(norm_1 * norm_inf))

    # Even sector
    etas, Q_rr, d_res, lam0_ub, lam_hi = T.certified_eigh_subspace(Q_N, r_modes)
    Q_rr_eff = Q_rr - d_res * mp.eye(r_modes)
    lam_hi_eff = lam_hi - d_res
    er_eff, _ = mp.eigsy(Q_rr_eff)
    lam0_eff = min(er_eff)

    rhos = []
    for m in range(r_modes):
        eta_m = etas[m]
        r_exp = mp.sqrt(sum(sum(Q_strip[k][j] * eta_m[j] for j in range(N_DIM + 1)) ** 2 for k in range(N_DIM + 1, N_EXP + 1)))
        r_tail = WI.mode_tail_norm_ub_even(L, pp, S_arr[: N_DIM + 1], b_even, eta_m, N_DIM, N_EXP, c_S, c_S1, c_S2, primes_off_op)
        rhos.append(mp.sqrt(r_exp**2 + r_tail**2))

    op_S1 = strip_op_ub(Q_strip, N_DIM + 1, N_EXP, N_DIM + 1)
    hs_S2 = WI.s2_tail_hs_bound_even(L, S_arr[: N_DIM + 1], b_even, N_DIM, N_EXP, c_S, primes_off_op)
    beta_N = mp.sqrt(op_S1**2 + hs_S2**2)
    M_N = WI.diag_lower_bound(N_DIM + 1, C0, C1, 0) - WI.offdiag_tail_op_bound(N_DIM, c_S, primes_tail_op)
    D_r = M_N - lam0_eff - (beta_N**2) / (lam_hi_eff - lam0_eff) if lam_hi_eff > lam0_eff else mp.mpf("-inf")
    schur_sum = sum((rhos[m] ** 2) / Q_rr_eff[m, m] for m in range(r_modes)) if lam0_eff > 0 else mp.mpf("inf")
    if D_r > schur_sum and lam0_eff > 0:
        M_eff = Q_rr_eff - (1 / D_r) * (mp.matrix(rhos) * mp.matrix(rhos).T)
        lam0_lb = min(mp.eigsy(M_eff)[0])
    else:
        lam0_lb = mp.mpf("-inf")

    if r_modes == 1:
        D1_cf = M_N - lam_hi_eff
        lam1_lb = (lam_hi_eff + M_N - mp.sqrt((M_N - lam_hi_eff) ** 2 + 4 * beta_N**2)) / 2 if D1_cf > 0 else mp.mpf("-inf")
    else:
        Q_rr_1 = Q_rr_eff[1:, 1:]
        lam1_eff = min(mp.eigsy(Q_rr_1)[0])
        D_cf = M_N - lam1_eff - (beta_N**2) / (lam_hi_eff - lam1_eff) if lam_hi_eff > lam1_eff else mp.mpf("-inf")
        if D_cf > 0:
            M_eff_1 = Q_rr_1 - (1 / D_cf) * (mp.matrix(rhos[1:]) * mp.matrix(rhos[1:]).T)
            lam1_lb = min(mp.eigsy(M_eff_1)[0])
        else:
            lam1_lb = mp.mpf("-inf")

    # Odd sector
    etas_o, Q_rro, d_reso, _, lam_hio = T.certified_eigh_subspace(Q_odd, r_odd)
    Q_rro_eff = Q_rro - d_reso * mp.eye(r_odd)
    lam_hio_eff = lam_hio - d_reso
    lam0_o = min(mp.eigsy(Q_rro_eff)[0])
    rhos_o = []
    for m in range(r_odd):
        eta_mo = etas_o[m]
        r_exp = mp.sqrt(sum(sum(Q_strip_odd[k][j] * eta_mo[j] for j in range(N_ODD)) ** 2 for k in range(N_ODD + 1, K_ODD + 1)))
        r_tail = WI.mode_tail_norm_ub_odd(L, pp, S_arr[: N_ODD + 1], b_odd, eta_mo, N_ODD, K_ODD, c_S, primes_off_op)
        rhos_o.append(mp.sqrt(r_exp**2 + r_tail**2))
    op_S1_o = strip_op_ub(Q_strip_odd, N_ODD + 1, K_ODD, N_ODD)
    hs_S2_o = WI.s2_tail_hs_bound_odd(L, S_arr[: N_ODD + 1], b_odd, N_ODD, K_ODD, c_S, primes_off_op)
    beta_o = mp.sqrt(op_S1_o**2 + hs_S2_o**2)
    M_o = WI.diag_lower_bound(N_ODD + 1, C0, C1, 0) - WI.offdiag_tail_op_bound(N_ODD, c_S, primes_tail_op)
    D_o = M_o - lam0_o - (beta_o**2) / (lam_hio_eff - lam0_o) if lam_hio_eff > lam0_o else mp.mpf("-inf")
    if D_o > sum((rhos_o[m] ** 2) / Q_rro_eff[m, m] for m in range(r_odd)) and lam0_o > 0:
        M_eff_o = Q_rro_eff - (1 / D_o) * (mp.matrix(rhos_o) * mp.matrix(rhos_o).T)
        lam_odd_lb = min(mp.eigsy(M_eff_o)[0])
    else:
        lam_odd_lb = mp.mpf("-inf")

    return lam0_ub, lam0_lb, lam1_lb, lam_odd_lb


def eval_cosine_expansion(x1, x2, m_dim=18):
    """Express g(t) = cos^2(pi t / L1) 1_{|t|<=L1/2} in L^2([-L2/2, L2/2]) Fourier basis
    and verify exact Weil form equality Q_{W, x2}(iota g) == Q_{W, x1}(g)."""
    L1, L2 = mp.log(mp.mpf(x1)), mp.log(mp.mpf(x2))
    coeffs1 = [mp.mpf(0)] * (m_dim + 1)
    coeffs2 = [mp.mpf(0)] * (m_dim + 1)
    for k in range(m_dim + 1):
        ak1 = (1 / mp.sqrt(L1)) if k == 0 else mp.sqrt(2 / L1)
        ak2 = (1 / mp.sqrt(L2)) if k == 0 else mp.sqrt(2 / L2)
        g_fn = lambda t: (mp.cos(mp.pi * t / L1) ** 2)
        coeffs1[k] = mp.quad(lambda t, ak=ak1, k=k: g_fn(t) * ak * mp.cos(2 * mp.pi * k * t / L1), [-L1 / 2, L1 / 2])
        coeffs2[k] = mp.quad(lambda t, ak=ak2, k=k: g_fn(t) * ak * mp.cos(2 * mp.pi * k * t / L2), [-L1 / 2, L1 / 2])
    _, _, _, Q1, _, _ = T.build_even_zeta_blocks(x1, m_dim, include_poles=True)
    _, _, _, Q2, _, _ = T.build_even_zeta_blocks(x2, m_dim, include_poles=True)
    val1 = mp.fsum(coeffs1[i] * Q1[i, j] * coeffs1[j] for i in range(m_dim + 1) for j in range(m_dim + 1))
    val2 = mp.fsum(coeffs2[i] * Q2[i, j] * coeffs2[j] for i in range(m_dim + 1) for j in range(m_dim + 1))
    return val1, val2


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 11: CONTINUOUS-INTERVAL CONNES STEP 1 ACROSS REAL x IN (2, 5]")
    print("=" * 80)

    # [CP2_1] Closed-form T_{log 2 / L} & L-derivative across (2, 3]
    print("\n--- [CP2_1] Analytic Rescaled Shift tilde{T}_{log 2 / L} Matrix & Derivative ---")
    for x in (mp.mpf("2.1"), mp.mpf("2.5"), mp.mpf("2.95")):
        L = mp.log(x)
        alpha = mp.log(2) / L
        _, _, _, Q_full, _, _ = T.build_even_zeta_blocks(x, 12, include_poles=False, omit_primes=None)
        _, _, _, Q_arch, _, _ = T.build_even_zeta_blocks(x, 12, include_poles=False, omit_primes={2})
        P2_obs = Q_arch - Q_full
        T_exact = T.rescaled_prime_shift_matrix(alpha, 12)
        w2 = mp.log(2) / mp.sqrt(2)
        err_mat = max(abs(P2_obs[i, j] - w2 * T_exact[i, j]) for i in range(13) for j in range(13))
        h = mp.mpf("1e-9")
        dL_num = (T.rescaled_prime_shift_matrix(mp.log(2) / (L + h), 12) - T.rescaled_prime_shift_matrix(mp.log(2) / (L - h), 12)) / (2 * h)
        dL_ana = (-mp.log(2) / (L**2)) * T.rescaled_prime_shift_deriv(alpha, 12)
        err_der = max(abs(dL_num[i, j] - dL_ana[i, j]) for i in range(13) for j in range(13))
        check(
            err_mat < mp.mpf("1e-22") and err_der < mp.mpf("1e-12"),
            f"[CP2_1] x={mp.nstr(x, 3)}: tilde{{T}}_(log2/L) match err={mp.nstr(err_mat, 2)}, d/dL err={mp.nstr(err_der, 2)}",
        )

    # [CP2_2] Isometric Domain-Inclusion Identity across prime birth x=2.0 -> x=3.5
    print("\n--- [CP2_2] Isometric Domain-Inclusion Identity Across Prime Birth ---")
    q1, q2 = eval_cosine_expansion(2, mp.mpf("3.5"), m_dim=28)
    rel_diff = abs(q1 - q2) / abs(q1)
    check(
        rel_diff < mp.mpf("1e-5"),
        f"[CP2_2] Test vector in L^2([-log2/2, log2/2]) gives Q_(3.5)(iota g)={mp.nstr(q2, 7)} == Q_(2)(g)={mp.nstr(q1, 7)} (rel={mp.nstr(rel_diff, 3)})",
    )

    # [CP2_3] Exhaustive Continuous-Interval Chain across ALL real x in (2, 5]
    print("\n--- [CP2_3] Cauchy Domain-Inclusion Chain Across ALL Real x in (2, 5] ---")
    chain_specs = [
        (mp.mpf("2"), 120, 220, 1, 120, 220, 1),
        (mp.mpf("2.45"), 150, 280, 2, 130, 260, 2),
        (mp.mpf("3"), 200, 350, 2, 140, 300, 2),
        (mp.mpf("3.5"), 230, 480, 3, 180, 420, 3),
        (mp.mpf("4"), 260, 650, 3, 220, 650, 3),
        (mp.mpf("5"), 360, 1400, 6, 340, 1800, 6),
    ]
    results = []
    for x, nd, ne, rm, no, ko, ro in chain_specs:
        ub0, lb0, lb1, lb_odd = certify_endpoint(x, nd, ne, rm, no, ko, ro)
        print(
            f"  x={mp.nstr(x, 4):>4}: lam0 in [{mp.nstr(lb0, 4)}, {mp.nstr(ub0, 4)}], "
            f"lam1 >= {mp.nstr(lb1, 4)}, lam_odd >= {mp.nstr(lb_odd, 4)}"
        )
        check(
            lb0 > 0 and lb1 > ub0 and lb_odd > ub0,
            f"[CP2_3a] Endpoint x={mp.nstr(x, 4)} infinite-dim Step 1 positive, simple & even",
        )
        results.append((x, ub0, lb0, lb1, lb_odd))

    for k in range(len(results) - 1):
        x1, ub0_1, _, _, _ = results[k]
        x2, _, lb0_2, lb1_2, lb_odd_2 = results[k + 1]
        gap_bnd = min(lb1_2, lb_odd_2)
        check(
            lb0_2 > 0 and ub0_1 < gap_bnd,
            f"[CP2_3b] Continuous link [{mp.nstr(x1, 4)}, {mp.nstr(x2, 4)}]: "
            f"lam0(x1)={mp.nstr(ub0_1, 4)} < min(lam1, lam_odd)({mp.nstr(x2, 4)})={mp.nstr(gap_bnd, 4)}",
        )

    # [CP2_4] Non-vacuity negative control: missing p=3 at x=3.2 fails positivity
    print("\n--- [CP2_4] Adversarial Control (Omitting p=3 Past x=3.0 Breaks Positivity) ---")
    _, _, _, Q_omit3, _, _ = T.build_even_zeta_blocks(mp.mpf("3.2"), 40, include_poles=True, omit_primes={3})
    lam_omit3 = min(mp.eigsy(Q_omit3)[0])
    check(
        lam_omit3 < 0,
        f"[CP2_4] Non-vacuity: pushing p=2-only formula past x=3 (x=3.2) fails (lam0 = {mp.nstr(lam_omit3, 4)} < 0)",
    )

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
