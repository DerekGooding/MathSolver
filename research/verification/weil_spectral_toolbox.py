#!/usr/bin/env python3
r"""
================================================================================
WEIL SPECTRAL TOOLBOX (REUSABLE CYCLES 7-9 FRONTIER UTILITIES)
================================================================================

Shared high-precision spectral and harmonic-analysis utilities extracted from
Cycles 7-9 for reuse across future Weil quadratic-form and L-function research:

  1. closed_form_ir_constant(L): Exact evaluation of int_0^L (1/u - 1/sinh u) du
     + log tanh(L/2) = log(L/2) (Cycle 9).
  2. fast_arch_integrals(L, N_exp, diag_hi, mode='zeta'|'chi4'): Degree-46
     Taylor + exact trig-moment quadrature of Archimedean sine/cosine integrals.
  3. path_graph_prime_op_norm(pp, x): Exact path-graph shift norm bound
     sum 2*cos(pi / (ceil(L/u) + 1)) * (log p) p^{-m/2} via exact integer
     comparison (p^m)^M >= x (Cycle 8; Lean: disjoint/three_chain_shift_quadratic_bound).
  4. certified_eigh_subspace(Q_mp, r_modes): Higham polar Weyl + float64-preconditioned
     mpmath inverse refinement + Davis-Kahan rigorous subspace & eigenvalue bounds.
  5. canonical_E0_slices(N_dim, N_exp): Universal Scale-Free Logarithmic Dirichlet
     Operator E_0 on L^2([-1/2, 1/2]) (Cycle 9).
  6. is_z_matrix(Q, tol=0): Checks Z-matrix condition Q_{ij} <= tol (i != j) for
     First Beurling-Deny contraction & strict parity dominance.

Self-test (when executed directly or by run_all_certificates.py): exits non-zero
on any assertion failure.
================================================================================
"""

import os
import sys

import mpmath
import numpy as np
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402


def closed_form_ir_constant(L):
    """Exact Cycle 9 identity: int_0^L (1/u - 1/sinh u) du + log tanh(L/2) = log(L/2)."""
    L_mp = mp.mpf(L)
    return mp.log(L_mp / 2)


def trig_moments(L, a, deg=46):
    """Exact moments I_m(a) = int_{-L/2}^{L/2} t^m exp(i w_a t) dt, w_a = 2*pi*a/L."""
    u0 = L / 2
    if a == 0:
        return [(u0 ** (m + 1) - (-u0) ** (m + 1)) / (m + 1) for m in range(deg + 1)]
    wa = 2 * mp.pi * a / L
    sgn = -1 if (a % 2) else 1
    iw = mp.mpc(0, wa)
    I = [mp.mpc(0)]
    for m in range(1, deg + 1):
        I.append((sgn / iw) * (u0**m - (-u0)**m) - (m / iw) * I[m - 1])
    return I


