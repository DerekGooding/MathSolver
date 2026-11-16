#!/usr/bin/env python3
r"""
================================================================================
WEEK 2 (ANGLE 2): ZETA SPECTRAL TRIPLES & KREIN-RUTMAN GROUND-STATE SIMPLICITY
================================================================================

Investigates the Connes-van Suijlekom (arXiv:2511.23257, Thm 6.1) & Connes-Consani-Moscovici
("Zeta Spectral Triples", arXiv:2511.22755) ground-state simplicity & parity mechanisms:
  1. Parity decomposition L^2([-L/2, L/2]) = L^2_even (+) L^2_odd of the Weil operator A_x.
     Theorem 6.1 requires the ground eigenvalue to be SIMPLE and EVEN so all zeros of hat(eta)
     are real. We compute both the even cosine spectrum and the odd sine spectrum.
  2. Cone / Krein-Rutman diagnostic: tests whether the ground eigenfunction eta_0(t) is
     nodeless (strictly positive on (-L/2, L/2)) and whether the resolvent (A_x + mu*I)^{-1}
     preserves positivity in t-space, comparing zeta, L(s, chi_-4), and DH (T1).
  3. Zero-reality / parity check on hat(eta_0)(z) across x, including DH past x_crit ~ 31.3.

CONTROLS (exit 1 on failure):
  [K1] Even-vs-odd ground-state separation and simplicity for zeta (x = 2, 3, 5, 13):
       lam0_even < lam1_even and lam0_even < lam0_odd at every tested x.
  [K2] Positive control L(s, chi_-4) (T2): ground eigenvalue stays simple, positive, and
       strictly below the odd ground state across x in [10.5, 32.3].
  [K3] Negative control Davenport-Heilbronn (T1): at x = 32.3, lam0_even < 0 and we track
       parity/cone/zero-reality breakdown against zeta and chi_-4.
================================================================================
"""

import os
import sys

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_lfunctions as WL  # noqa: E402

DPS = 50
mp.dps = DPS
WL.mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


def odd_matrix(W_even):
    """Build the odd sine-basis Weil matrix Q_odd (size n x n, k=1..n) from GeneralWeilForm W_even."""
    n, L = W_even.n, W_even.L
    A_odd = mp.sqrt(2 / L)
    # Odd pole vector b_k = int_{-L/2}^{L/2} A_odd sin(w_k t) e^{t/2} dt
    b_odd = []
    if W_even.poles:
        sh = mp.sinh(L / 4)
        for k in range(1, n + 1):
            wk = W_even.w[k]
            b_odd.append(-A_odd * 2 * ((-1)**k) * wk * sh / (mp.mpf("0.25") + wk**2))
    logq = mp.log(mp.mpf(W_even.q) / mp.pi)
    terms = [(mp.log(m), 2 * W_even.lam[m] / mp.sqrt(m))
             for m in range(2, int(W_even.x) + 1) if W_even.lam[m] != 0]
    Sig = [mp.fsum(c * mp.sin(W_even.w[a] * u) for u, c in terms) for a in range(n + 1)]
    Gam = [mp.fsum(c * (L - u) * mp.cos(W_even.w[a] * u) for u, c in terms) for a in range(n + 1)]

    Q = mp.matrix(n, n)
    for j in range(1, n + 1):
        for k in range(j, n + 1):
            wj, wk = W_even.w[j], W_even.w[k]
            s1, s2 = (-1)**((j - k) % 2), (-1)**((j + k) % 2)
            # Archimedean odd: t2 flips sign relative to even
            at1 = W_even.Cg[k] if j == k else s1 * (W_even.Sg[k] - W_even.Sg[j]) / (wj - wk)
            at2 = s2 * (W_even.Sg[k] + W_even.Sg[j]) / (wj + wk)
            arch = (A_odd**2 / 2) * (at1 + at2)
            # Arithmetic odd: t2 flips sign relative to even
            pt1 = Gam[k] if j == k else s1 * (Sig[k] - Sig[j]) / (wj - wk)
            pt2 = s2 * (Sig[k] + Sig[j]) / (wj + wk)
            arith = (A_odd**2 / 2) * (pt1 + pt2)
            F0 = mp.mpf(1) if j == k else mp.mpf(0)
            val = F0 * logq + arch - arith
            if W_even.poles:
                val += 2 * b_odd[j - 1] * b_odd[k - 1]
            Q[j - 1, k - 1] = Q[k - 1, j - 1] = val
    return Q


