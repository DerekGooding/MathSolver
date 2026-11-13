#!/usr/bin/env python3
r"""
================================================================================
PAPER 18, COROLLARY: LAGARIAS AND KANEKO-LAGARIAS INEQUALITIES TO THE SAME HEIGHT
================================================================================

Lagarias (2002): RH  <=>  sigma(n) <= H_n + exp(H_n) log(H_n) for all n >= 1.
Kaneko-Lagarias form (as stated in Assani-Chester-Paschal, Integers 26 (2026) #A86):
RH  <=>  sigma(n) < exp(H_n) log(H_n) for all n > 60.

Pointwise implication (elementary): H_n - log n decreases to gamma, so H_n > log n + gamma and
exp(H_n) > e^gamma n; and log H_n > log(log n + gamma) > log log n for n >= 2. Hence for n >= 3
    exp(H_n) log H_n > e^gamma n log log n,
so Robin's inequality at n implies Kaneko-Lagarias (and Lagarias) at n. With Paper 18,
Theorem 1, both hold for every 5040 < n <= 10^(1.151e22); this script checks the remaining small n.

Checks (exit 1 on failure):
  [K1] Kaneko-Lagarias sigma(n) < exp(H_n) log H_n for 60 < n <= 5040 (direct; exact sigma, H_n to 30 digits);
  [K2] Lagarias sigma(n) <= H_n + exp(H_n) log H_n for 1 <= n <= 5040 (direct);
  [K3] the implication's two ingredients, H_n > log n + gamma and log H_n > log log n, at every
       n <= 1e6 (sanity check of the analytic step; a failure would mean an error in the argument).
================================================================================
"""

import math
import sys

from mpmath import mp

mp.dps = 30
failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg, flush=True)
    if not cond:
        failures += 1


def main():
    print("=" * 80)
    print(" Paper 18 corollary: Lagarias and Kaneko-Lagarias inequalities")
    print("=" * 80)
    M = 5040
    sig = [0] * (M + 1)
    for d in range(1, M + 1):
        for m in range(d, M + 1, d):
            sig[m] += d
    H = mp.mpf(0)
    worst_kl, worst_lag = mp.inf, mp.inf
    for n in range(1, M + 1):
        H += mp.mpf(1) / n
        rhs = mp.exp(H) * mp.log(H) if H > 1 else mp.mpf(0)
        if n > 60:
            worst_kl = min(worst_kl, (rhs - sig[n]) / rhs)
        worst_lag = min(worst_lag, (H + rhs - sig[n]) / (H + rhs))
    check(worst_kl > 0, f"[K1] Kaneko-Lagarias for 60 < n <= 5040 (min relative margin {mp.nstr(worst_kl, 4)})")
    check(worst_lag >= 0, f"[K2] Lagarias for 1 <= n <= 5040 (min relative margin {mp.nstr(worst_lag, 4)})")

    g = float(mp.euler)
    Hf = 0.0
    bad1 = bad2 = 0
    for n in range(1, 10**6 + 1):
        Hf += 1.0 / n
        if not Hf - math.log(n) - g > 0:
            bad1 += 1
        if n >= 3 and not math.log(Hf) > math.log(math.log(n)):
            bad2 += 1
    check(bad1 == 0 and bad2 == 0, "[K3] H_n > log n + gamma and log H_n > log log n for every n <= 1e6")

    print("\n  => With Theorem 1, Lagarias' and the Kaneko-Lagarias inequality hold for every n <= 10^(1.151e22)")
    print("     (Kaneko-Lagarias for n > 60).")
    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED")
        print("=" * 80)
        return 1
    print(" RESULT: small-n range checked; corollary follows from Theorem 1 (PROVED-INFORMAL).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