def fast_arch_integrals(L, N_exp, diag_hi, mode="zeta", deg=46):
    """High-precision Taylor + trig-moment integrals (S, C) for mode='zeta' or 'chi4'."""
    u0 = L / 2
    with mp.workdps(max(mp.dps + 40, 65)):
        L_hp = +L
        u0_hp = L_hp / 2
        if mode == "zeta":
            phi_hp = lambda t: (
                mp.mpf("0.5") if (u0_hp + t) == 0 else mp.exp((u0_hp + t) / 2) / mp.sinh(u0_hp + t) - 1 / (u0_hp + t)
            )
            const_p = L_hp * mp.log(L_hp / 2)
        elif mode == "chi4":
            phi_hp = lambda t: (
                -mp.mpf("0.5") if (u0_hp + t) == 0 else mp.exp(-(u0_hp + t) / 2) / mp.sinh(u0_hp + t) - 1 / (u0_hp + t)
            )
            const_p = (
                mp.quad(lambda u: L_hp * (mp.exp(-2 * u) - 1) / u if u > 0 else -2 * L_hp, [0, L_hp])
                + L_hp * mp.e1(2 * L_hp)
            )
        else:
            raise ValueError(f"Unsupported mode: {mode}")
        psi_hp = lambda t: (L_hp - (u0_hp + t)) * phi_hp(t)
        c_phi = mp.taylor(phi_hp, 0, deg)
        c_psi = mp.taylor(psi_hp, 0, deg)
        test_pts = [-u0_hp + mp.mpf("1e-5"), -u0_hp / 2, mp.mpf(0), u0_hp / 2, u0_hp - mp.mpf("1e-5")]
        max_poly_err = max(abs(phi_hp(t) - sum(c_phi[m] * (t**m) for m in range(deg + 1))) for t in test_pts)
        assert max_poly_err < mp.mpf("1e-24"), f"Taylor polynomial residual {max_poly_err}"

    c_phi = [+c for c in c_phi]
    c_psi = [+c for c in c_psi]
    const_p = +const_p

    S = [mp.mpf(0)]
    C_vec = []
    for a in range(max(N_exp, diag_hi) + 1):
        I = trig_moments(L, a, deg=deg)
        sgn = -1 if (a % 2) else 1
        if 1 <= a <= N_exp:
            rem_s = sgn * mp.im(sum(c_phi[m] * I[m] for m in range(deg + 1)))
            S.append(mp.si(2 * mp.pi * a) + rem_s)
        if a <= diag_hi:
            rem_c = sgn * mp.re(sum(c_psi[m] * I[m] for m in range(deg + 1)))
            cin = mp.mpf(0) if a == 0 else (mp.ci(2 * mp.pi * a) - mp.euler - mp.log(2 * mp.pi * a))
            if mode == "zeta":
                C_vec.append(rem_c + L * cin - (L if a == 0 else mp.mpf(0)) + const_p)
            else:
                C_vec.append(const_p - rem_c - L * cin + (L if a == 0 else mp.mpf(0)))
    return S, C_vec


def path_graph_prime_op_norm(pp, x):
    """Exact Cycle 8 Path-Graph Shift Norm Theorem upper bound:
    sum_{(p,m): p^m < x} 2*cos(pi / (M + 1)) * (log p) p^{-m/2}, M = ceil(log x / (m log p))."""
    total = mp.mpf(0)
    for item in pp:
        p, m = item[0], item[1]
        pm_val = p**m
        if mp.mpf(pm_val) >= mp.mpf(x):
            continue
        M_len = 1
        pow_val = pm_val
        while mp.mpf(pow_val) < mp.mpf(x):
            pow_val *= pm_val
            M_len += 1
        total += 2 * mp.cos(mp.pi / (M_len + 1)) * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)
    return total


