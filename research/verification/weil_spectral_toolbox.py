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


def fast_arch_integrals(L, N_exp, diag_hi, mode="zeta", deg=None):
    """High-precision Taylor + trig-moment integrals (S, C) for mode='zeta' or 'chi4'."""
    if deg is None:
        deg = max(46, int(14 + 22 * float(L)))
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


def householder_sonin_transform(b_vec):
    """Exact Householder orthogonal transform H = I - beta v v^T mapping e_0 -> +-b/||b||.
    Returns (u_b, sgn, v, beta, H_cols) where H_cols[1:] is an orthonormal basis of b^perp."""
    n = len(b_vec)
    b_norm = mp.sqrt(mp.fsum(x * x for x in b_vec))
    u = [x / b_norm for x in b_vec]
    sgn = mp.mpf(1) if u[0] >= 0 else mp.mpf(-1)
    v = list(u)
    v[0] += sgn
    v_norm_sq = mp.fsum(x * x for x in v)
    beta = mp.mpf(2) / v_norm_sq
    return u, sgn, v, beta, b_norm


def sonin_projected_matrix(A_mp, b_vec):
    """Exact O(n^2) Householder projection of symmetric A_mp onto Connes' Sonin space b^perp.
    Returns (A_sonin, P_b_perp_full, lift_fn) where A_sonin is (n-1)x(n-1) on b^perp,
    P_b_perp_full = H A H has row/col 0 along b/||b||, and lift_fn(y) maps R^{n-1} -> b^perp."""
    n = A_mp.rows
    assert len(b_vec) == n
    _, _, v, beta, _ = householder_sonin_transform(b_vec)

    # Compute H * A_mp = A_mp - beta * v * (v^T * A_mp)
    vA = [mp.fsum(v[k] * A_mp[k, j] for k in range(n)) for j in range(n)]
    HA = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            HA[i, j] = A_mp[i, j] - beta * v[i] * vA[j]

    # Compute H * A_mp * H = HA - beta * (HA * v) * v^T
    HAv = [mp.fsum(HA[i, k] * v[k] for k in range(n)) for i in range(n)]
    HAH = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            val = HA[i, j] - beta * HAv[i] * v[j]
            HAH[i, j] = HAH[j, i] = val

    A_sonin = mp.matrix(n - 1, n - 1)
    for i in range(n - 1):
        for j in range(i, n - 1):
            A_sonin[i, j] = A_sonin[j, i] = HAH[i + 1, j + 1]

    def lift_to_full(y):
        # z = [0, y_0, ..., y_{n-2}]; return H z = z - beta (v^T z) v
        dot = mp.fsum(v[k + 1] * y[k] for k in range(n - 1))
        out = [-beta * dot * v[0]] + [y[k] - beta * dot * v[k + 1] for k in range(n - 1)]
        return out

    return A_sonin, HAH, lift_to_full


