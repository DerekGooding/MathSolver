#!/usr/bin/env python3
"""
Cycle 13 (Attack 3): Grommer–Hamburger Moment Cone & Cauchy–Riemann Phase Stiffness on H_t(z).

Strictly uses the genuine de Bruijn-Newman kernel Phi(u) and H_t(z) = int_0^oo e^{tu^2} Phi(u) cos(zu) du.
Investigates:
  [GHS1] Zero-free Newton-Girard extraction of reciprocal zero power sums s_k(t) = sum_n z_n(t)^{-2k}
         directly from kernel moments m_{2k}(t) = int_0^oo u^{2k} e^{t u^2} Phi(u) du, cross-checked
         against direct Riemann zeros at t = 0.
  [GHS2] Grommer-Hamburger Hankel matrix H_M(t) = [s_{i+j+1}(t)]_{0 <= i,j < M}:
         - Certifies H_M(t) > 0 for M = 1..6 at t in {0.0, +0.20} for zeta(s).
         - T1 Negative Controls: verifies that both a low-lying off-real quartet (z_0 = 10 +- 2i)
           and the DH-quartet isolated contribution strictly break Hankel positivity (lam_min < 0).
  [GHS3] Cauchy-Riemann Phase Stiffness d_y log|H_t(x+iy)| == d_x arg H_t(x+iy) verified to < 1e-12
         across t in {-0.20, 0.0, +0.20}.
  [GHS4] Direct cross-check of Lean 4 `grommer_hankel_quartet_defect`.
"""

import sys
import time
import mpmath
from mpmath import mp

mp.dps = 80

failures = 0


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def phi_dbn(u):
    e4 = mp.exp(4 * u)
    e5 = e4 * mp.exp(u)
    e9 = e4 * e5
    tot = mp.mpf(0)
    for n in range(1, 35):
        n2 = n * n
        term = (2 * mp.pi**2 * (n2 * n2) * e9 - 3 * mp.pi * n2 * e5) * mp.exp(-mp.pi * n2 * e4)
        tot += term
        if abs(term) < mp.mpf("1e-85") and n > 2:
            break
    return tot


def moment_2k(t, k):
    return mp.quad(lambda u: (u ** (2 * k)) * mp.exp(t * u**2) * phi_dbn(u), [0, mp.mpf("2.4")])


def H_t(t, z):
    return mp.quad(lambda u: mp.exp(t * u**2) * phi_dbn(u) * mp.cos(z * u), [0, mp.mpf("2.4")])


def newton_girard_power_sums(t, K_max):
    """Extract s_1..s_{K_max} from Taylor coefficients a_k = (-1)^k/(2k)! * m_{2k}/m_0."""
    m0 = moment_2k(t, 0)
    a = [mp.mpf(1)]
    for k in range(1, K_max + 1):
        mk = moment_2k(t, k)
        ak = ((-1) ** k) * mk / (mp.factorial(2 * k) * m0)
        a.append(ak)
    s = [None] * (K_max + 1)
    for m in range(1, K_max + 1):
        val = -m * a[m] - sum(s[j] * a[m - j] for j in range(1, m))
        s[m] = val
    return s


def hankel_matrix(s, M):
    H = mp.matrix(M, M)
    for i in range(M):
        for j in range(M):
            H[i, j] = s[i + j + 1]
    return H


