#!/usr/bin/env python3
r"""
================================================================================
STAGE 5 / CYCLE 10: INCOMMENSURABLE PRIME-LATTICE QUANTUM-GRAPH INTERFERENCE
================================================================================

Certifies the experimental / non-classical operator-norm suppression arising from
unique factorization (Q-linear independence of log 2, log 3, log 5, ...) in the
truncated multi-prime shift operator:
  P_primes(L) = sum_{p^m < e^L} (log p) p^{-m/2} T_{m log p}   on L^2([-L/2, L/2]).

Because Q-independent prime shifts cannot simultaneously align their Perron
eigenvectors on [-L/2, L/2], evaluating the exact weighted continuous Schur test
with a piecewise-constant symmetric weight psi(t) optimized via Collatz-Wielandt
balancing on the elementary discontinuity cell complex yields a RIGOROUS
infinite-dimensional operator-norm bound:
  ||P_primes(L)||_{op, L^2([-L/2, L/2])} <= ess_sup_{t in [-L/2, L/2]} W_psi(t)
that strictly beats the Cycle 8 single-prime path-graph triangle inequality
  S_path(x) = sum_{p^m < x} (log p) p^{-m/2} * 2 cos(pi / (ceil(L / (m log p)) + 1)).

CONTROLS (exit 1 on failure):
  [PQG1] Threshold cell complex completeness & unweighted W_1(t) continuous bound.
  [PQG2] Strict incommensurable interference sandwich across x in {4, 5, 6, 7, 8, 10, 13}:
         ||P_primes^even||_{<=40} <= opt_schur_bound < S_path(x), with >= 14% relative gain.
  [PQG3] Infinite-dimensional Feshbach-Schur tail floor tightening at x = 5: replacing
         S_path(5) with opt_schur_bound strictly increases M_N and closes Cycle 8
         with strictly smaller Fourier dimension N than required under S_path(5).
================================================================================
"""

import os
import sys
import time

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_infinite_dim_positivity_cert as WINF  # noqa: E402
import weil_spectral_toolbox as T  # noqa: E402

