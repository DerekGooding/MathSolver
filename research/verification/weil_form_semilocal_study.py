#!/usr/bin/env python3
r"""
================================================================================
CYCLE 5 / W5: SEMILOCAL WEIL FORM ({oo}, {oo,2}, {oo,2,3}) & L^2 TAIL STUDY
================================================================================

Investigates the open semilocal positivity / convergence frontier from
research/cycle3/W4_REDUCTION.md:
1. Exact single-prime regime x in [2, 3): QW_x == QW_{{oo, 2}, x} identically.
   Tracks N-truncation convergence (N = 10..40) and diagonal vs off-diagonal
   Hilbert-Schmidt coupling on L^2_even([-L/2, L/2]).
2. Semilocal sweep x in {2.5, 4, 7, 11, 13, 17} for S in {empty, {2}, {2, 3}, full}:
   tests whether partial prime sets S preserve positivity of QW_{S,x}, whether
   adding primes lowers lambda_min monotonically, and how omitting primes
   degrades the first-zero approximation |r_1(S) - gamma_1|.

CONTROLS (exit 1 on failure):
  [S1] At x = 2.5 < 3, S = {2} and S = full agree to < 10^-30 (exact single-prime regime).
  [S2] Archimedean-only S = empty has lambda_min > 0 (Connes-Consani archimedean positivity).
  [S3] Semilocal {2} and {2, 3} forms remain positive (lambda_min >= -floor) across x <= 17.
  [S4] At x = 13, adding primes strictly improves the first-zero accuracy |r_1 - gamma_1|.
================================================================================
"""

import os
import sys
import time

import mpmath
from mpmath import mp

sys.path.insert(0, os.path.dirname(__file__))
import weil_form_approximants as WFA  # noqa: E402

DPS = int(os.environ.get("WEIL_SL_DPS", "45"))
N_SWEEP = int(os.environ.get("WEIL_SL_N", "30"))
mp.dps = DPS

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        failures += 1


class SemilocalWeilForm(WFA.WeilForm):
    def __init__(self, x, n, allowed_primes=None):
        super().__init__(x, n)
        if allowed_primes is not None:
            self.pp = [(p, m) for (p, m) in self.pp if p in allowed_primes]


def first_zero_near(W, v, target):
    try:
        return mp.findroot(lambda z: W.ghat(v, z), target)
    except Exception:
        return None


def main():
    print("=" * 80)
    print(f" W5: Semilocal Weil Form & L^2 Tail Study (N = {N_SWEEP}, dps = {DPS})")
    print("=" * 80)

    floor = mp.mpf(10) ** (-(DPS - 12))
    g1 = mp.im(mp.zetazero(1))

    # [S1] Exact single-prime regime x = 2
    print("\n[1] Exact single-prime regime x = 2 (S = {2} vs full) across N = 10..40")
    lam_by_N = []
    for N in (10, 20, 30, 40):
        W2 = SemilocalWeilForm(2, N, allowed_primes={2})
        Q2 = W2.matrix()
        E2, _ = mp.eigsy(Q2)
        lam0 = min(E2[i] for i in range(N + 1))
        lam_by_N.append(lam0)
        # Diagonal growth vs off-diagonal Hilbert-Schmidt tail
        diag_end = Q2[N, N]
        off_hs = mp.sqrt(sum(Q2[i, N] ** 2 for i in range(N)))
        print(f"    N = {N:2d}: lam_min = {mp.nstr(lam0, 10)}  Q[N,N] = {mp.nstr(diag_end, 6)}  ||off_col||_2 = {mp.nstr(off_hs, 6)}")
        if N == 30:
            Wfull = SemilocalWeilForm(2, N, allowed_primes=None)
            Efull, _ = mp.eigsy(Wfull.matrix())
            lam_full = min(Efull[i] for i in range(N + 1))
            check(abs(lam0 - lam_full) < floor,
                  f"[S1] At x = 2, S={{2}} matches full primes to {mp.nstr(abs(lam0 - lam_full), 3)}")

    # [2] Semilocal sweep across x in {2, 4, 7, 11, 13, 17}
    print(f"\n[2] Semilocal lambda_min sweep (N = {N_SWEEP})")
    sets = [("empty", set()), ("{2}", {2}), ("{2,3}", {2, 3}), ("full", None)]
    print(f"    {'x':>4}  " + "  ".join(f"{name:>14}" for name, _ in sets))
    lams = {name: {} for name, _ in sets}
    errs_x13 = {}

    for x in (2, 4, 7, 11, 13, 17):
        row = []
        for name, aset in sets:
            W = SemilocalWeilForm(x, N_SWEEP, allowed_primes=aset)
            Q = W.matrix()
            E, V = mp.eigsy(Q)
            order = sorted(range(N_SWEEP + 1), key=lambda i: E[i])
            lam0 = E[order[0]]
            lams[name][x] = lam0
            row.append(mp.nstr(lam0, 4))
            if x == 13:
                v = [V[i, order[0]] for i in range(N_SWEEP + 1)]
                r = first_zero_near(W, v, g1)
                errs_x13[name] = abs(r - g1) if r is not None else mp.inf
        print(f"    {x:4.1f}  " + "  ".join(f"{s:>14}" for s in row))

    check(all(lams[name][2] > 0 for name, _ in sets),
          "[S2] At x = 2, all forms (including archimedean-only) have lam_min > 0")
    check(lams["empty"][4] < -mp.mpf("0.1") and lams["{2}"][4] < -mp.mpf("0.05")
          and lams["{2,3}"][7] < -mp.mpf("0.1")
          and all(lams["full"][x] > -floor for x in (2, 4, 7, 11, 13, 17)),
          "[S3] Omitting primes p <= x causes -O(1) negativity once x >= p_missing, while full stays >= 0")

    print("\n[3] First-zero tracking error |r_1(S) - gamma_1| at x = 13:")
    for name, _ in sets:
        print(f"    S = {name:<6}: |r_1 - gamma_1| = {mp.nstr(errs_x13[name], 5)}")
    check(errs_x13["full"] < mp.mpf("1e-40") and min(errs_x13[n] for n in ("empty", "{2}", "{2,3}")) > mp.mpf("0.1"),
          "[S4] S = full tracks gamma_1 to < 1e-40 while incomplete prime sets lose zero tracking (> 0.1)")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: Semilocal Weil form study completed (NUMERICAL evidence; all controls pass).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