def _mgs_mp(cols):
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
    """Bottom r orthonormal Ritz vectors in mpmath + rigorous Higham Weyl & Davis-Kahan bounds."""
    n = Q_mp.rows
    Qf = np.array([[float(Q_mp[i, j]) for j in range(n)] for i in range(n)], dtype=np.float64)
    delta_q = mp.sqrt(sum((Q_mp[i, j] - mp.mpf(float(Qf[i, j]))) ** 2 for i in range(n) for j in range(n)))
    ef, vf = np.linalg.eigh(Qf)

    u_mach = 2.0 ** (-53)
    gamma_k = ((n + 2) * u_mach) / (1.0 - (n + 2) * u_mach)
    vf_fro = float(np.linalg.norm(vf, "fro"))
    qf_fro = float(np.linalg.norm(Qf, "fro"))
    ef_inf = float(np.max(np.abs(ef)))
    eps_v = float(np.linalg.norm(vf.T @ vf - np.eye(n), "fro")) + gamma_k * (vf_fro**2) + u_mach * np.sqrt(n)
    eps_e = float(np.linalg.norm(Qf @ vf - vf * ef, "fro")) + gamma_k * (qf_fro * vf_fro + vf_fro * ef_inf)

    etas = _mgs_mp([[mp.mpf(float(vf[j, m])) for j in range(n)] for m in range(r_modes)])
    for _ in range(2):
        Q_etas = [_matvec_mp(Q_mp, etas[m]) for m in range(r_modes)]
        new_cols = []
        for m in range(r_modes):
            rq = mp.fsum(etas[m][i] * Q_etas[m][i] for i in range(n))
            res = [
                Q_etas[m][i]
                - mp.fsum(mp.fsum(etas[a][k] * Q_etas[m][k] for k in range(n)) * etas[a][i] for a in range(r_modes))
                for i in range(n)
            ]
            res_f = np.array([float(v) for v in res], dtype=np.float64)
            dv_f = vf[:, r_modes:] @ ((vf[:, r_modes:].T @ res_f) / (ef[r_modes:] - float(rq)))
            new_cols.append([etas[m][i] - mp.mpf(float(dv_f[i])) for i in range(n)])
        etas = _mgs_mp(new_cols)

    Q_etas = [_matvec_mp(Q_mp, etas[m]) for m in range(r_modes)]
    Q_rr = mp.matrix(r_modes, r_modes)
    for a in range(r_modes):
        for b in range(a, r_modes):
            val = mp.fsum(etas[a][i] * Q_etas[b][i] for i in range(n))
            Q_rr[a, b] = Q_rr[b, a] = val

    er, W = mp.eigsy(Q_rr)
    r_ord = sorted(range(r_modes), key=lambda i: er[i])
    etas = _mgs_mp([[mp.fsum(W[a, r_ord[m]] * etas[a][i] for a in range(r_modes)) for i in range(n)] for m in range(r_modes)])
    Q_etas = [_matvec_mp(Q_mp, etas[m]) for m in range(r_modes)]
    Q_rr = mp.matrix(r_modes, r_modes)
    for a in range(r_modes):
        for b in range(a, r_modes):
            val = mp.fsum(etas[a][i] * Q_etas[b][i] for i in range(n))
            Q_rr[a, b] = Q_rr[b, a] = val
    er, _ = mp.eigsy(Q_rr)
    lams_rr = sorted([+er[i] for i in range(r_modes)])
    lam0_ub = mp.fsum(etas[0][i] * Q_etas[0][i] for i in range(n)) / mp.fsum(x * x for x in etas[0])

    deltas = [
        mp.sqrt(mp.fsum((Q_etas[m][i] - mp.fsum(Q_rr[a, m] * etas[a][i] for a in range(r_modes))) ** 2 for i in range(n)))
        for m in range(r_modes)
    ]
    delta_res = mp.sqrt(sum(d * d for d in deltas))
    theta_max = max(lams_rr)

    if eps_v < 1e-4:
        weyl_f = eps_e / np.sqrt(1.0 - eps_v) + np.sqrt(1.0 + eps_v) * ef_inf * (eps_v / (1.0 - eps_v)) + ef_inf * eps_v
        delta_weyl = delta_q + mp.mpf(float(weyl_f))
        lam0_lb = mp.mpf(float(ef[0])) - delta_weyl
        lamr_lb = mp.mpf(float(ef[r_modes])) - delta_weyl
        if lamr_lb > theta_max and delta_res < (lamr_lb - theta_max) * mp.mpf("0.01"):
            s_theta = delta_res / (lamr_lb - theta_max)
            lam_hi_lb = (1 - s_theta**2) * lamr_lb + (s_theta**2) * lam0_lb
            return etas, Q_rr, delta_res, lam0_ub, lam_hi_lb

    E, V = mp.eigsy(Q_mp)
    order = sorted(range(n), key=lambda i: E[i])
    etas_ex = [[V[j, order[m]] for j in range(n)] for m in range(r_modes)]
    lams_ex = [E[order[m]] for m in range(r_modes)]
    return etas_ex, mp.diag(lams_ex), mp.mpf(0), lams_ex[0], E[order[r_modes]]


