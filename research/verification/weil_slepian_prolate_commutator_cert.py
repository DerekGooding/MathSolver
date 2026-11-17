#!/usr/bin/env python3
r"""
================================================================================
STAGE 6 / CYCLE 11: SLEPIAN PROLATE SPHEROIDAL COMMUTATOR & PSWF COMPRESSION
================================================================================

Investigates the Sturm-Liouville differential origin of the Cycle 10 Prolate
Sonin Cluster (K_prol(x) in {0, 1, 2, 3, 5} exponentially small modes inside
S_x = b_x^perp separated from a >0.52 post-prolate bulk at x in {2, 3, 4, 5, 7})
via Connes' rescaled Slepian-Pollak-Landau operator on L^2_even([-1/2, 1/2]):

  W_c = -d_y((1/4 - y^2) d_y) + (2*pi*c)^2 y^2.

CONTROLS (exit 1 on failure):
  [SPC1] Exact W_c differential matrix spectrum & Slepian Sturm-Liouville
         growth across c in {0.5, 1.0, 1.5, 2.0, 2.5}.
  [SPC2] Subspace fidelity cos^2(theta) & commutator residual between the
         r-dimensional Connes-Weil prolate cluster (r = K_prol(x) + 1) and the
         bottom r Slepian eigenfunctions of W_{c*(x)} across x in {2, 3, 4, 5, 7}.
  [SPC3] Basis transformation comparison: tail cross-coupling norm
         ||P_{>M}^{PSWF} tilde{A}_x eta_0||_2 vs Fourier cosine ||P_{>M}^{cos} tilde{A}_x eta_0||_2.
================================================================================
"""

import os
import sys
import time

import mpmath
import numpy as np
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_spectral_toolbox as T  # noqa: E402

DPS = 40
mp.dps = DPS
T.mp.dps = DPS
T.WF.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def to_numpy(M):
    return np.array([[float(M[i, j]) for j in range(M.cols)] for i in range(M.rows)], dtype=np.float64)