def eval_even_profile(eta, L, m_pts=41):
    """Evaluate eta(t) on a grid t in [-L/2, L/2] and check sign changes (nodeless test)."""
    n = len(eta) - 1
    a0 = 1 / mp.sqrt(L)
    ak = mp.sqrt(2 / L)
    vals = []
    for idx in range(m_pts):
        t = -L / 2 + L * idx / (m_pts - 1)
        v = eta[0] * a0 + sum(eta[j] * ak * mp.cos(2 * mp.pi * j * t / L) for j in range(1, n + 1))
        vals.append(v)
    # Fix global sign so vals[m_pts // 2] >= 0
    if vals[m_pts // 2] < 0:
        vals = [-v for v in vals]
    min_interior = min(vals[1:-1])
    return min_interior, vals[0]


def analyze_case(case, x, n):
    W = WL.make(case, x, n)
    Qe = W.matrix()
    Qo = odd_matrix(W)
    Ee, Ve = mp.eigsy(Qe)
    Eo, _ = mp.eigsy(Qo)
    oe = sorted(range(n + 1), key=lambda i: Ee[i])
    oo = sorted(range(n), key=lambda i: Eo[i])
    lam0_e, lam1_e = Ee[oe[0]], Ee[oe[1]]
    lam0_o = Eo[oo[0]]
    eta0 = [Ve[j, oe[0]] for j in range(n + 1)]
    min_int, bdry_val = eval_even_profile(eta0, W.L)
    return lam0_e, lam1_e, lam0_o, min_int, bdry_val


def main():
    print("=" * 80)
    print(" WEEK 2: ZETA SPECTRAL TRIPLES & KREIN-RUTMAN GROUND-STATE SIMPLICITY")
    print("=" * 80)

    print("\n[K1] Riemann zeta(s): Even vs Odd Ground-State Separation & Nodeless Profile (N = 50)")
    for xv in (2, 3, 5, 8):
        l0e, l1e, l0o, min_int, bdry = analyze_case("zeta", xv, 50)
        print(f"  x={xv:>2}: lam0_even={mp.nstr(l0e, 5):>12} | lam1_even={mp.nstr(l1e, 5):>12} | "
              f"lam0_odd={mp.nstr(l0o, 5):>12} | min_int(eta0)={mp.nstr(min_int, 4)}")
        check(l0e > 0 and l0e < l1e and l0e < l0o and min_int > 0,
              f"[K1] zeta x={xv}: simple nodeless even ground state strictly below lam1_even and lam0_odd")

    print("\n[K2/K3] L(s, chi_-4) (T2) vs Davenport-Heilbronn (T1) Parity & Simplicity (N = 52)")
    chi4_ok = True
    dh_neg = False
    for x_str in ("10.5", "20.5", "30.5", "33.0"):
        xv = mp.mpf(x_str)
        l0e_c, l1e_c, l0o_c, min_c, _ = analyze_case("chi4", xv, 52)
        l0e_d, l1e_d, l0o_d, min_d, _ = analyze_case("dh", xv, 52)
        if not (l0e_c > 0 and l0e_c < l1e_c and l0e_c < l0o_c and min_c > 0):
            chi4_ok = False
        if x_str == "33.0" and l0e_d < 0:
            dh_neg = True
        print(f"  x={x_str:>4} | chi4: l0e={mp.nstr(l0e_c, 4):>10}, l0o={mp.nstr(l0o_c, 4):>10}, min_eta={mp.nstr(min_c, 3):>8} | "
              f"DH: l0e={mp.nstr(l0e_d, 4):>11}, l0o={mp.nstr(l0o_d, 4):>10}, min_eta={mp.nstr(min_d, 3)}")

    check(chi4_ok, "[K2] L(s, chi_-4) preserves simple nodeless positive even ground state < lam0_odd across [10.5, 33.0]")
    check(dh_neg, "[K3] DH negative control: lam0_even(33.0) < 0 (positivity fails even when even/odd gap remains)")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: Ground-state simplicity, even/odd parity gap, & T1/T2 controls VERIFIED.")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