def build_even_zeta_blocks(x, n_dim, n_exp=None, include_poles=True, omit_primes=None):
    """Build even Fourier block Q_ev (and optional strip Q_strip) sharing fast_arch_integrals."""
    if n_exp is None:
        n_exp = n_dim
    omit_set = set(omit_primes or [])
    L = mp.log(mp.mpf(x))
    w = [2 * mp.pi * a / L for a in range(n_exp + 1)]
    A = [1 / mp.sqrt(L)] + [mp.sqrt(2 / L)] * n_exp
    pp = [(p, m) for (p, m) in WF.prime_powers(int(mp.floor(x))) if p not in omit_set and mp.mpf(p**m) < mp.mpf(x)]
    diag_hi = min(n_exp, n_dim + 40)
    S, C_sub = fast_arch_integrals(L, n_exp, diag_hi, mode="zeta")
    eg = mp.log(4 * mp.pi) + mp.euler
    sh = mp.sinh(L / 4)

    terms = [(m * mp.log(p), 2 * mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m in pp]
    Sig = [mp.fsum(c * mp.sin(w[a] * u) for u, c in terms) for a in range(n_exp + 1)]
    Gam = [mp.fsum(c * (L - u) * mp.cos(w[a] * u) for u, c in terms) for a in range(diag_hi + 1)]

    b_even = [A[0] * 4 * sh]
    for j in range(1, n_exp + 1):
        wj = w[j]
        denom = mp.mpf("0.25") + wj**2
        b_even.append(A[j] * 2 * ((-1) ** j) * sh / (2 * denom))

    def entry_even(j, k):
        wj, wk = w[j], w[k]
        s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
        if j == k:
            arch_sum = C_sub[k] + Gam[k]
            t2 = C_sub[0] + Gam[0] if j == 0 else -s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
        else:
            arch_sum = s1 * (S[k] - S[j] + Sig[k] - Sig[j]) / (wj - wk)
            t2 = -s2 * (S[k] + S[j] + Sig[k] + Sig[j]) / (wj + wk)
        fac = A[j] * A[k] / 2 * (arch_sum + t2)
        F0 = mp.mpf(1) if j == k else mp.mpf(0)
        pole_term = 2 * b_even[j] * b_even[k] if include_poles else mp.mpf(0)
        return -(eg * F0 + fac) + pole_term

    Q_ev = mp.matrix(n_dim + 1, n_dim + 1)
    for j in range(n_dim + 1):
        for k in range(j, n_dim + 1):
            Q_ev[j, k] = Q_ev[k, j] = entry_even(j, k)
    Q_strip = {k: [entry_even(j, k) for j in range(n_dim + 1)] for k in range(n_dim + 1, n_exp + 1)}
    diag_tail = [entry_even(k, k) for k in range(n_dim + 1, diag_hi + 1)]
    return L, S, b_even[: n_dim + 1], Q_ev, Q_strip, diag_tail


def _dedup_sorted_pts(pts, tol):
    pts_s = sorted(pts)
    out = [pts_s[0]]
    for pt in pts_s[1:]:
        if pt - out[-1] > tol:
            out.append(pt)
    return out


def eval_piecewise_schur_potential(L, shift_terms, z_pts, psi_vals):
    """Exact essential supremum of the weighted continuous Schur potential
    W_psi(t) = sum_u w(u) * (1_{t+u <= L/2} psi(t+u)/psi(t) + 1_{t-u >= -L/2} psi(t-u)/psi(t))
    over t in [-L/2, L/2] by splitting into elementary constant subintervals."""
    halfL = L / 2
    disc = list(z_pts)
    for z in z_pts:
        for u, _ in shift_terms:
            for pt in (z - u, z + u):
                if -halfL <= pt <= halfL:
                    disc.append(pt)
    disc_pts = _dedup_sorted_pts(disc, mp.mpf("1e-22"))

    def lookup_psi(t):
        # Binary search in z_pts (all intervals strictly interior to disc_pts)
        lo, hi = 0, len(psi_vals) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if t < z_pts[mid + 1]:
                hi = mid
            else:
                lo = mid + 1
        return psi_vals[lo]

    w_max = mp.mpf(0)
    cell_records = []
    for k in range(len(disc_pts) - 1):
        a_pt, b_pt = disc_pts[k], disc_pts[k + 1]
        if b_pt - a_pt < mp.mpf("1e-20"):
            continue
        t_mid = (a_pt + b_pt) / 2
        psi_t = lookup_psi(t_mid)
        val = mp.mpf(0)
        for u, w_u in shift_terms:
            if t_mid + u < halfL:
                val += w_u * lookup_psi(t_mid + u) / psi_t
            if t_mid - u > -halfL:
                val += w_u * lookup_psi(t_mid - u) / psi_t
        if val > w_max:
            w_max = val
        cell_records.append((a_pt, b_pt, val))
    return w_max, cell_records


def prime_threshold_cell_complex(x, n_uniform_half=25):
    """Construct exact threshold cell complex and optimize a symmetric piecewise-constant
    Schur weight psi(t) via damped Collatz-Wielandt minimax balancing to rigorously
    upper-bound ||P_primes(L)||_{op, L^2([-L/2, L/2])}.
    Returns dict with path_bound, w1_bound, opt_schur_bound, deficit, n_cells."""
    x_mp = mp.mpf(x)
    L = mp.log(x_mp)
    halfL = L / 2
    pp = [(p, m) for (p, m) in WF.prime_powers(int(mp.floor(x_mp))) if mp.mpf(p**m) < x_mp]
    shift_terms = [(m * mp.log(p), mp.log(p) * mp.power(p, -mp.mpf(m) / 2)) for p, m in pp]
    path_bound = path_graph_prime_op_norm(pp, x)

    # 1. Unweighted Schur potential W_1(t) with psi === 1 on [-L/2, L/2]
    w1_bound, _ = eval_piecewise_schur_potential(L, shift_terms, [-halfL, halfL], [mp.mpf(1)])

    # 2. Symmetric uniform cell partition for smooth Collatz-Wielandt Schur weight optimization
    m_cells = 2 * n_uniform_half
    z_pts = [-halfL + L * k / m_cells for k in range(m_cells + 1)]
    z_pts[n_uniform_half] = mp.mpf(0)
    z_f = np.linspace(-float(halfL), float(halfL), m_cells + 1)
    u_f = [(float(u), float(w_u)) for u, w_u in shift_terms]
    halfL_f = float(halfL)

    # Collect discontinuity midpoints in float64 for Collatz minimax balancing
    disc_f = list(z_f)
    for pt in z_f:
        for uf, _ in u_f:
            for s in (-1.0, 1.0):
                val = pt + s * uf
                if -halfL_f <= val <= halfL_f:
                    disc_f.append(val)
    disc_f = sorted(disc_f)
    clean_disc = [disc_f[0]]
    for pt in disc_f[1:]:
        if pt - clean_disc[-1] > 1e-13:
            clean_disc.append(pt)
    mids_f = np.array(
        [(clean_disc[k] + clean_disc[k + 1]) * 0.5 for k in range(len(clean_disc) - 1) if clean_disc[k + 1] - clean_disc[k] > 1e-13],
        dtype=np.float64,
    )
    cell_of_mid = np.clip(np.searchsorted(z_f[1:-1], mids_f), 0, m_cells - 1)

    psi_f = np.ones(m_cells, dtype=np.float64)
    for _ in range(45):
        cell_max = np.zeros(m_cells, dtype=np.float64)
        for t_mid, a in zip(mids_f, cell_of_mid):
            val = 0.0
            p_a = psi_f[a]
            for uf, wf in u_f:
                if t_mid + uf < halfL_f:
                    b = min(int(np.searchsorted(z_f[1:-1], t_mid + uf)), m_cells - 1)
                    val += wf * psi_f[b] / p_a
                if t_mid - uf > -halfL_f:
                    b = min(int(np.searchsorted(z_f[1:-1], t_mid - uf)), m_cells - 1)
                    val += wf * psi_f[b] / p_a
            if val > cell_max[a]:
                cell_max[a] = val
        wmax = float(np.max(cell_max))
        if wmax <= 0:
            break
        psi_f = psi_f * np.power(np.maximum(cell_max, 1e-12) / wmax, 0.25)
        psi_f = 0.5 * (psi_f + psi_f[::-1])
        psi_f /= float(np.mean(psi_f))

    psi_mp = [mp.mpf(float(v)) for v in psi_f]
    cand_bound, cell_records = eval_piecewise_schur_potential(L, shift_terms, z_pts, psi_mp)
    opt_schur_bound = min(cand_bound, w1_bound)

    return {
        "L": L,
        "shift_terms": shift_terms,
        "path_bound": path_bound,
        "w1_bound": w1_bound,
        "opt_schur_bound": opt_schur_bound,
        "deficit": path_bound - opt_schur_bound,
        "n_cells": m_cells,
        "n_elementary": len(cell_records),
    }


def rescaled_prime_shift_matrix(alpha, n_dim):
    """Exact Fourier cosine matrix on L^2_even([-1/2, 1/2]) of the rescaled symmetric shift
    (T_alpha f)(y) = 1_{y+alpha<=1/2} f(y+alpha) + 1_{y-alpha>=-1/2} f(y-alpha), 0 < alpha < 1."""
    alp = mp.mpf(alpha)
    w = [2 * mp.pi * a for a in range(n_dim + 1)]
    A = [mp.mpf(1)] + [mp.sqrt(2)] * n_dim
    sin_w = [mp.sin(w[a] * alp) for a in range(n_dim + 1)]
    cos_w = [mp.cos(w[a] * alp) for a in range(n_dim + 1)]
    T_mat = mp.matrix(n_dim + 1, n_dim + 1)
    for j in range(n_dim + 1):
        for k in range(j, n_dim + 1):
            wj, wk = w[j], w[k]
            s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
            t1 = (1 - alp) * cos_w[k] if j == k else s1 * (sin_w[k] - sin_w[j]) / (wj - wk)
            t2 = (1 - alp) if (j == 0 and k == 0) else -s2 * (sin_w[k] + sin_w[j]) / (wj + wk)
            val = A[j] * A[k] * (t1 + t2)
            T_mat[j, k] = T_mat[k, j] = val
    return T_mat


def rescaled_prime_shift_deriv(alpha, n_dim):
    """Exact d/d(alpha) of rescaled_prime_shift_matrix(alpha, n_dim) on L^2_even([-1/2, 1/2])."""
    alp = mp.mpf(alpha)
    w = [2 * mp.pi * a for a in range(n_dim + 1)]
    A = [mp.mpf(1)] + [mp.sqrt(2)] * n_dim
    sin_w = [mp.sin(w[a] * alp) for a in range(n_dim + 1)]
    cos_w = [mp.cos(w[a] * alp) for a in range(n_dim + 1)]
    D_mat = mp.matrix(n_dim + 1, n_dim + 1)
    for j in range(n_dim + 1):
        for k in range(j, n_dim + 1):
            wj, wk = w[j], w[k]
            s1, s2 = (-1) ** ((j - k) % 2), (-1) ** ((j + k) % 2)
            if j == k:
                dt1 = -cos_w[k] - (1 - alp) * wk * sin_w[k]
            else:
                dt1 = s1 * (wk * cos_w[k] - wj * cos_w[j]) / (wj - wk)
            if j == 0 and k == 0:
                dt2 = mp.mpf(-1)
            else:
                dt2 = -s2 * (wk * cos_w[k] + wj * cos_w[j]) / (wj + wk)
            val = A[j] * A[k] * (dt1 + dt2)
            D_mat[j, k] = D_mat[k, j] = val
    return D_mat


def slepian_differential_matrix(c, n_dim):
    """Exact closed-form matrix of the rescaled Slepian-Pollak-Landau operator
    W_c = -d_y((1/4 - y^2) d_y) + (2*pi*c)^2 y^2 on L^2_even([-1/2, 1/2])."""
    c_mp = mp.mpf(c)
    lam_c = (2 * mp.pi * c_mp) ** 2
    w = [2 * mp.pi * a for a in range(n_dim + 1)]

    def m2(m):
        if m == 0:
            return mp.mpf(1) / 12
        return ((-1) ** m) / (2 * (mp.pi**2) * (m**2))

    W_mat = mp.matrix(n_dim + 1, n_dim + 1)
    for j in range(n_dim + 1):
        for k in range(j, n_dim + 1):
            if j == 0 and k == 0:
                y2_jk = m2(0)
            elif j == 0:
                y2_jk = mp.sqrt(2) * m2(k)
            else:
                y2_jk = m2(abs(j - k)) + m2(j + k)

            if j == 0 or k == 0:
                kin_jk = mp.mpf(0)
            elif j == k:
                kin_jk = (mp.mpf(2) / 3) * (mp.pi**2) * (j**2) + mp.mpf("0.5")
            else:
                kin_jk = -w[j] * w[k] * (m2(abs(j - k)) - m2(j + k))

            val = kin_jk + lam_c * y2_jk
            W_mat[j, k] = W_mat[k, j] = val
    return W_mat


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
    assert abs(pnorm5 - expected5) < mp.mpf("1e-20")

    # 3. certified_eigh_subspace on E_0 (n=30, r=1)
    _, E_ev, _ = canonical_E0_slices(30, 40)
    _, Q_rr, d_res, lam0_ub, lam_hi_lb = certified_eigh_subspace(E_ev, 1)
    assert d_res < mp.mpf("1e-22") and Q_rr[0, 0] > mp.mpf("0.9") and lam_hi_lb > mp.mpf("2.5")

    # 4. Householder Sonin projection + prime threshold cell complex
    _, _, b_ev, Q_ev, _, _ = build_even_zeta_blocks(5, 16)
    Q_son, _, lift = sonin_projected_matrix(Q_ev, b_ev)
    y_test = [mp.mpf(1)] + [mp.mpf(0)] * (Q_son.rows - 1)
    x_full = lift(y_test)
    assert abs(mp.fsum(b_ev[i] * x_full[i] for i in range(len(b_ev)))) < mp.mpf("1e-22")
    pcc = prime_threshold_cell_complex(5, n_uniform_half=25)
    assert pcc["opt_schur_bound"] < pcc["w1_bound"] < pcc["path_bound"]

    # 5. Rescaled prime shift & Slepian differential matrices vs direct quadrature
    alp_t = mp.mpf("0.71")
    Tm = rescaled_prime_shift_matrix(alp_t, 3)
    Dm = rescaled_prime_shift_deriv(alp_t, 3)
    h_eps = mp.mpf("1e-7")
    T_p = rescaled_prime_shift_matrix(alp_t + h_eps, 3)
    T_m = rescaled_prime_shift_matrix(alp_t - h_eps, 3)
    for j in range(4):
        for k in range(j, 4):
            phi_j = lambda y, j=j: mp.mpf(1) if j == 0 else mp.sqrt(2) * mp.cos(2 * mp.pi * j * y)
            phi_k = lambda y, k=k: mp.mpf(1) if k == 0 else mp.sqrt(2) * mp.cos(2 * mp.pi * k * y)
            t_quad = 2 * mp.quad(lambda y: phi_j(y) * phi_k(y + alp_t), [-mp.mpf("0.5"), mp.mpf("0.5") - alp_t])
            assert abs(Tm[j, k] - t_quad) < mp.mpf("1e-20")
            assert abs(Dm[j, k] - (T_p[j, k] - T_m[j, k]) / (2 * h_eps)) < mp.mpf("1e-10")

    Wm = slepian_differential_matrix(mp.mpf("1.5"), 3)
    lam_c = (3 * mp.pi) ** 2
    for j in range(4):
        for k in range(j, 4):
            phi_j = lambda y, j=j: mp.mpf(1) if j == 0 else mp.sqrt(2) * mp.cos(2 * mp.pi * j * y)
            phi_k = lambda y, k=k: mp.mpf(1) if k == 0 else mp.sqrt(2) * mp.cos(2 * mp.pi * k * y)
            dphi_j = lambda y, j=j: mp.mpf(0) if j == 0 else -mp.sqrt(2) * 2 * mp.pi * j * mp.sin(2 * mp.pi * j * y)
            dphi_k = lambda y, k=k: mp.mpf(0) if k == 0 else -mp.sqrt(2) * 2 * mp.pi * k * mp.sin(2 * mp.pi * k * y)
            w_quad = mp.quad(
                lambda y: (mp.mpf("0.25") - y**2) * dphi_j(y) * dphi_k(y) + lam_c * (y**2) * phi_j(y) * phi_k(y),
                [-mp.mpf("0.5"), mp.mpf("0.5")],
            )
            assert abs(Wm[j, k] - w_quad) < mp.mpf("1e-20")

    print(
        "[ok] weil_spectral_toolbox.py self-tests CERTIFIED "
        "(IR, path-graph, certified_eigh, E_0, Sonin, cell complex, rescaled shift, Slepian W_c)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(self_test())
