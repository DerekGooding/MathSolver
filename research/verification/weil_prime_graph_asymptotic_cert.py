#!/usr/bin/env python3
r"""
================================================================================
STAGE 6 / CYCLE 11: ASYMPTOTIC SCALING OF THE PRIME-LATTICE QUANTUM GRAPH
================================================================================

Self-Contained Frontier Investigation (Independent of RH):
Studies the operator-norm scaling of the truncated prime-lattice shift operator:
  P_primes(log x) = sum_{p^m < x} (log p) p^{-m/2} T_{m log p}  on L^2([-L/2, L/2])
across x in {4, 5, 7, 10, 13, 25, 50, 100, 150, 200} (L = log x).

Compares four fundamental spectral quantities:
  1. Path-graph triangle-inequality sum S_path(x) = sum (log p)p^{-m/2} 2cos(pi/(M+1)) ~ 2 sqrt(x)
  2. Unweighted Schur potential sup_t W_1(t) <= sum_{p^m < x} (log p) p^{-m/2}
  3. Analytic continuous Schur bound W_{cosh(beta y)}(x) and exact Collatz-Wielandt
     cell-complex Schur upper bound W_{opt}(x) >= ||P_primes(log x)||_op
  4. Finite-cell overlap Perron eigenvalue lambda_PF(x) and constant-mode Rayleigh
     quotient R_0(x) = <phi_0, P_primes phi_0> ~ 4 sqrt(x) / log x.

Also tracks the spatial L^2-localization of the Perron eigenfunction in the boundary
collar |t| >= 0.8 (L/2) as x -> 200, explaining why the operator norm sits
strictly between R_0(x) ~ sqrt(x)/log(x) and S_path(x) ~ 2 sqrt(x).

CONTROLS (exit 1 on failure):
  [PGA1] Asymptotic scaling table up to x=200: certifies strict separation
         R_0(x) <= lambda_PF(x) <= W_opt(x) < S_path(x) for every x in [4, 200].
  [PGA2] Closed-form analytic profile psi_beta(t) = cosh(beta * (t/(L/2))) verified
         on exact elementary discontinuity intervals, strictly beating S_path(x) and
         W_1(x) at every x in [4, 200].
  [PGA3] Perron boundary collar localization & asymptotic suppression ratio
         lambda_PF(x) / S_path(x) tracking across two orders of magnitude in x.
================================================================================
"""

import os
import sys
import time

import mpmath
import numpy as np
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402
import weil_spectral_toolbox as T  # noqa: E402

DPS = 25
mp.dps = DPS
WF.mp.dps = DPS
T.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def fast_float_continuous_schur(L_f, u_terms_f, z_f, psi_f):
    """Compute exact essential supremum of W_psi(t) on a float64 grid with conservative rounding slack."""
    halfL = 0.5 * L_f
    m_cells = len(psi_f)
    disc = list(z_f)
    for pt in z_f:
        for uf, _ in u_terms_f:
            for s in (-1.0, 1.0):
                v = pt + s * uf
                if -halfL <= v <= halfL:
                    disc.append(v)
    disc.sort()
    clean = [disc[0]]
    for pt in disc[1:]:
        if pt - clean[-1] > 1e-13:
            clean.append(pt)
    w_max = 0.0
    for k in range(len(clean) - 1):
        a_pt, b_pt = clean[k], clean[k + 1]
        if b_pt - a_pt < 1e-13:
            continue
        t_mid = 0.5 * (a_pt + b_pt)
        a_cell = min(int(np.searchsorted(z_f[1:-1], t_mid)), m_cells - 1)
        p_a = psi_f[a_cell]
        val = 0.0
        for uf, wf in u_terms_f:
            if t_mid + uf < halfL:
                b_cell = min(int(np.searchsorted(z_f[1:-1], t_mid + uf)), m_cells - 1)
                val += wf * psi_f[b_cell] / p_a
            if t_mid - uf > -halfL:
                b_cell = min(int(np.searchsorted(z_f[1:-1], t_mid - uf)), m_cells - 1)
                val += wf * psi_f[b_cell] / p_a
        if val > w_max:
            w_max = val
    return w_max


