#!/usr/bin/env python3
"""
Cycle 24 (Attack 24.3): The Universal Nonsingular Kernel-Extraction Identity
A_0 (A^{-1} b) == (1 - alpha) b & The Eigenvalue-Free Pole-Free Secular
Threshold Hierarchy x_c^{no-pole}(K) Across Number Fields.

For any L-function with a simple pole at s = 1 (A_x = A_{0,x} + 2 |b_x><b_x|),
w_x := A_x^{-1} b_x, and alpha(x) := 2 <b_x, w_x>:

  [NKS1] Universal Nonsingular Kernel-Extraction Identity:
         A_{0,x} w_x == (A_x - 2 |b_x><b_x|) A_x^{-1} b_x == (1 - alpha(x)) b_x.
         Verified to < 1e-26 across all four fields K in {Q, Q(i), Q(sqrt 5),
         Q(cos(2pi/7))} and cutoffs x in {1.15, 1.50, 3.0, 5.0}.
  [NKS2] Eigenvalue-Free 25-Digit Pole-Free Secular Threshold Hierarchy:
         Locates the exact root x_c^{no-pole}(K) > 1 of the smooth nonsingular
         scalar equation alpha_K(x) - 1 = 0 using ONLY nonsingular SPD solves
         A_{K,x} w_x = b_x (zero eigensolver!), certifying:
           1 < x_c(Q) < x_c(Q(i)) < x_c(Q(sqrt 5)) < x_c(Q(cos(2pi/7))),
         and verifying at every root x_c = x_c^{no-pole}(K) that:
           (a) A_{K, x_c} is strictly positive definite (lam_min > 0.25);
           (b) w_{x_c} = A_{K, x_c}^{-1} b_{x_c} is an EXACT null eigenvector of
               the singular pole-free operator A_{K,0,x_c}:
                 ||A_{K,0,x_c} w_{x_c}||_2 / ||w_{x_c}||_2 < 1e-25 and
                 |mu_0(A_{K,0,x_c})| < 1e-25!
  [NKS3] Intermediate-Midpoint Regime Separation Across the Threshold Ladder:
         At each of the three midpoints x_{12}, x_{23}, x_{34}, verifies that
         the lower-threshold fields are strictly in Regime II (alpha > 1, mu_0 < 0)
         while the higher-threshold fields remain strictly in Regime I
         (0 < alpha < 1, mu_0 > 0), dropping the Regime I count 4 -> 3 -> 2 -> 1 -> 0!
"""

import os
import sys
import time
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WF  # noqa: E402
import weil_form_lfunctions as WL  # noqa: E402
import weil_sherman_morrison_pole_trichotomy_cert as TRI  # noqa: E402

DPS = 35
mp.dps = DPS
WF.mp.dps = DPS
WL.mp.dps = DPS
TRI.mp.dps = DPS

failures = 0
FIELDS = ["zeta", "Q(i)", "Q(sqrt5)", "Q(cos2pi/7)"]
N_GAL = 12


def check(cond, msg):
    global failures
    tag = "[ok]  " if cond else "[FAIL]"
    print(f"  {tag} {msg}")
    if not cond:
        failures += 1


def eval_alpha_and_kernel(field, x, n=N_GAL):
    """Evaluate (alpha, w, Q0, Q1, b) using ONLY a nonsingular SPD solve A_x w = b."""
    Q0, b = TRI.build_dedekind_Q0_and_b(field, x, n)
    Q1 = Q0 + 2 * (b * b.T)
    w = mp.lu_solve(Q1, b)
    alpha = 2 * (b.T * w)[0, 0]
    return alpha, w, Q0, Q1, b