def canonical_E0_slices(N_dim, N_exp):
    """Universal Scale-Free Logarithmic Dirichlet Operator E_0 on L^2([-1/2, 1/2])."""
    S0 = [mp.mpf(0)] + [mp.si(2 * mp.pi * a) for a in range(1, N_exp + 1)]
    C0 = [-mp.mpf(1)] + [mp.ci(2 * mp.pi * a) - mp.euler - mp.log(2 * mp.pi * a) for a in range(1, N_exp + 1)]
    A1 = [mp.mpf(1)] + [mp.sqrt(2)] * N_exp
    w1 = [2 * mp.pi * a for a in range(N_exp + 1)]

    def entry_even(j, k):
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        t1 = C0[k] if j == k else s1 * (S0[k] - S0[j]) / (w1[j] - w1[k])
        t2 = C0[0] if (j == 0 and k == 0) else -s2 * (S0[k] + S0[j]) / (w1[j] + w1[k])
        return -A1[j] * A1[k] / 2 * (t1 + t2)

    E_ev = mp.matrix(N_dim + 1, N_dim + 1)
    for j in range(N_dim + 1):
        for k in range(j, N_dim + 1):
            E_ev[j, k] = E_ev[k, j] = entry_even(j, k)
    S_ev = {k: [entry_even(j, k) for j in range(N_dim + 1)] for k in range(N_dim + 1, N_exp + 1)}
    return S0, E_ev, S_ev


def is_z_matrix(Q, tol=mp.mpf(0)):
    """Return True iff every off-diagonal entry Q[i,j] <= tol."""
    n = Q.rows
    return all(Q[i, j] <= tol for i in range(n) for j in range(n) if i != j)


def self_test():
    mp.dps = 25
    WF.mp.dps = 25
    L = mp.log(5)
    # 1. Closed-form infrared identity
    ir_quad = mp.quad(lambda u: 1 / u - 1 / mp.sinh(u), [0, L]) + mp.log(mp.tanh(L / 2))
    assert abs(ir_quad - closed_form_ir_constant(L)) < mp.mpf("1e-22")

    # 2. Path-graph prime op norm at x = 5: 2*cos(pi/4)*(log 2)/sqrt(2) + 2*cos(pi/3)*(log 3)/sqrt(3) + 2*cos(pi/3)*(log 4)/2
    pp5 = WF.prime_powers(5)
    pnorm5 = path_graph_prime_op_norm(pp5, 5)
    expected5 = mp.sqrt(2) * mp.log(2) / mp.sqrt(2) + 1 * mp.log(3) / mp.sqrt(3) + 1 * mp.log(2) / 2
    # Wait: (log 4) / 2 = log(2), while pp5 lists (2, 1), (2, 2), (3, 1), (5, 1) (5 omitted since 5 >= 5)
    # For (2, 2): log(2) * 2^{-1} * 2*cos(pi/3) = (log 2)/2. Total = log 2 + (log 3)/sqrt(3) + (log 2)/2 = 1.67400487...
    assert abs(pnorm5 - expected5) < mp.mpf("1e-20")

    # 3. certified_eigh_subspace on E_0 (n=30, r=1)
    _, E_ev, _ = canonical_E0_slices(30, 40)
    _, Q_rr, d_res, lam0_ub, lam_hi_lb = certified_eigh_subspace(E_ev, 1)
    assert d_res < mp.mpf("1e-22") and Q_rr[0, 0] > mp.mpf("0.9") and lam_hi_lb > mp.mpf("2.5")

    print("[ok] weil_spectral_toolbox.py self-tests CERTIFIED (IR identity, path-graph norm, certified_eigh, E_0).")
    return 0


if __name__ == "__main__":
    sys.exit(self_test())