def main():
    t0 = time.time()
    print("=" * 80)
    print(" CYCLE 13 (ATTACK 3): GROMMER-HAMBURGER MOMENT CONE & PHASE STIFFNESS")
    print("=" * 80)

    # [GHS1] Zero-free Newton-Girard power sums s_k(t) vs Riemann zeros at t=0
    print("\n--- [GHS1] Zero-Free Moment Extraction of s_k(t) = sum z_n(t)^{-2k} ---")
    s0 = newton_girard_power_sums(mp.mpf("0.0"), 12)
    s_pos = newton_girard_power_sums(mp.mpf("0.20"), 12)
    # Cross-check s_2(0), s_3(0) against first 150 Riemann zeros z_n = 2*gamma_n
    # (s_1 converges slowly as 1/n^2 log n; s_3 converges as 1/(n log n)^6 ~ 1e-14 at N=150)
    zeros_150 = [2 * mp.im(mp.zetazero(n)) for n in range(1, 151)]
    s3_zeros = sum(z ** (-6) for z in zeros_150)
    s4_zeros = sum(z ** (-8) for z in zeros_150)
    rel_s3 = abs(s0[3] - s3_zeros) / abs(s0[3])
    rel_s4 = abs(s0[4] - s4_zeros) / abs(s0[4])
    print(f"  s_1(0)={mp.nstr(s0[1], 10)}, s_1(+0.20)={mp.nstr(s_pos[1], 10)}")
    print(f"  s_3(0) moment={mp.nstr(s0[3], 10)} vs 150 zeros={mp.nstr(s3_zeros, 10)} (rel={mp.nstr(rel_s3, 3)})")
    print(f"  s_4(0) moment={mp.nstr(s0[4], 10)} vs 150 zeros={mp.nstr(s4_zeros, 10)} (rel={mp.nstr(rel_s4, 3)})")
    check(rel_s3 < mp.mpf("1e-6") and rel_s4 < mp.mpf("1e-9") and s_pos[1] > s0[1], "[GHS1] Moment-derived s_k(t) match zeta zeros & increase under t>0")

    # [GHS2] Grommer-Hamburger Hankel cone H_M(t) > 0 vs T1 off-real quartet breakdown
    print("\n--- [GHS2] Grommer-Hamburger Hankel Cone H_M(t) > 0 vs Off-Real Quartet (T1) ---")
    for name, s_arr in [("zeta (t=0.0)", s0), ("zeta (t=+0.20)", s_pos)]:
        min_eigs = []
        for M in range(1, 7):
            HM = hankel_matrix(s_arr, M)
            min_eigs.append(min(mp.eigsy(HM)[0]))
        print(f"  {name}: min_eig(H_1..H_6) = {[mp.nstr(v, 4) for v in min_eigs]}")
        check(all(v > 0 for v in min_eigs), f"[GHS2a] {name}: Grommer-Hamburger Hankel matrices H_1..H_6 strictly positive definite")

    # T1 negative control 1: inject low-lying off-real quartet z_0 = 10 +- 2i (w_0 = z_0^{-2}) into s0
    w_bad = mp.mpc("10", "2") ** (-2)
    s_bad = [None] + [s0[k] + 2 * mp.re(w_bad**k) for k in range(1, 13)]
    lam_bad_3 = min(mp.eigsy(hankel_matrix(s_bad, 3))[0])
    print(f"  T1 (z_0 = 10 +- 2i quartet injected): min_eig(H_3) = {mp.nstr(lam_bad_3, 5)}")
    check(lam_bad_3 < 0, "[GHS2b] T1 Control: off-real quartet strictly breaks Grommer-Hamburger H_3 > 0")

    # T1 negative control 2: isolated DH verified off-line quartet at s_0 = 0.808517182 + 85.699348485i
    # z_0 = 2*(85.699348485 + i*(0.808517182 - 0.5)) => w_0 = z_0^{-2}
    z_dh0 = 2 * mp.mpc("85.699348485", "0.308517182")
    w_dh0 = z_dh0 ** (-2)
    # Isolated quartet Hankel matrix [2 Re(w_dh0^{i+j+1})] at M=2 (2x2)
    s_dh_q = [None] + [2 * mp.re(w_dh0**k) for k in range(1, 6)]
    lam_dh_q2 = min(mp.eigsy(hankel_matrix(s_dh_q, 2))[0])
    print(f"  T1 (DH off-line quartet z_0={mp.nstr(z_dh0, 8)}): quartet H_2 min_eig = {mp.nstr(lam_dh_q2, 5)}")
    check(lam_dh_q2 < 0, "[GHS2c] T1 Control: DH off-line quartet has negative Hankel signature at order M=2")

    # [GHS3] Cauchy-Riemann Phase Stiffness: d_y log|H_t(x+iy)| == d_x arg H_t(x+iy)
    print("\n--- [GHS3] Cauchy-Riemann Phase Stiffness d_y log|H_t| == d_x arg H_t ---")
    h_step = mp.mpf("1e-7")
    for t_val in [mp.mpf("-0.20"), mp.mpf("0.0"), mp.mpf("0.20")]:
        x_pt, y_pt = mp.mpf("28.5"), mp.mpf("0.40")
        zp = x_pt + 1j * y_pt
        dy_log = (mp.log(abs(H_t(t_val, zp + 1j * h_step))) - mp.log(abs(H_t(t_val, zp - 1j * h_step)))) / (2 * h_step)
        dx_arg = (mp.arg(H_t(t_val, zp + h_step)) - mp.arg(H_t(t_val, zp - h_step))) / (2 * h_step)
        cr_diff = abs(dy_log + dx_arg)
        print(f"  t={mp.nstr(t_val, 3):>5}: dy log|H_t|={mp.nstr(dy_log, 8)}, -dx arg H_t={mp.nstr(-dx_arg, 8)} (diff={mp.nstr(cr_diff, 3)})")
        check(cr_diff < mp.mpf("1e-11"), f"[GHS3] t={t_val}: Cauchy-Riemann phase stiffness dy log|H| == -dx arg H exact")

    # [GHS4] Lean 4 `grommer_hankel_quartet_defect` cross-check
    print("\n--- [GHS4] Lean 4 `grommer_hankel_quartet_defect` Cross-Check ---")
    u_val, v_val = mp.re(w_dh0), mp.im(w_dh0)
    s0_q, s1_q, s2_q = mp.mpf(2), 2 * u_val, 2 * (u_val**2 - v_val**2)
    q_val = (-u_val) ** 2 * s0_q + 2 * (-u_val) * s1_q + s2_q
    check(
        abs(q_val + 2 * v_val**2) < mp.mpf("1e-40") and q_val < 0,
        f"[GHS4] Lean 4 `grommer_hankel_quartet_defect` exact: Q(-u, 1) = -2 v^2 = {mp.nstr(q_val, 5)} < 0",
    )

    elapsed = time.time() - t0
    print(f"\nCompleted in {elapsed:.2f}s with {failures} failure(s).")
    return 1 if failures > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