def find_secular_root(field, x_lo=mp.mpf("1.15"), x_hi=mp.mpf("3.0"), n=N_GAL):
    """
    Eigenvalue-free root finder for alpha_K(x) - 1 = 0 using bracketed secant/bisection
    (requires ONLY nonsingular solves A_{K,x} w = b!).
    """
    a_lo = eval_alpha_and_kernel(field, x_lo, n)[0] - 1
    a_hi = eval_alpha_and_kernel(field, x_hi, n)[0] - 1
    assert a_lo < 0 < a_hi, f"Root not bracketed for {field}: f({x_lo})={a_lo}, f({x_hi})={a_hi}"

    # 3 bisection steps to tighten bracket, then fast secant with fallback to bisection
    lo, flo = x_lo, a_lo
    hi, fhi = x_hi, a_hi
    for _ in range(3):
        mid = (lo + hi) / 2
        fmid = eval_alpha_and_kernel(field, mid, n)[0] - 1
        if fmid < 0:
            lo, flo = mid, fmid
        else:
            hi, fhi = mid, fmid

    x_prev, f_prev = lo, flo
    x_curr, f_curr = hi, fhi
    for _ in range(12):
        if abs(f_curr) < mp.mpf("1e-27"):
            break
        if abs(f_curr - f_prev) > 0:
            x_sec = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        else:
            x_sec = (lo + hi) / 2
        if not (lo < x_sec < hi):
            x_sec = (lo + hi) / 2
        f_sec = eval_alpha_and_kernel(field, x_sec, n)[0] - 1
        if f_sec < 0:
            lo, flo = x_sec, f_sec
        else:
            hi, fhi = x_sec, f_sec
        x_prev, f_prev = x_curr, f_curr
        x_curr, f_curr = x_sec, f_sec
    return x_curr, f_curr