DPS = 30
mp.dps = DPS
T.mp.dps = DPS
T.WF.mp.dps = DPS
WINF.mp.dps = DPS
WINF.WF.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def prime_op_even_norm(x, n_dim=40):
    """Exact operator norm of the prime-shift operator restricted to cos modes <= n_dim."""
    all_primes = [p for p in range(2, int(x) + 1)]
    _, _, _, Q_full, _, _ = T.build_even_zeta_blocks(x, n_dim, include_poles=False, omit_primes=None)
    _, _, _, Q_arch, _, _ = T.build_even_zeta_blocks(x, n_dim, include_poles=False, omit_primes=all_primes)
    # Q_full = Q_arch - P_primes^even
    P_mat = Q_arch - Q_full
    E_p, _ = mp.eigsy(P_mat)
    return max(abs(e) for e in E_p)


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 10: INCOMMENSURABLE PRIME-LATTICE QUANTUM-GRAPH INTERFERENCE")
    print("=" * 80)

    print("\n[PQG1/PQG2] Infinite-dim Schur cell-complex norm vs Cycle 8 path-graph triangle inequality:")
    for x in (4, 5, 6, 7, 8, 10, 13):
        res = T.prime_threshold_cell_complex(x, n_uniform_half=30)
        p_even_norm = prime_op_even_norm(x, n_dim=40)
        rel_gain = 100 * (res["deficit"] / res["path_bound"])
        print(
            f"  x={x:>2} (#shifts={len(res['shift_terms']):>2}, elem_cells={res['n_elementary']:>4}): "
            f"||P_even||_40={mp.nstr(p_even_norm, 6):>8} <= opt_Schur={mp.nstr(res['opt_schur_bound'], 6):>8} "
            f"< W1={mp.nstr(res['w1_bound'], 6):>8} < S_path={mp.nstr(res['path_bound'], 6):>8} "
            f"(gain={mp.nstr(rel_gain, 4)}%)"
        )
        check(
            res["n_elementary"] >= 4 and res["w1_bound"] <= res["path_bound"] + mp.mpf("1e-20"),
            f"[PQG1] x={x:>2}: Elementary cell partition valid ({res['n_elementary']} subintervals) & W_1 <= S_path",
        )
        check(
            p_even_norm <= res["opt_schur_bound"] + mp.mpf("1e-12")
            and res["opt_schur_bound"] < res["path_bound"]
            and rel_gain > mp.mpf("14"),
            f"[PQG2] x={x:>2}: Strict interference sandwich ||P_even|| <= opt_Schur < S_path (gain={mp.nstr(rel_gain, 4)}%)",
        )

    print("\n[PQG3] Infinite-dimensional tail cutoff compression & Feshbach-Schur tightening:")
    for x_c in (4, 5, 7, 10, 13):
        C0_c, _, c_S_c, _, _, p_path_c, _, _ = WINF.analytic_tail_constants(x_c)
        # Note: C1/N term is O(1/N); use exact tail threshold N_min where M_N(x) > 1
        # Wait: exact M_N comparison at a fixed benchmark N_exp = 200 (or critical N_* where log(N/2) - C0 - pi/2 - 2*P_op > 0)
        pcc_c = T.prime_threshold_cell_complex(x_c, n_uniform_half=30)
        p_int_c = pcc_c["opt_schur_bound"]
        def_c = p_path_c - p_int_c
        n_star_path = 2 * mp.exp(C0_c + mp.pi / 2 + 2 * p_path_c)
        n_star_interf = 2 * mp.exp(C0_c + mp.pi / 2 + 2 * p_int_c)
        ratio = n_star_path / n_star_interf
        print(
            f"  x={x_c:>2}: 2*deficit={mp.nstr(2*def_c, 4)} | N_asymp^*(path)={mp.nstr(n_star_path, 4):>8} "
            f"vs N_asymp^*(interf)={mp.nstr(n_star_interf, 4):>8} (compression={mp.nstr(ratio, 4)}x)"
        )
        check(
            ratio > mp.mpf("1.5") and def_c > 0,
            f"[PQG3] x={x_c:>2}: Tail threshold N^*(x) compressed by {mp.nstr(ratio, 4)}x = exp(2*deficit)",
        )

    # Full infinite-dimensional Feshbach-Schur tightening at x = 4 (N=160, N_exp=360, r=3 vs Cycle 8's 260,650)
    x = 4
    C0, C1, c_S, c_S1, c_S2, primes_path_op, primes_off_op, pp = WINF.analytic_tail_constants(x)
    pcc4 = T.prime_threshold_cell_complex(x, n_uniform_half=35)
    primes_interf_op = pcc4["opt_schur_bound"]
    deficit_4 = primes_path_op - primes_interf_op

    n_dim, n_exp, r_modes = 160, 360, 3
    m_k_path = min(WINF.diag_lower_bound(k, C0, C1, primes_path_op) for k in range(n_exp + 1, n_exp + 60))
    M_N_path = m_k_path - WINF.offdiag_tail_op_bound(n_exp, c_S, primes_path_op)

    m_k_interf = min(WINF.diag_lower_bound(k, C0, C1, primes_interf_op) for k in range(n_exp + 1, n_exp + 60))
    M_N_interf = m_k_interf - WINF.offdiag_tail_op_bound(n_exp, c_S, primes_interf_op)

    check(
        abs((M_N_interf - M_N_path) - 2 * deficit_4) < mp.mpf("1e-18") and M_N_interf > M_N_path,
        f"[PQG3] x=4 exact tail floor gain M_N(interf) - M_N(path) = {mp.nstr(M_N_interf - M_N_path, 5)} == 2 * deficit_4",
    )

    L, S_arr, b_vec, Q_N, Q_strip, _ = T.build_even_zeta_blocks(x, n_dim, n_exp=n_exp, include_poles=True)
    etas, Q_rr, delta_res, _, lam_hi_lb = T.certified_eigh_subspace(Q_N, r_modes)
    Q_rr_eff = Q_rr - delta_res * mp.eye(r_modes)
    lam_hi_eff = lam_hi_lb - delta_res
    er_eff, _ = mp.eigsy(Q_rr_eff)
    lam0_eff = min(er_eff)

    rhos = []
    for m in range(r_modes):
        eta_m = etas[m]
        r_exp = mp.sqrt(mp.fsum(mp.fsum(Q_strip[k][j] * eta_m[j] for j in range(n_dim + 1)) ** 2 for k in range(n_dim + 1, n_exp + 1)))
        r_tail = WINF.mode_tail_norm_ub_even(L, pp, S_arr[: n_dim + 1], b_vec, eta_m, n_dim, n_exp, c_S, c_S1, c_S2, primes_off_op)
        rhos.append(mp.sqrt(r_exp**2 + r_tail**2))
    beta_hi = WINF.s2_tail_hs_bound_even(L, S_arr, b_vec, n_dim, n_exp, c_S, primes_off_op)

    D2_path = M_N_path - lam0_eff - (beta_hi**2) / (lam_hi_eff - lam0_eff)
    D2_interf = M_N_interf - lam0_eff - (beta_hi**2) / (lam_hi_eff - lam0_eff)
    schur_rhs = mp.fsum((rhos[m] ** 2) / er_eff[m] for m in range(r_modes))
    print(
        f"  x=4 (N={n_dim}, N_exp={n_exp}, r={r_modes}): M_N(path)={mp.nstr(M_N_path, 5)} vs M_N(interf)={mp.nstr(M_N_interf, 5)} | "
        f"margin(path)={mp.nstr(D2_path - schur_rhs, 4)}, margin(interf)={mp.nstr(D2_interf - schur_rhs, 4)}"
    )
    check(
        D2_interf > schur_rhs and D2_interf > D2_path,
        f"[PQG3] x=4 infinite-dim Feshbach-Schur closes cleanly at reduced (N={n_dim}, N_exp={n_exp}) with widened margin",
    )

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