def subspace_alignment(U, V):
    """Return (avg_cos2, min_sv) between orthonormal columns of U and V (shape n x r)."""
    M = U.T @ V
    svs = np.linalg.svd(M, compute_uv=False)
    return float(np.mean(svs**2)), float(np.min(svs))


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 11: SLEPIAN PROLATE SPHEROIDAL COMMUTATOR & PSWF COMPRESSION")
    print("=" * 80)

    # [SPC1] Exact W_c differential matrix spectrum
    print("\n--- [SPC1] Closed-Form Slepian Sturm-Liouville Operator W_c Spectrum ---")
    n_dim = 55
    for c_val in (0.5, 1.0, 1.5, 2.0, 2.5):
        Wm = T.slepian_differential_matrix(c_val, n_dim)
        W_np = to_numpy(Wm)
        sym_err = float(np.max(np.abs(W_np - W_np.T)))
        evals = np.linalg.eigvalsh(W_np)
        strict_inc = bool(np.all(np.diff(evals[:8]) > 1e-6))
        print(
            f"  c={c_val:>3}: lowest 5 evals(W_c) = {[round(float(v), 3) for v in evals[:5]]}"
        )
        check(
            sym_err < 1e-12 and evals[0] > 0 and strict_inc,
            f"[SPC1] c={c_val}: W_c symmetric, PD & strictly separated spectrum (chi_0={evals[0]:.4f})",
        )

    # [SPC2] Connes-Weil Prolate Cluster Alignment & Commutator across x in {2, 3, 4, 5, 7}
    print("\n--- [SPC2] Connes-Weil Prolate Cluster vs. Slepian Eigenfunctions ---")
    cw_cache = {}
    for x in (2, 3, 4, 5, 7):
        _, _, _, Q_ev, _, _ = T.build_even_zeta_blocks(x, n_dim, include_poles=True)
        E_mp, V_mp = mp.eigsy(Q_ev)
        ord_idx = sorted(range(n_dim + 1), key=lambda k: E_mp[k])
        lams = [E_mp[idx] for idx in ord_idx]
        # Cluster size r: count of modes below 0.05 (prolate cluster + pole-lifted ground mode)
        r_clust = sum(1 for v in lams if v < mp.mpf("0.05"))
        V_cw = np.column_stack([[float(V_mp[j, ord_idx[m]]) for j in range(n_dim + 1)] for m in range(r_clust)])
        A_np = to_numpy(Q_ev)

        # Grid search for effective Slepian bandwidth c*(x) maximizing avg cos^2 alignment
        best_c, best_cos2, best_smin, best_V_slep, best_W = 0.0, -1.0, 0.0, None, None
        c_grid = np.linspace(0.5, 5.5, 51)
        for c_cand in c_grid:
            W_np = to_numpy(T.slepian_differential_matrix(float(c_cand), n_dim))
            _, V_sl = np.linalg.eigh(W_np)
            avg_c2, s_min = subspace_alignment(V_cw, V_sl[:, :r_clust])
            if avg_c2 > best_cos2:
                best_cos2, best_smin, best_c, best_V_slep, best_W = avg_c2, s_min, float(c_cand), V_sl, W_np

        # Commutator [W_c, A_x] restricted to prolate cluster vs full block Frobenius norm
        comm = best_W @ A_np - A_np @ best_W
        comm_clust = np.linalg.norm(comm @ V_cw, "fro")
        norm_prod = np.linalg.norm(best_W @ V_cw, "fro") * np.linalg.norm(A_np, "fro")
        rel_comm = float(comm_clust / norm_prod)

        cw_cache[x] = (A_np, V_cw, best_c, best_V_slep, r_clust)
        print(
            f"  x={x} (r_clust={r_clust}): c*={best_c:.3f}, avg_cos^2={best_cos2:.5f}, "
            f"sv_min={best_smin:.4f}, rel_comm={rel_comm:.5f}"
        )
        min_fid = 0.99 if x <= 3 else (0.80 if x <= 5 else 0.65)
        check(
            best_cos2 > min_fid and rel_comm < 0.065,
            f"[SPC2] x={x}: Prolate cluster aligns with W_{{c*={best_c:.2f}}} (avg_cos^2={best_cos2:.4f}>{min_fid}, rel_comm={rel_comm:.4f})",
        )

    # [SPC3] Basis Transformation Compression: Fourier Cosine vs Slepian PSWF Tail Coupling
    print("\n--- [SPC3] Tail Cross-Coupling: Fourier Cosine vs Slepian PSWF Basis ---")
    for x in (2, 3, 4, 5):
        A_np, V_cw, best_c, V_slep, r_clust = cw_cache[x]
        eta0 = V_cw[:, 0]
        # Fourier representation of A_x eta0 (exact projection beyond mode M)
        A_eta_cos = A_np @ eta0
        # Slepian PSWF representation: A_slep = V_slep^T A V_slep, eta0_slep = V_slep^T eta0
        A_eta_pswf = V_slep.T @ A_eta_cos
        eta0_pswf = V_slep.T @ eta0

        # Measure residual ||P_{>M} (A_x eta0)||_2 and high-mode amplitude ||P_{>M} eta0||_2
        for M in (10, 20):
            tail_Aeta_cos = float(np.linalg.norm(A_eta_cos[M + 1 :]))
            tail_Aeta_pswf = float(np.linalg.norm(A_eta_pswf[M + 1 :]))
            tail_eta_cos = float(np.linalg.norm(eta0[M + 1 :]))
            tail_eta_pswf = float(np.linalg.norm(eta0_pswf[M + 1 :]))
            ratio_eta = tail_eta_cos / max(tail_eta_pswf, 1e-16)
            if M == 10:
                print(
                    f"  x={x}, M={M:>2}: ||P_{{>M}} eta0|| cos={tail_eta_cos:.3e} vs PSWF={tail_eta_pswf:.3e} "
                    f"(comp={ratio_eta:.2f}x) | ||P_{{>M}} A eta0|| cos={tail_Aeta_cos:.3e} vs PSWF={tail_Aeta_pswf:.3e}"
                )
        # Verify exact unitarity and record the regime crossover: PSWF compresses eta0 for x<=3 (>5x),
        # while prime-shift kinks restore cosine advantage for x>=4 (comp < 1).
        u_err = abs(float(np.linalg.norm(eta0_pswf)) - 1.0)
        comp_M10 = float(np.linalg.norm(eta0[11:]) / max(np.linalg.norm(eta0_pswf[11:]), 1e-16))
        regime_ok = (comp_M10 > 5.0) if x <= 3 else (comp_M10 < 1.0)
        regime_lbl = "PSWF dominates (>5x)" if x <= 3 else "prime-shift kinks invert to cosine (<1x)"
        check(
            u_err < 1e-12 and regime_ok,
            f"[SPC3] x={x}: Unitary PSWF exact (err={u_err:.2e}); {regime_lbl} (comp={comp_M10:.2f}x)",
        )

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
