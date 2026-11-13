#!/usr/bin/env python3
r"""
================================================================================
CYCLE 4 / ITEM 10: WHY IS THE APPROXIMANT ERROR LINEAR IN eps?  (diagnostic; hypothesis REFUTED)
================================================================================

Observation (cycle 3, weil_form_convergence_study.py): the first approximant zero has error
~ 10^3.7 * eps(x), linear in the smallest eigenvalue eps, whereas QW(eta) = eps alone only gives
|eta^(gamma_k)| <= sqrt(eps/2) (under RH).

Identity (exact for the truncated problem; two-line proof, see research/cycle3/RATE_LEMMA.md).
With eta the unit minimal eigenvector on the even trigonometric space E_N and g in E_N:
    2 sum_{gamma > 0} eta^(gamma) g^(gamma) = eps <eta, g>,                            (I)
and with g_k in E_N interpolating g^_k(gamma_j) = delta_jk (j <= K):
    eta^(gamma_k) = (eps/2) <eta, g_k>  -  sum_{j > K} eta^(gamma_j) g^_k(gamma_j).     (II)

Hypothesis fixed BEFORE running: the main term (eps/2)<eta, g_k> dominates for small k, which
would explain the linear law. Test: compare the exactly computable main term with the exactly
computable eta^(gamma_k). No zero sum is needed for this comparison.

Outcome on the first run (2026-11-13): main term ~ 1e-94, eta^(gamma_1) ~ 1e-57. The hypothesis
is REFUTED: eta^(gamma_k) is carried entirely by the high-zero remainder in (II). That run's
numerical check of (I)/(II) by truncated zero sums was VACUOUS: the partial sums over 250 zeros
have tails ~ 1e-32, far above the quantities, and that check has been removed.

Checks (exit 1 on failure): computational integrity only. eps reproduces weil_form_approximants'
value 3.7209e-59 and eta^(gamma_1) is consistent with the published approximant error 2.602e-55.
The hypothesis outcome is printed, not gated (it is a recorded negative result, NEGATIVE_RESULTS #18).
================================================================================
"""

import os
import sys
import time

from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as W1  # noqa: E402

DPS = int(os.environ.get("WEIL_DPS", "110"))
N = int(os.environ.get("WEIL_N", "100"))
K = int(os.environ.get("WEIL_K_INTERP", "40"))
mp.dps = DPS
failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg, flush=True)
    if not cond:
        failures += 1


def basis_hat(W, j, z):
    v = [mp.mpf(0)] * (W.n + 1)
    v[j] = mp.mpf(1)
    return W.ghat(v, z)


def main():
    print("=" * 80, flush=True)
    print(f" Rate diagnostic for the Weil-form approximants (x = 13, N = {N}, dps = {DPS})", flush=True)
    print("=" * 80, flush=True)
    t0 = time.time()
    W = W1.WeilForm(13, N)
    Q = W.matrix()
    E, V = mp.eigsy(Q)
    i0 = min(range(N + 1), key=lambda i: E[i])
    eps = E[i0]
    eta = [V[i, i0] for i in range(N + 1)]
    gam = [mp.im(mp.zetazero(j)) for j in range(1, K + 1)]
    print(f"  eps = {mp.nstr(eps, 6)}  ({time.time() - t0:.0f} s)", flush=True)
    check(abs(eps / mp.mpf("3.72089974166712e-59") - 1) < 1e-6, "[integrity] eps reproduces weil_form_approximants (x = 13, N = 100)")
    r1 = mp.findroot(lambda z: W.ghat(eta, z), gam[0])
    check(abs(abs(r1 - gam[0]) / mp.mpf("2.60179e-55") - 1) < 1e-3, "[integrity] first approximant error reproduces Connes' 2.60179e-55")

    A = mp.matrix(K, N + 1)
    for r in range(K):
        for j in range(N + 1):
            A[r, j] = basis_hat(W, j, gam[r])
    AAt = A * A.T
    ratios = []
    print(f"\n  hypothesis test: main term (eps/2)<eta, g_k> vs eta^(gamma_k) (both exact; g_k interpolates at {K} zeros)", flush=True)
    for k in (1, 2, 3):
        e = mp.matrix(K, 1)
        e[k - 1] = 1
        y = mp.lu_solve(AAt, e)
        gk = A.T * y
        main = eps / 2 * mp.fsum(eta[i] * gk[i] for i in range(N + 1))
        val = W.ghat(eta, gam[k - 1])
        ratios.append(abs(main / val))
        print(f"    k = {k}: eta^(gamma_k) = {mp.nstr(val, 5)}   main term = {mp.nstr(main, 5)}   |main/eta^| = {mp.nstr(ratios[-1], 3)}", flush=True)
    verdict = "SUPPORTED" if min(ratios) > mp.mpf("0.1") else "REFUTED"
    print(f"\n  pre-registered hypothesis (main term explains the linear law): {verdict}", flush=True)
    print("  => eta^(gamma_k) is carried by the high-zero remainder of (II); the linear-in-eps law stays unexplained.", flush=True)

    print("\n" + "=" * 80, flush=True)
    if failures:
        print(f" RESULT: {failures} integrity check(s) FAILED", flush=True)
        print("=" * 80, flush=True)
        return 1
    print(f" RESULT: diagnostic ran correctly; hypothesis {verdict} (recorded in NEGATIVE_RESULTS #18).", flush=True)
    print("=" * 80, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
