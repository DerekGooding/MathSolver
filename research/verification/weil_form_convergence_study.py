#!/usr/bin/env python3
r"""
================================================================================
CYCLE 3 / W2: CONVERGENCE DATA FOR THE ZETA WEIL-FORM APPROXIMANTS (NUMERICAL EVIDENCE)
================================================================================

Connes (arXiv:2602.04022, Letter and Sec. 6.6) states that RH would follow (Hurwitz) if the
minimal eigenvectors eta_x of QW_x converge so that eta^_x -> c * Xi uniformly on compacta as
x -> oo. This script measures, for x on a grid of prime cut-offs, quantities bearing on that
statement. Hypotheses fixed BEFORE looking at the data:

  (C-a) consistency: QW(eta) = eps(x) and, if RH, sum_gamma |eta^(gamma)|^2 = eps, so
        2 |eta^_x(gamma_k)|^2 <= eps(x) for every k.  (Not new; a check of the implementation
        and of the near-radical picture.)
  (C-b) convergence: D_x := sup_{z in K} | (eta^_x(z)/Xi(z)) / (eta^_x(0)/Xi(0)) - 1 | on the compact
        K = [0, 12] (below the first zero) U {iy: y in [0, 0.45]} decreases with x.
  (C-c) decay law: log eps(x) is close to linear in x (Connes reports exponential decay in x = lambda^2).

Precision: eps(x) ~ 1e-59 at x = 13, decaying ~exponentially in x, so dps is set to
5.3 x + 30 to keep eps above the noise floor (log10 eps ~ -5.2 x); N = 40 L. Grid kept small (x <= 23) for runtime.
Checks (exit 1 on failure): (C-a) holds at every x and k <= 5; eps(x) > noise floor at every x
(otherwise the eigenvector is not resolved and the run is invalid); D_x is reported, and (C-b)
is recorded as SUPPORTED / NOT SUPPORTED (it is the open question, so it is not a pass/fail gate).
================================================================================
"""

import os
import sys
import time

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as W1  # noqa: E402

XS = [int(v) for v in os.environ.get("WEIL_XS", "7,11,13,17,19").split(",")]  # add 23 via WEIL_XS (dps 152, slow)

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg, flush=True)
    if not cond:
        failures += 1


def Xi(z):
    s = mp.mpf(1) / 2 + 1j * z
    return s * (s - 1) / 2 * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def main():
    print("=" * 80, flush=True)
    print(" W2: zeta Weil-form approximants, convergence data", flush=True)
    print("=" * 80, flush=True)
    rows = []
    for x in XS:
        mp.dps = int(5.3 * x + 30)
        L = mp.log(x)
        n = max(40, int(40 * L))
        t0 = time.time()
        W = W1.WeilForm(x, n)
        Q = W.matrix()
        E, V = mp.eigsy(Q)
        order = sorted(range(n + 1), key=lambda i: E[i])
        eps, e2 = E[order[0]], E[order[1]]
        v = [V[i, order[0]] for i in range(n + 1)]
        floor = mp.mpf(10) ** (-(mp.dps - 15))
        print(f"\n  x = {x} (L = {mp.nstr(L, 4)}, N = {n}, dps = {mp.dps}, {time.time() - t0:.0f} s): "
              f"eps = {mp.nstr(eps, 5)}, lambda_2 = {mp.nstr(e2, 5)}", flush=True)
        check(eps > 1000 * floor, f"x = {x}: eps resolved above noise floor {mp.nstr(floor, 2)}")
        errs = []
        for k in range(1, 6):
            gk = mp.im(mp.zetazero(k))
            val = W.ghat(v, gk)
            r = mp.findroot(lambda z: W.ghat(v, z), gk)
            errs.append(abs(r - gk))
            check(2 * val**2 <= eps * (1 + mp.mpf("1e-6")) + floor,
                  f"x = {x}, k = {k}: (C-a) 2|eta^(gamma_k)|^2 = {mp.nstr(2 * val**2, 4)} <= eps")
        c0 = W.ghat(v, 0) / Xi(0)
        pts = [mp.mpf(t) / 4 for t in range(0, 49)] + [1j * mp.mpf(y) / 20 for y in range(1, 10)]
        D = max(abs(W.ghat(v, z) / Xi(z) / c0 - 1) for z in pts)
        print(f"    zero errors k=1..5: " + ", ".join(mp.nstr(e, 3) for e in errs), flush=True)
        print(f"    (C-b) D_x = sup_K |ratio - 1| = {mp.nstr(D, 4)}", flush=True)
        rows.append((x, eps, errs[0], D))

    print("\n[Summary]  x | log10 eps | log10 err_1 | D_x", flush=True)
    for x, eps, e1, D in rows:
        print(f"    {x:3d} | {mp.nstr(mp.log10(eps), 5):>8} | {mp.nstr(mp.log10(e1), 5):>8} | {mp.nstr(D, 4)}", flush=True)
    Ds = [r[3] for r in rows]
    supported = all(Ds[i + 1] < Ds[i] for i in range(len(Ds) - 1))
    print(f"  (C-b) monotone decrease of D_x on this grid: {'SUPPORTED' if supported else 'NOT SUPPORTED'}", flush=True)
    sl = [(mp.log(rows[i + 1][1]) - mp.log(rows[i][1])) / (rows[i + 1][0] - rows[i][0]) for i in range(len(rows) - 1)]
    print("  (C-c) slopes d log eps / dx: " + ", ".join(mp.nstr(s, 4) for s in sl), flush=True)

    print("\n" + "=" * 80, flush=True)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED", flush=True)
        print("=" * 80, flush=True)
        return 1
    print(" RESULT: convergence data recorded (NUMERICAL EVIDENCE only).", flush=True)
    print("=" * 80, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
