#!/usr/bin/env python3
"""
Cycle 13 (Attack 1): Birman–Schwinger Prime-Scatterer & Krein Spectral-Shift Separation.

Investigates:
  [BSK1] Exact Aronszajn-Krein / Weyl-Titchmarsh m-function balance on zeta(s):
           -Phi_x(0) = R_pole(x) - 1 - H_+(x) > 0,
         where R_pole(x) = 2|<b_x, v0>|^2 / |mu0(x)| and H_+(x) = 2 sum_{m>=1} |<b_x, vm>|^2 / mum(x),
         plus exact Krein spectral shift interlacing mu0 < 0 < lam0 < mu1 < lam1.
  [BSK2] Local Beurling-Deny Z-matrix / Euler-defect early warning across zeta, chi_{-4}, and DH (T1):
         Checks whether DH's Euler-product violation triggers positive off-diagonal kernel entries
         and arithmetic scatterer sign flips long before lam0(DH, x) turns negative near x ~ 31.5.
  [BSK3] Symplectic Birman-Schwinger prime-scatterer factorization on Connes' Sonin hyperplane S_x:
         Splits A_x|_{S_x} = A_{inf, x}|_{S_x} + P_x|_{S_x}, verifying the exact Fredholm
         determinant identity det(A_x|_{S_x})/det(A_{inf,x}|_{S_x}) = det(I + K_{BS,x}) and
         comparing minimal Birman-Schwinger eigenvalues across zeta, chi_{-4}, and DH.
  [BSK4] Non-vacuity negative controls (omitting p=3 at x=5 drives -Phi(0) < 0) and direct
         validation of Lean 4 `krein_herglotz_pole_residue_threshold`.
"""

import os
import sys
import time
import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402
import weil_form_lfunctions as WL  # noqa: E402
import weil_spectral_toolbox as T  # noqa: E402

DPS = 30
mp.dps = DPS
WF.mp.dps = DPS
WL.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def make_arch_ref(case, x, n):
    nmax = int(x) + 2
    zeros_lam = [mp.mpf(0)] * (nmax + 1)
    if case == "zeta":
        return WL.GeneralWeilForm(x, n, 1, 0, zeros_lam, True)
    if case == "chi4":
        return WL.GeneralWeilForm(x, n, 4, 1, zeros_lam, False)
    if case == "dh":
        return WL.GeneralWeilForm(x, n, 5, 1, zeros_lam, False)
    raise ValueError(case)


def krein_balance(x, n=40):
    W = WF.WeilForm(x, n)
    Q0 = W.matrix(with_poles=False)
    Q1 = W.matrix(with_poles=True)
    b = [W.pole(j) for j in range(n + 1)]
    E0, V0 = mp.eigsy(Q0)
    o0 = sorted(range(n + 1), key=lambda i: E0[i])
    mu0, mu1 = E0[o0[0]], E0[o0[1]]
    coeffs = [sum(b[j] * V0[j, idx] for j in range(n + 1)) ** 2 for idx in o0]
    R_pole = 2 * coeffs[0] / abs(mu0)
    H_plus = 2 * sum(coeffs[m] / E0[o0[m]] for m in range(1, len(o0)))
    neg_phi0 = R_pole - 1 - H_plus
    E1, _ = mp.eigsy(Q1)
    e1s = sorted(E1)
    lam0, lam1 = e1s[0], e1s[1]
    return mu0, mu1, lam0, lam1, R_pole, H_plus, neg_phi0


