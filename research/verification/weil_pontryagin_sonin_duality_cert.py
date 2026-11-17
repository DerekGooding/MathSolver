#!/usr/bin/env python3
r"""
================================================================================
STAGE 5 / CYCLE 10: PONTRYAGIN Pi_1 KREIN-SPACE & SONIN-HYPERPLANE DUALITY
================================================================================

Certifies the experimental / non-classical Krein-space geometry of the restricted
Weil quadratic form A_x = A_{no-pole, x} + 2 |b_x><b_x| on L^2_even([-L/2, L/2]):

  1. [PSD1] Pontryagin Pi_1 Signature & Sonin Hyperplane Identity:
     Because A_{no-pole, x} has Morse index 1 (mu_0 < 0 < mu_1), the indefinite
     pairing [f, g]_{Pi_1} = <f, A_{no-pole, x} g> makes L^2_even([-L/2, L/2])
     a Pontryagin space of index 1. Connes' Sonin space S_x = {g : g^(+-i/2) = 0}
     is identically the orthogonal hyperplane b_x^perp, on which the rank-1 pole
     2|<b_x, g>|^2 vanishes identically: A_x|_{b_x^perp} === A_{no-pole, x}|_{b_x^perp}.

  2. [PSD2] Infinite-Coupling Limit alpha -> +infty, Interlacing & Prolate Cluster:
     For A_x(alpha) = A_{no-pole, x} + alpha |b_x><b_x|, the ground eigenvalue
     lambda_0(alpha) is strictly increasing in alpha and converges as alpha -> +infty
     to nu_0(x) = lambda_min(A_x|_{b_x^perp}), solving Psi_x(nu) = <b_x, (A_0 - nu I)^{-1} b_x> = 0.
     We verify the universal 3-way interlacing ladder
       0 < lambda_0 < nu_0 < mu_1 < lambda_1 < nu_1 < mu_2
     across x in {2, 3, 4, 5, 7}. While nu_0(x)/lambda_0(x) amplifies positivity by
     410x (x=2) to >1.4e6x (x=7), the data also reveal a fundamental structural law:
     nu_0(x) is O(1) ONLY at x=2 (0.5472) and collapses super-exponentially at x>=3
     along a growing prolate cluster inside S_x (K(x) modes < 0.05), above which
     the post-prolate Sonin spectrum jumps immediately back to O(1) (>0.50).

  3. [PSD3] Infinite-Dimensional Certification of the Amplified Sonin Gap:
     Because <g, A_x g> = <g, A_x(alpha) g> for all g in S_x and all alpha >= 2,
     Feshbach-Schur on A_x(alpha=100) certifies on FULL L^2_even([-L/2, L/2])
     at x = 2, 3, 4 that nu_0^inf(2) >= 0.45, nu_0^inf(3) >= 7e-4, nu_0^inf(4) >= 7e-8
     (>330x, >12,000x, and >78,000x larger than lambda_0(A_x)) with reduced bases.

  4. [PSD4] Pillar 3 Resolvent Pinning & Three-Phase Pontryagin Breakdown:
     Verifies eta_0 = -2 <b_x, eta_0> (A_0 - lam_0 I)^{-1} b_x, the exact norm
     identity 4|<b_x, eta_0>|^2 Psi'_x(lam_0) = 1, the O(1) boundary-to-gap law
     C_bdry(eta_0)^2 / lam_0(A_x), and the three-phase Pontryagin transition via
     omitted primes as Psi_x(0) crosses -1/2 and then 0.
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

DPS = 60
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


def eval_boundary_val(eta, L):
    """Evaluate eta(L/2) in the orthonormal even cosine basis on [-L/2, L/2]."""
    n = len(eta) - 1
    return (eta[0] + mp.sqrt(2) * mp.fsum(((-1) ** j) * eta[j] for j in range(1, n + 1))) / mp.sqrt(L)


def analyze_pontryagin_sonin(x, n_dim=55, omit_primes=None):
    """Compute Pontryagin Pi_1 eigenvalues, Sonin spectrum, secular Psi, and resolvent data."""
    L, _, b_vec, Q_nopole, _, _ = T.build_even_zeta_blocks(
        x, n_dim, include_poles=False, omit_primes=omit_primes
    )
    Q_full = Q_nopole.copy()
    for i in range(n_dim + 1):
        for j in range(n_dim + 1):
            Q_full[i, j] += 2 * b_vec[i] * b_vec[j]

    E0, V0 = mp.eigsy(Q_nopole)
    o0 = sorted(range(n_dim + 1), key=lambda k: E0[k])
    mus = [E0[o0[m]] for m in range(len(o0))]

    E1, V1 = mp.eigsy(Q_full)
    o1 = sorted(range(n_dim + 1), key=lambda k: E1[k])
    lams = [E1[o1[m]] for m in range(len(o1))]
    eta0 = [V1[j, o1[0]] for j in range(n_dim + 1)]

    # Project both Q_nopole and Q_full onto Connes' Sonin hyperplane b_x^perp
    Q_son_nopole, _, _ = T.sonin_projected_matrix(Q_nopole, b_vec)
    Q_son_full, _, _ = T.sonin_projected_matrix(Q_full, b_vec)
    proj_diff = max(
        abs(Q_son_full[i, j] - Q_son_nopole[i, j])
        for i in range(Q_son_full.rows)
        for j in range(Q_son_full.cols)
    )

    Es, _ = mp.eigsy(Q_son_full)
    nus = sorted([+v for v in Es])

    # Homogeneous secular Psi(lam) = <b, (Q_nopole - lam I)^{-1} b> and derivative
    overlaps_sq = [
        mp.fsum(b_vec[j] * V0[j, idx] for j in range(n_dim + 1)) ** 2 for idx in o0
    ]
    psi_0 = mp.fsum(overlaps_sq[m] / mus[m] for m in range(len(o0)))
    psi_nu0 = mp.fsum(overlaps_sq[m] / (mus[m] - nus[0]) for m in range(len(o0)))
    psi_lam0 = mp.fsum(overlaps_sq[m] / (mus[m] - lams[0]) for m in range(len(o0)))
    psi_prime_lam0 = mp.fsum(overlaps_sq[m] / ((mus[m] - lams[0]) ** 2) for m in range(len(o0)))

    b_dot_eta = mp.fsum(b_vec[j] * eta0[j] for j in range(n_dim + 1))
    eta_bdry = eval_boundary_val(eta0, L)
    c_bdry_sq = (L / 2) * (eta_bdry**2)

    return {
        "L": L,
        "Q_nopole": Q_nopole,
        "b_vec": b_vec,
        "mus": mus,
        "lams": lams,
        "nus": nus,
        "mu0": mus[0],
        "mu1": mus[1],
        "lam0": lams[0],
        "lam1": lams[1],
        "nu0": nus[0],
        "proj_diff": proj_diff,
        "psi_0": psi_0,
        "psi_nu0": psi_nu0,
        "psi_lam0": psi_lam0,
        "psi_prime_lam0": psi_prime_lam0,
        "b_dot_eta": b_dot_eta,
        "c_bdry_sq": c_bdry_sq,
        "overlaps_sq": overlaps_sq,
    }


def certify_infinite_dim_sonin_gap(x, alpha=mp.mpf(100), n_dim=80, n_exp=180, r_modes=1, target_frac=mp.mpf("0.85")):
    """Certify a positive lower bound on lambda_min(A_x|_{S_x^even}) on full L^2_even([-L/2, L/2])
    by applying Feshbach-Schur positivity to A_x(alpha) = A_{no-pole, x} + alpha |b><b|."""
    C0, C1, c_S, c_S1, c_S2, primes_tail_op, primes_off_op, pp = WINF.analytic_tail_constants(x)
    L, S_arr, b_vec, Q_nopole, Q_strip_nopole, diag_tail_nopole = T.build_even_zeta_blocks(
        x, n_dim, n_exp=n_exp, include_poles=False
    )

    sh = mp.sinh(L / 4)
    w = [2 * mp.pi * k / L for k in range(n_exp + 1)]
    A_fac = [1 / mp.sqrt(L)] + [mp.sqrt(2 / L)] * n_exp
    b_full = [A_fac[0] * 4 * sh] + [
        A_fac[k] * 2 * ((-1) ** k) * sh / (2 * (mp.mpf("0.25") + w[k] ** 2))
        for k in range(1, n_exp + 1)
    ]

    Q_alpha = Q_nopole.copy()
    for i in range(n_dim + 1):
        for j in range(n_dim + 1):
            Q_alpha[i, j] += alpha * b_full[i] * b_full[j]

    Q_strip_alpha = {
        k: [Q_strip_nopole[k][j] + alpha * b_full[j] * b_full[k] for j in range(n_dim + 1)]
        for k in range(n_dim + 1, n_exp + 1)
    }

    diag_alpha = [
        diag_tail_nopole[idx] + alpha * (b_full[n_dim + 1 + idx] ** 2)
        for idx in range(len(diag_tail_nopole))
    ]
    diag_gap = min(
        diag_alpha[idx] - WINF.diag_lower_bound(n_dim + 1 + idx, C0, C1, primes_tail_op)
        for idx in range(len(diag_alpha))
    )
    assert diag_gap >= 0

    etas, Q_rr, delta_res, lam0_ub, lam_hi_lb = T.certified_eigh_subspace(Q_alpha, r_modes)
    Q_rr_eff = Q_rr - delta_res * mp.eye(r_modes)
    lam_hi_eff = lam_hi_lb - delta_res
    er_eff, _ = mp.eigsy(Q_rr_eff)
    lam0_eff = min(er_eff)

    b_scaled = [mp.sqrt(alpha / 2) * bj for bj in b_vec]
    rhos = []
    for m in range(r_modes):
        eta_m = etas[m]
        r_exp = mp.sqrt(
            mp.fsum(
                mp.fsum(Q_strip_alpha[k][j] * eta_m[j] for j in range(n_dim + 1)) ** 2
                for k in range(n_dim + 1, n_exp + 1)
            )
        )
        r_tail = WINF.mode_tail_norm_ub_even(
            L, pp, S_arr[: n_dim + 1], b_scaled, eta_m, n_dim, n_exp, c_S, c_S1, c_S2, primes_off_op
        )
        rhos.append(mp.sqrt(r_exp**2 + r_tail**2))

    m_k = min(
        WINF.diag_lower_bound(k, C0, C1, primes_tail_op) for k in range(n_exp + 1, n_exp + 60)
    )
    M_N = m_k - WINF.offdiag_tail_op_bound(n_exp, c_S, primes_tail_op)
    beta_hi = WINF.s2_tail_hs_bound_even(L, S_arr, b_scaled, n_dim, n_exp, c_S, primes_off_op)

    D2 = M_N - lam0_eff - (beta_hi**2) / (lam_hi_eff - lam0_eff)
    schur_sum = mp.fsum((rhos[m] ** 2) / er_eff[m] for m in range(r_modes))

    lam_t = target_frac * lam0_eff
    D2_t = M_N - lam_t - (beta_hi**2) / (lam_hi_eff - lam_t)
    schur_t = mp.fsum((rhos[m] ** 2) / (er_eff[m] - lam_t) for m in range(r_modes))
    return lam0_ub, lam_t, D2, schur_sum, D2_t - schur_t


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 10: PONTRYAGIN Pi_1 KREIN-SPACE & SONIN-HYPERPLANE DUALITY")
    print("=" * 80)

    print("\n[PSD1/PSD2] Pontryagin Pi_1 signature, Sonin interlacing & prolate cluster law (N=55):")
    cached_res = {}
    for x in (2, 3, 4, 5, 7):
        res = analyze_pontryagin_sonin(x, n_dim=55)
        cached_res[x] = res
        amp = res["nu0"] / res["lam0"]
        k_prolate = sum(1 for v in res["nus"] if v < mp.mpf("0.05"))
        post_prolate = res["nus"][k_prolate]

        # Check infinite-coupling convergence alpha -> +infty via exact rank-1 secular + direct eigsy cross-check
        alpha_chain = []
        if x in (2, 3, 5):
            # Also verify exact agreement with direct mp.eigsy at alpha = 10^4
            Q_chk = res["Q_nopole"].copy()
            n1 = Q_chk.rows
            for i in range(n1):
                for j in range(n1):
                    Q_chk[i, j] += mp.mpf(10**4) * res["b_vec"][i] * res["b_vec"][j]
            lam_1e4_eig = min(mp.eigsy(Q_chk)[0])
            for alp in (1, 2, 10, 10**4, 10**8):
                # Find unique root of 1/alp + Psi(lam) = 0 in (mu0, nu0) using bisection
                lo, hi = res["mu0"] + mp.mpf("1e-25"), res["nu0"]
                target_rhs = -mp.mpf(1) / alp
                for _ in range(160):
                    mid = (lo + hi) / 2
                    psi_m = mp.fsum(res["overlaps_sq"][k] / (res["mus"][k] - mid) for k in range(len(res["mus"])))
                    if psi_m < target_rhs:
                        lo = mid
                    else:
                        hi = mid
                alpha_chain.append((lo + hi) / 2)
            assert abs(alpha_chain[-2] - lam_1e4_eig) < mp.mpf("1e-35"), "Secular root matches direct mp.eigsy"

        print(
            f"  x={x}: mu0={mp.nstr(res['mu0'], 5):>8}, lam0={mp.nstr(res['lam0'], 4):>10}, "
            f"nu0={mp.nstr(res['nu0'], 5):>10}, mu1={mp.nstr(res['mu1'], 5):>10} | "
            f"amp=nu0/lam0={mp.nstr(amp, 4):>9} | K_prol={k_prolate}, post_prol={mp.nstr(post_prolate, 5)}"
        )
        check(
            res["mu0"] < 0 < res["mu1"] and res["proj_diff"] < mp.mpf("1e-50"),
            f"[PSD1] x={x}: Morse index 1 & pole annihilates on Sonin S_x=b_x^perp (diff={mp.nstr(res['proj_diff'], 2)})",
        )
        interlace = (
            mp.mpf("0")
            < res["lams"][0]
            < res["nus"][0]
            < res["mus"][1]
            < res["lams"][1]
            < res["nus"][1]
            < res["mus"][2]
        )
        psi_tol = mp.mpf("1e-35") if x <= 5 else mp.mpf("1e-18")
        check(
            interlace and abs(res["psi_nu0"]) < psi_tol and post_prolate > mp.mpf("0.45"),
            f"[PSD2] x={x}: Universal interlacing 0<lam0<nu0<mu1<lam1<nu1<mu2, Psi(nu0)=0 & post-prolate={mp.nstr(post_prolate, 4)}>0.45",
        )
        if alpha_chain:
            strict_inc = all(alpha_chain[k] < alpha_chain[k + 1] for k in range(len(alpha_chain) - 1))
            conv_err = abs(alpha_chain[-1] - res["nu0"])
            check(
                strict_inc and alpha_chain[-1] < res["nu0"] and conv_err < mp.mpf("1e-6"),
                f"[PSD2] x={x}: alpha -> +infty strictly ascends to Sonin nu0 (gap={mp.nstr(conv_err, 3)})",
            )

    print("\n[PSD3] Infinite-dimensional certification of amplified Sonin gap on L^2_even([-L/2, L/2]):")
    # Note: at alpha=100, (N_dim, N_exp, r_modes) is much smaller than unprojected Cycle 8
    specs_inf = [
        (2, 80, 180, 1, mp.mpf("0.45"), mp.mpf("0.001333")),
        (3, 140, 260, 1, mp.mpf("7e-4"), mp.mpf("5.75e-8")),
        (4, 180, 380, 2, mp.mpf("7e-8"), mp.mpf("8.9e-13")),
    ]
    mp.dps = T.mp.dps = T.WF.mp.dps = WINF.mp.dps = WINF.WF.mp.dps = 35
    for x, nd, ne, rm, floor_req, lam_phys in specs_inf:
        lam_ub, lam_t, d2_0, schur_0, margin_t = certify_infinite_dim_sonin_gap(
            x, alpha=mp.mpf(100), n_dim=nd, n_exp=ne, r_modes=rm
        )
        gain_x = lam_t / lam_phys
        check(
            d2_0 > schur_0 and margin_t > 0 and lam_t >= floor_req,
            f"[PSD3] x={x} ({nd},{ne},r={rm}): FULL inf-dim Sonin gap >= {mp.nstr(lam_t, 4)} "
            f"({mp.nstr(gain_x, 4)}x > lam0; margin={mp.nstr(margin_t, 4)})",
        )
    mp.dps = T.mp.dps = T.WF.mp.dps = WINF.mp.dps = WINF.WF.mp.dps = DPS

    print("\n[PSD4] Pillar 3 Resolvent Pinning & Three-Phase Pontryagin Breakdown:")
    for x in (2, 3, 4, 5):
        res = cached_res[x]
        res_norm_id = abs(4 * (res["b_dot_eta"] ** 2) * res["psi_prime_lam0"] - 1)
        print(
            f"  x={x}: lam0={mp.nstr(res['lam0'], 4):>10}, |<b,eta0>|^2={mp.nstr(res['b_dot_eta']**2, 5):>10}, "
            f"Psi'(lam0)={mp.nstr(res['psi_prime_lam0'], 5):>10}, C_bdry^2/lam0={mp.nstr(res['c_bdry_sq']/res['lam0'], 5)}"
        )
        check(
            res_norm_id < mp.mpf("1e-45") and abs(res["psi_lam0"] + mp.mpf("0.5")) < mp.mpf("1e-45"),
            f"[PSD4] x={x}: Exact resolvent norm 4|<b,eta0>|^2 Psi'(lam0)=1 & Psi(lam0)=-1/2",
        )

    # Three-phase Pontryagin transition via omitted-prime controls (n_dim=30, dps=35):
    mp.dps = T.mp.dps = T.WF.mp.dps = 35
    p1 = analyze_pontryagin_sonin(mp.mpf("2.25"), n_dim=30, omit_primes={2, 3})
    p2 = analyze_pontryagin_sonin(mp.mpf("2.40"), n_dim=30, omit_primes={2, 3})
    p3 = analyze_pontryagin_sonin(5, n_dim=30, omit_primes={3})
    print(
        f"  Phase I   (empty, x=2.25): mu1={mp.nstr(p1['mu1'], 5):>8}, Psi(0)={mp.nstr(p1['psi_0'], 5):>8}, "
        f"lam0={mp.nstr(p1['lam0'], 4):>9}, nu0={mp.nstr(p1['nu0'], 5):>8}"
    )
    print(
        f"  Phase II  (empty, x=2.40): mu1={mp.nstr(p2['mu1'], 5):>8}, Psi(0)={mp.nstr(p2['psi_0'], 5):>8}, "
        f"lam0={mp.nstr(p2['lam0'], 4):>9}, nu0={mp.nstr(p2['nu0'], 5):>8}"
    )
    print(
        f"  Phase III (omit 3, x=5.0): mu1={mp.nstr(p3['mu1'], 5):>8}, Psi(0)={mp.nstr(p3['psi_0'], 5):>8}, "
        f"lam0={mp.nstr(p3['lam0'], 4):>9}, nu0={mp.nstr(p3['nu0'], 5):>8}"
    )
    check(
        p1["mu1"] > 0 and p1["psi_0"] < mp.mpf("-0.5") and p1["lam0"] > 0 and p1["nu0"] > 0,
        "[PSD4] Phase I  : Morse index 1 & Psi(0) < -1/2 => both full A_x and Sonin S_x positive",
    )
    check(
        p2["mu1"] > 0 and mp.mpf("-0.5") < p2["psi_0"] < 0 and p2["lam0"] < 0 and p2["nu0"] > 0,
        "[PSD4] Phase II : Morse index 1 & Psi(0) in (-1/2, 0) => full A_x fails (lam0 < 0) while Sonin S_x stays positive (nu0 > 0)",
    )
    check(
        p3["mu1"] < 0 and p3["lam0"] < p3["nu0"] < p3["mu1"] < 0,
        "[PSD4] Phase III: Morse index shifts 1 -> 2 (mu1 < 0) => Cauchy interlacing traps Sonin nu0 < mu1 < 0",
    )
    mp.dps = T.mp.dps = T.WF.mp.dps = DPS

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