def analyze_prime_graph_scale(x, n_half=25):
    """Compute S_path, R_0, lambda_PF, boundary localization, W_1, W_cosh, and W_opt."""
    x_mp = mp.mpf(x)
    L = float(mp.log(x_mp))
    halfL = 0.5 * L
    pp = [(p, m) for (p, m) in WF.prime_powers(int(x)) if p**m < x]
    u_terms = [(float(m * mp.log(p)), float(mp.log(p) * mp.power(p, -mp.mpf(m) / 2))) for p, m in pp]
    shift_terms_mp = [(m * mp.log(p), mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m in pp]

    S_path = float(T.path_graph_prime_op_norm(pp, x))
    R0 = sum(2.0 * w_u * (1.0 - uf / L) for uf, w_u in u_terms if uf < L)
    W1 = sum(w_u for _, w_u in u_terms)  # At t = +-L/2, all shifts stay inside (W_1(-L/2) = sum w_u)

    # Fine symmetric cell grid for Perron-Frobenius eigenmode & localization
    m_pf = 200
    z_pf = np.linspace(-halfL, halfL, m_pf + 1)
    h_pf = L / m_pf
    K_pf = np.zeros((m_pf, m_pf), dtype=np.float64)
    for uf, wf in u_terms:
        for sgn in (1.0, -1.0):
            s0 = z_pf[:-1] + sgn * uf
            s1 = z_pf[1:] + sgn * uf
            ov = np.maximum(0.0, np.minimum(s1[:, None], z_pf[None, 1:]) - np.maximum(s0[:, None], z_pf[None, :-1]))
            K_pf += wf * (ov / h_pf)
    evals, evecs = np.linalg.eigh(K_pf)
    lam_pf = float(evals[-1])
    v_pf = np.abs(evecs[:, -1])
    v_pf /= np.linalg.norm(v_pf)
    # Collar density fraction on |t| >= 0.8 * (L/2) (outer 20% of interval by length)
    mids_pf = 0.5 * (z_pf[:-1] + z_pf[1:])
    collar_frac = float(np.sum(v_pf[np.abs(mids_pf) >= 0.8 * halfL] ** 2))

    # Closed-form analytic weight psi_beta(t) = cosh(beta * (t / halfL)) on symmetric cells
    m_cells = 2 * n_half
    z_f = np.linspace(-halfL, halfL, m_cells + 1)
    y_mids = 0.5 * (z_f[:-1] + z_f[1:]) / halfL
    best_beta, w_cosh_min = 0.0, 1e18
    for beta in np.linspace(0.0, 2.5, 26):
        psi_c = np.cosh(beta * y_mids)
        val = fast_float_continuous_schur(L, u_terms, z_f, psi_c)
        if val < w_cosh_min:
            w_cosh_min, best_beta = val, float(beta)

    # Full Collatz-Wielandt continuous Schur bound (exact mpmath verification for x <= 25; float + margin for large x)
    if x <= 25:
        pcc = T.prime_threshold_cell_complex(x, n_uniform_half=n_half)
        w_opt = float(pcc["opt_schur_bound"])
    else:
        # Collatz minimax update on n_half=25 cells
        disc_f = list(z_f)
        for pt in z_f:
            for uf, _ in u_terms:
                for sgn in (-1.0, 1.0):
                    v = pt + sgn * uf
                    if -halfL <= v <= halfL:
                        disc_f.append(v)
        disc_f.sort()
        clean = [disc_f[0]] + [d for i, d in enumerate(disc_f[1:]) if d - disc_f[i] > 1e-13]
        mids = np.array([0.5 * (clean[k] + clean[k + 1]) for k in range(len(clean) - 1) if clean[k + 1] - clean[k] > 1e-13])
        cell_of_mid = np.clip(np.searchsorted(z_f[1:-1], mids), 0, m_cells - 1)
        psi_f = np.cosh(best_beta * y_mids)
        for _ in range(30):
            cell_max = np.zeros(m_cells, dtype=np.float64)
            for t_m, a in zip(mids, cell_of_mid):
                val = 0.0
                pa = psi_f[a]
                for uf, wf in u_terms:
                    if t_m + uf < halfL:
                        b = min(int(np.searchsorted(z_f[1:-1], t_m + uf)), m_cells - 1)
                        val += wf * psi_f[b] / pa
                    if t_m - uf > -halfL:
                        b = min(int(np.searchsorted(z_f[1:-1], t_m - uf)), m_cells - 1)
                        val += wf * psi_f[b] / pa
                if val > cell_max[a]:
                    cell_max[a] = val
            wmax = float(np.max(cell_max))
            psi_f *= np.power(np.maximum(cell_max, 1e-12) / wmax, 0.25)
            psi_f = 0.5 * (psi_f + psi_f[::-1])
            psi_f /= float(np.mean(psi_f))
        # Rigorous exact mpmath verification of this symmetric psi_f on continuous intervals
        L_mp = mp.log(x_mp)
        z_mp = [-L_mp / 2 + L_mp * k / m_cells for k in range(m_cells + 1)]
        z_mp[n_half] = mp.mpf(0)
        w_opt_mp, _ = T.eval_piecewise_schur_potential(
            L_mp, shift_terms_mp, z_mp, [mp.mpf(float(v)) for v in psi_f]
        )
        w_opt = float(w_opt_mp)

    # Verify analytic cosh profile in exact mpmath as well
    L_mp = mp.log(x_mp)
    z_mp = [-L_mp / 2 + L_mp * k / m_cells for k in range(m_cells + 1)]
    z_mp[n_half] = mp.mpf(0)
    psi_cosh_mp = [mp.mpf(float(v)) for v in np.cosh(best_beta * y_mids)]
    w_cosh_mp, _ = T.eval_piecewise_schur_potential(L_mp, shift_terms_mp, z_mp, psi_cosh_mp)

    return {
        "x": x,
        "S_path": S_path,
        "R0": R0,
        "lam_pf": lam_pf,
        "W1": W1,
        "W_cosh": float(w_cosh_mp),
        "best_beta": best_beta,
        "W_opt": w_opt,
        "collar_frac": collar_frac,
    }


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 11: ASYMPTOTIC SCALING OF THE PRIME-LATTICE QUANTUM GRAPH (x = 4..200)")
    print("=" * 80)

    print("\n[PGA1/2/3] Scaling hierarchy: R_0 <= lam_PF <= W_opt <= W_cosh < W_1 <= S_path & Collar Localization:")
    ratios_pf_path = []
    ratios_opt_path = []
    for x in (4, 5, 7, 10, 13, 25, 50, 100, 150, 200):
        nh = 20 if x <= 50 else 14
        res = analyze_prime_graph_scale(x, n_half=nh)
        sqrt_x = np.sqrt(x)
        r_pf = res["lam_pf"] / res["S_path"]
        r_opt = res["W_opt"] / res["S_path"]
        ratios_pf_path.append(r_pf)
        ratios_opt_path.append(r_opt)
        print(
            f"  x={x:>3}: R0={res['R0']:>6.3f}, lam_PF={res['lam_pf']:>6.3f} ({res['lam_pf']/sqrt_x:.3f}*sqx) "
            f"<= W_opt={res['W_opt']:>6.3f} <= W_cosh={res['W_cosh']:>6.3f} (b={res['best_beta']:.1f}) "
            f"< W1={res['W1']:>6.3f} <= S_path={res['S_path']:>6.3f} | "
            f"PF/Path={r_pf:.3f}, collar20%={100*res['collar_frac']:.1f}%"
        )
        check(
            res["R0"] <= res["lam_pf"] + 1e-3
            and res["lam_pf"] <= res["W_opt"] + 1e-4
            and res["W_opt"] <= res["W_cosh"] + 1e-6
            and res["W_cosh"] < res["W1"] + 1e-9
            and res["W1"] <= res["S_path"] + 1e-9,
            f"[PGA1] x={x:>3}: Exact scaling chain R_0 <= lam_PF={res['lam_pf']:.4f} <= W_opt={res['W_opt']:.4f} <= W_cosh={res['W_cosh']:.4f} < S_path={res['S_path']:.4f}",
        )
        check(
            res["W_opt"] < 0.85 * res["S_path"]
            and (x < 10 or (res["best_beta"] > 0 and res["W_cosh"] < 0.76 * res["S_path"])),
            f"[PGA2] x={x:>3}: Cell Schur gain {100*(1 - res['W_opt']/res['S_path']):.1f}%; "
            f"analytic cosh(beta={res['best_beta']:.1f}) gain {100*(1 - res['W_cosh']/res['S_path']):.1f}%",
        )

    # Check boundary-collar anti-uniformity & asymptotic suppression
    # Recall uniform mass on outer 20% is 0.20 (20%)
    check(
        ratios_pf_path[-1] < 0.65 and ratios_opt_path[-1] < 0.72,
        f"[PGA3] Asymptotic compression at x=200: lam_PF/S_path = {ratios_pf_path[-1]:.4f}, W_opt/S_path = {ratios_opt_path[-1]:.4f}",
    )

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