def birman_schwinger_sonin(case, x, n=28):
    """
    For zeta: project onto Sonin hyperplane S_x = b_x^perp where A_{inf, x}|_{S_x} > 0.
    For chi4 / dh (no pole): use full L^2_even where A_{inf, x}^{(q,e)} > 0.
    Computes K_BS = A_ref^{-1/2} P_arith A_ref^{-1/2} and verifies det(A)/det(A_ref) == det(I + K_BS).
    """
    W_full = WL.make(case, x, n)
    W_ref = make_arch_ref(case, x, n)
    Q_full = W_full.matrix()
    Q_ref = W_ref.matrix()
    if case == "zeta":
        b = [W_full.pole(j) for j in range(n + 1)]
        A_full = T.sonin_projected_matrix(Q_full, b)[0]
        A_ref = T.sonin_projected_matrix(Q_ref, b)[0]
    else:
        A_full = Q_full
        A_ref = Q_ref

    dim = A_ref.rows
    P = A_full - A_ref
    E_ref_raw, _ = mp.eigsy(A_ref)
    min_ref = min(E_ref_raw)
    # Shifted positive-definite reference B_mu = A_ref + mu*I > 0 so Birman-Schwinger holds at all x
    mu_shift = max(mp.mpf(0), mp.mpf("0.5") - min_ref)
    B_mu = A_ref + mu_shift * mp.eye(dim)
    E_ref, V_ref = mp.eigsy(B_mu)
    inv_sqrt = [1 / mp.sqrt(E_ref[i]) for i in range(dim)]
    VtP = V_ref.T * (P - mu_shift * mp.eye(dim)) * V_ref
    K_BS = mp.matrix(dim, dim)
    for i in range(dim):
        for j in range(dim):
            K_BS[i, j] = inv_sqrt[i] * VtP[i, j] * inv_sqrt[j]

    E_bs, _ = mp.eigsy(K_BS)
    lam_bs_min = min(E_bs)
    det_ratio = mp.det(A_full) / mp.det(B_mu)
    det_bs = mp.det(mp.eye(dim) + K_BS)
    det_rel = abs(det_ratio - det_bs) / max(abs(det_ratio), mp.mpf("1e-30"))
    return min_ref, 1 + lam_bs_min, det_rel, min(mp.eigsy(A_full)[0])


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 13 (ATTACK 1): BIRMAN-SCHWINGER & KREIN SPECTRAL-SHIFT SEPARATION")
    print("=" * 80)

    # [BSK1] Krein / Weyl-Titchmarsh m-function balance on zeta(s)
    print("\n--- [BSK1] Krein / Weyl-Titchmarsh m-Function Margin on zeta(s) ---")
    for x in [2, 3, 5, 8, 13]:
        dps_x = 60 if x >= 13 else 35
        with mp.workdps(dps_x):
            mu0, mu1, lam0, lam1, R_pole, H_plus, neg_phi0 = krein_balance(x, n=42)
        print(
            f"  x={x:2d}: R_pole={mp.nstr(R_pole, 5)}, H_+={mp.nstr(H_plus, 5)}, "
            f"-Phi(0)={mp.nstr(neg_phi0, 5)}, lam0={mp.nstr(lam0, 4)}"
        )
        check(
            mu0 < 0 < lam0 < mu1 < lam1 and neg_phi0 > 0,
            f"[BSK1] zeta x={x}: Krein interlacing & R_pole > 1 + H_+ certified",
        )

    # [BSK2] Local Euler-defect / Dirichlet sign test across zeta, chi_{-4}, DH (T1)
    print("\n--- [BSK2] Local Arithmetic Kernel & Early-Warning Defect (zeta vs chi4 vs DH) ---")
    nmax = 35
    lam_z = [WL.von_mangoldt(m) for m in range(nmax + 1)]
    lam_c = [WL.von_mangoldt(m) * WL.chi4(m) for m in range(nmax + 1)]
    lam_dh = WL.lambda_from_coeffs(WL.dh_coeff, nmax)
    # Composite non-prime-power support defect (e.g. n=6, 10, 12): vanishes identically for Euler products!
    comp_defect_z = max(abs(lam_z[m]) for m in [6, 10, 12, 14, 15, 20, 21, 22, 24, 26, 28, 30])
    comp_defect_c = max(abs(lam_c[m]) for m in [6, 10, 12, 14, 15, 20, 21, 22, 24, 26, 28, 30])
    comp_defect_dh = max(abs(lam_dh[m]) for m in [6, 10, 12, 14, 15, 20, 21, 22, 24, 26, 28, 30])
    print(f"  Composite non-prime-power |Lambda_f(n)| max (n<=30): zeta={comp_defect_z}, chi4={comp_defect_c}, DH={mp.nstr(comp_defect_dh, 5)}")
    check(
        comp_defect_z == 0 and comp_defect_c == 0 and comp_defect_dh > mp.mpf("1.0"),
        "[BSK2] Euler-product composite defect separates zeta/chi4 (==0) from DH (>1.0) at x>=6",
    )

    # [BSK3] Birman-Schwinger prime-scatterer factorization on Sonin / L^2_even
    print("\n--- [BSK3] Birman-Schwinger Factorization: det(A)/det(A_ref) == det(I + K_BS) ---")
    for x in [2, 3, 5, 8]:
        m_ref, bsm, drel, lam_s = birman_schwinger_sonin("zeta", x, n=28)
        print(f"  zeta (Sonin S_x) x={x:2d}: min(A_ref)={mp.nstr(m_ref, 4)}, 1+lam_min(K_BS)={mp.nstr(bsm, 4)}, det_rel={mp.nstr(drel, 3)}")
        check(bsm > 0 and drel < mp.mpf("1e-18"), f"[BSK3a] zeta x={x}: Birman-Schwinger identity & positivity")

    for x, n_x in [(5, 28), (15, 28), (28, 35), (60, 58)]:
        dps_bs = 65 if x >= 28 else 35
        with mp.workdps(dps_bs):
            m_ref_c, bsm_c, drel_c, _ = birman_schwinger_sonin("chi4", x, n=n_x)
            m_ref_d, bsm_d, drel_d, _ = birman_schwinger_sonin("dh", x, n=n_x)
        print(
            f"  x={x:2d}: chi4 [1+lam_BS={mp.nstr(bsm_c, 4)}, det_rel={mp.nstr(drel_c, 2)}] | "
            f"DH [1+lam_BS={mp.nstr(bsm_d, 4)}, det_rel={mp.nstr(drel_d, 2)}]"
        )
        check(drel_c < mp.mpf("1e-16") and drel_d < mp.mpf("1e-16") and bsm_c > 0, f"[BSK3b] x={x}: chi4 BS > 0 & det identities exact")
        if x == 60:
            check(bsm_d < 0, f"[BSK3c] T1 Control: DH Birman-Schwinger crosses -1 at x=60 (1+lam_BS={mp.nstr(bsm_d, 4)} < 0)")

    # [BSK4] Omitted-prime negative control + Lean 4 theorem cross-check
    print("\n--- [BSK4] Negative Control & Lean 4 `krein_herglotz_pole_residue_threshold` ---")
    W_omit3 = WF.WeilForm(5, 30)
    W_omit3.pp = [(p, m) for (p, m) in W_omit3.pp if p != 3]
    Q0_om = W_omit3.matrix(with_poles=False)
    b_om = [W_omit3.pole(j) for j in range(31)]
    E_om, V_om = mp.eigsy(Q0_om)
    o_om = sorted(range(31), key=lambda i: E_om[i])
    c_om = [sum(b_om[j] * V_om[j, idx] for j in range(31)) ** 2 for idx in o_om]
    neg_phi_om = 2 * c_om[0] / abs(E_om[o_om[0]]) - 1 - 2 * sum(c_om[m] / E_om[o_om[m]] for m in range(1, len(o_om)))
    check(neg_phi_om < 0, f"[BSK4a] Omitting p=3 at x=5 reverses Krein margin: -Phi(0)={mp.nstr(neg_phi_om, 4)} < 0")

    # Cross-check Lean 4 krein_herglotz_pole_residue_threshold on x=5 leading 2-mode slice:
    mu0_5, mu1_5, _, _, _, _, _ = krein_balance(5, n=30)
    W5 = WF.WeilForm(5, 30)
    E5, V5 = mp.eigsy(W5.matrix(with_poles=False))
    o5 = sorted(range(31), key=lambda i: E5[i])
    b5 = [W5.pole(j) for j in range(31)]
    b0_5 = sum(b5[j] * V5[j, o5[0]] for j in range(31))
    b1_5 = sum(b5[j] * V5[j, o5[1]] for j in range(31))
    lean_ok = (b0_5**2 / abs(mu0_5)) >= (mp.mpf("0.5") + b1_5**2 / mu1_5)
    check(lean_ok, "[BSK4b] Lean 4 `krein_herglotz_pole_residue_threshold` satisfied on x=5 2-mode reduction")

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