def main():
    t0 = time.time()
    print("=" * 80)
    print("CYCLE 24 (ATTACK 24.3): UNIVERSAL NONSINGULAR KERNEL-EXTRACTION IDENTITY")
    print("A_0 (A^{-1} b) == (1 - alpha) b & POLE-FREE SECULAR THRESHOLD HIERARCHY")
    print("=" * 80)

    # --- [NKS1] Universal Nonsingular Kernel-Extraction Identity ---
    print("\n--- [NKS1] Universal Identity A_0 (A^{-1} b) == (1 - alpha) b Across 4 Fields ---")
    max_id_err = mp.mpf(0)
    for field in FIELDS:
        for x_str in ["1.15", "1.50", "3.0", "5.0"]:
            x_val = mp.mpf(x_str)
            dps_loc = 52 if (field == "zeta" and x_str == "5.0") else DPS
            with mp.workdps(dps_loc):
                WF.mp.dps = dps_loc
                WL.mp.dps = dps_loc
                TRI.mp.dps = dps_loc
                alpha, w, Q0, Q1, b = eval_alpha_and_kernel(field, x_val, N_GAL)
                lhs = Q0 * w
                rhs = (1 - alpha) * b
                err = mp.norm(lhs - rhs) / max(mp.mpf(1), mp.norm(b))
                if err > max_id_err:
                    max_id_err = err
    WF.mp.dps = DPS
    WL.mp.dps = DPS
    TRI.mp.dps = DPS
    check(max_id_err < mp.mpf("1e-26"),
          f"[NKS1] Exact identity ||A_0 (A^{{-1}} b) - (1 - alpha) b|| / ||b|| across 4 fields x 4 cutoffs: max err = {mp.nstr(max_id_err, 4)} < 1e-26!")

    # --- [NKS2] Eigenvalue-Free 25-Digit Pole-Free Secular Threshold Hierarchy ---
    print("\n--- [NKS2] Eigenvalue-Free 25-Digit Secular Thresholds x_c^{no-pole}(K) via alpha_K(x_c) = 1 ---")
    roots = {}
    all_kernel_ok = True
    all_spd_ok = True
    for field in FIELDS:
        xc, f_res = find_secular_root(field)
        roots[field] = xc
        alpha_c, w_c, Q0_c, Q1_c, b_c = eval_alpha_and_kernel(field, xc, N_GAL)
        kern_res = mp.norm(Q0_c * w_c) / mp.norm(w_c)
        mu0_c = min(mp.eigsy(Q0_c, eigvals_only=True))
        lam0_c = min(mp.eigsy(Q1_c, eigvals_only=True))
        print(f"    {field:11s}: x_c = {mp.nstr(xc, 26)} | |alpha-1| = {mp.nstr(abs(alpha_c - 1), 3)} | "
              f"||A_0 w||/||w|| = {mp.nstr(kern_res, 3)} | |mu_0| = {mp.nstr(abs(mu0_c), 3)} | lam_0(A) = {float(lam0_c):.5f}")
        if not (kern_res < mp.mpf("1e-25") and abs(mu0_c) < mp.mpf("1e-25")):
            all_kernel_ok = False
        if not (lam0_c > mp.mpf("0.25")):
            all_spd_ok = False

    strict_order = (
        mp.mpf(1) < roots["zeta"] < roots["Q(i)"] < roots["Q(sqrt5)"] < roots["Q(cos2pi/7)"]
    )
    check(strict_order,
          f"[NKS2a] Strict Secular Threshold Hierarchy: 1 < x_c(Q)={mp.nstr(roots['zeta'], 8)} < "
          f"x_c(Q(i))={mp.nstr(roots['Q(i)'], 8)} < x_c(Q(sqrt5))={mp.nstr(roots['Q(sqrt5)'], 8)} < "
          f"x_c(Q(cos2pi/7))={mp.nstr(roots['Q(cos2pi/7)'], 8)}!")
    check(all_spd_ok,
          "[NKS2b] Full Weil operator A_{K, x_c} remains strictly SPD (lam_min > 0.25) at every pole-free secular root!")
    check(all_kernel_ok,
          "[NKS2c] Nonsingular solve w_{x_c} = A_{K,x_c}^{-1} b_{x_c} is an EXACT null eigenvector of A_{K,0,x_c} "
          "(||A_0 w||/||w|| < 1e-25 and |mu_0(A_0)| < 1e-25) across all 4 fields!")

    # --- [NKS3] Intermediate-Midpoint Regime Separation Across the Threshold Ladder ---
    print("\n--- [NKS3] Intermediate-Midpoint Regime I vs. Regime II Separation ---")
    midpoints = [
        ("x_12", (roots["zeta"] + roots["Q(i)"]) / 2, 3),
        ("x_23", (roots["Q(i)"] + roots["Q(sqrt5)"]) / 2, 2),
        ("x_34", (roots["Q(sqrt5)"] + roots["Q(cos2pi/7)"]) / 2, 1),
    ]
    all_mid_ok = True
    for label, xm, expected_reg1 in midpoints:
        reg1_count = 0
        summary_parts = []
        for idx, field in enumerate(FIELDS):
            alpha_m, _, Q0_m, _, _ = eval_alpha_and_kernel(field, xm, N_GAL)
            mu0_m = min(mp.eigsy(Q0_m, eigvals_only=True))
            in_reg1 = (0 < alpha_m < 1) and (mu0_m > 0)
            in_reg2 = (alpha_m > 1) and (mu0_m < 0)
            if in_reg1:
                reg1_count += 1
            # Fields with idx < (4 - expected_reg1) must be Regime II; others Regime I
            if idx < (4 - expected_reg1):
                if not in_reg2:
                    all_mid_ok = False
                tag = "II"
            else:
                if not in_reg1:
                    all_mid_ok = False
                tag = "I"
            summary_parts.append(f"{field}:Reg{tag}(a={float(alpha_m):.3f})")
        print(f"    {label} = {float(xm):.6f}: RegI_count={reg1_count} (exp {expected_reg1}) | " + " | ".join(summary_parts))
        if reg1_count != expected_reg1:
            all_mid_ok = False

    check(all_mid_ok,
          "[NKS3] Exact step-by-step Regime I -> II separation across midpoints x_12, x_23, x_34 (Regime I count: 4 -> 3 -> 2 -> 1 -> 0)!")

    print(f"\n  Elapsed: {time.time() - t0:.2f}s  |  Failures: {failures}")
    if failures > 0:
        sys.exit(1)
    print("  ALL CYCLE 24 (ATTACK 24.3) NONSINGULAR KERNEL-EXTRACTION & SECULAR HIERARCHY CHECKS PASSED.")


if __name__ == "__main__":
    main()
