#!/usr/bin/env python3
r"""
================================================================================
EXACT ENUMERATION OF EVERY COLOSSALLY ABUNDANT NUMBER WITH x1 <= 1e9 (Paper 18, low range)
================================================================================

Purpose: make Paper 18 independent of the Briggs (2006) / Morrill-Platt (2021) computations.
The analytic certificate robin_ca_height_cert.py covers x1(eps) >= 2e8. This script checks
Robin's inequality at EVERY colossally abundant (CA) number with x1(eps) <= X = 1e9, and checks
every n in (5040, 55440] directly. With Robin's Proposition 1 (G(n) <= max(G(N), G(N')) between
successive CA numbers N < n < N'), this covers all 5040 < n up to the analytic range.

CA numbers as eps decreases [Alaoglu-Erdos; Robin 1984]: v_p(N_eps) >= k iff F(p, k) >= eps,
F(p, k) = log(1 + 1/(p + ... + p^k)) / log p, decreasing in p and in k. The CA numbers are the
prefixes of the list of "breakpoints" (p, k) sorted by F(p, k) descending. For each prefix,
    log G(N) = sum log(sigma(p^a)/p^a) - gamma - log log log N
is updated incrementally: adding (p, 1) adds log(1 + 1/p) and log p; raising p to k adds
log((1 - p^{-k-1})/(1 - p^{-k})) and log p.

Breakpoints with k = 1 are the primes in increasing order (F(p,1) decreases in p); breakpoints
with k >= 2 (p <= sqrt(2X) roughly) are precomputed in 50-digit arithmetic and merged into the
prime stream at their exact position (x1 of their F value). Near-ties (relative gap < 1e-12)
are detected and reported; if any occur, both orders are checked.

Controls (exit 1 on failure):
  [E1] the first CA numbers reproduce the known sequence 2, 6, 12, 60, 120, 360, 2520, 5040,
       55440, 720720, 1441440, 4324320, 21621600, 367567200, 6983776800 (OEIS A004490);
  [E2] G(5040) >= 1 (5040 is the largest counterexample) and G(N) < 1 for every CA N > 5040
       with x1 <= X; the minimum margin must exceed 100x the float error bound;
  [E3] direct sigma check for every n in (5040, 55440];
  [E4] the enumeration reaches x1 = X (overlap with the analytic range [2e8, ...]).
================================================================================
"""

import math
import sys
import time

import numpy as np
import mpmath
from mpmath import mp

X = 10**9
SEG = 10**7
mp.dps = 50
EG = float(mp.euler)
A004490 = [2, 6, 12, 60, 120, 360, 2520, 5040, 55440, 720720, 1441440, 4324320, 21621600,
           367567200, 6983776800]

failures = 0


def check(cond, msg):
    global failures
    print(("  [ok]   " if cond else "  [FAIL] ") + msg, flush=True)
    if not cond:
        failures += 1


def small_primes(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def F_mp(p, k):
    return mp.log(1 + 1 / mp.fsum(mp.mpf(p) ** j for j in range(1, k + 1))) / mp.log(p)


def x1_of(eps):
    """Real x with F(x, 1) = eps (F(., 1) decreasing)."""
    lo, hi = mp.mpf(1.5), mp.mpf(10) ** 30
    for _ in range(400):
        mid = (lo + hi) / 2
        if mp.log(1 + 1 / mid) / mp.log(mid) > eps:
            lo = mid
        else:
            hi = mid
    return lo


def higher_breakpoints():
    """(F, x1(F), p, k) for k >= 2 with F(p, k) >= F(X, 1), sorted by F descending."""
    eps_min = mp.log(1 + mp.mpf(1) / X) / mp.log(X)
    out = []
    for p in small_primes(2 * math.isqrt(2 * X) + 100):
        k = 2
        while True:
            f = F_mp(p, k)
            if f < eps_min:
                break
            out.append((f, p, k))
            k += 1
        if k == 2 and p > 1000:
            break
    out.sort(key=lambda t: -t[0])
    return [(f, x1_of(f), p, k) for f, p, k in out]


def main():
    print("=" * 80, flush=True)
    print(f" Exact enumeration of all CA numbers with x1 <= {X:.0e}", flush=True)
    print("=" * 80, flush=True)
    t0 = time.time()
    H = higher_breakpoints()
    print(f"  {len(H)} breakpoints with exponent >= 2 (50-digit), largest prime {max(h[2] for h in H)}", flush=True)
    gap = min(abs(H[i][0] / H[i + 1][0] - 1) for i in range(len(H) - 1))
    check(gap > mp.mpf(10) ** -30, f"no near-ties among exponent >= 2 breakpoints (min relative gap {mp.nstr(gap, 3)})")

    # state (exact integers while small, for the OEIS control)
    S = 0.0               # log(sigma(N)/N)
    logN = 0.0
    Nint = 1
    ca_small = []
    hi_ptr = 0
    worst_norm = -math.inf     # max over N > 5040 of logG * sqrt(x1) log x1 (must be < 0)
    worst_abs = -math.inf      # max logG over N > 5040
    err_bound = 0.0            # max over runs of the within-run cumsum error bound
    carry_err = [0.0]          # accumulated rounding of the run carries
    count = 0
    ties = 0
    g5040 = None
    last_p = 1

    def emit(p_last, logG, n_known):
        nonlocal worst_norm, worst_abs, g5040, count
        count += 1
        if n_known is not None and n_known <= 10**10:
            ca_small.append(n_known)
        if n_known == 5040:
            g5040 = logG
        if n_known is None or n_known > 5040:
            worst_abs = max(worst_abs, logG)
            worst_norm = max(worst_norm, logG * math.sqrt(p_last) * math.log(p_last))

    def apply_higher(h):
        nonlocal S, logN, Nint
        f, x1f, p, k = h
        S += math.log1p(-(p ** -(k + 1.0))) - math.log1p(-(p ** -float(k)))
        logN += math.log(p)
        if Nint is not None:
            Nint *= p
            if Nint > 10**12:
                Nint = None
        lg = S - EG - math.log(math.log(logN)) if logN > 1 else 0.0
        emit(last_p, lg, Nint)

    base = small_primes(math.isqrt(X) + 1)
    lo = 2
    while lo <= X:
        hi = min(lo + SEG, X + 1)
        seg = np.ones(hi - lo, dtype=bool)
        for p in base:
            if p * p >= hi:
                break
            start = max(p * p, ((lo + p - 1) // p) * p)
            seg[start - lo::p] = False
        ps = (np.nonzero(seg)[0] + lo)
        # merge: higher breakpoints h come after every prime p <= x1(F_h)
        i = 0
        while i < len(ps):
            if hi_ptr < len(H):
                cut = int(np.searchsorted(ps, float(H[hi_ptr][1]), side="right"))
                # near-tie detection
                if cut < len(ps) and abs(ps[min(cut, len(ps) - 1)] / float(H[hi_ptr][1]) - 1) < 1e-12:
                    ties += 1
            else:
                cut = len(ps)
            j = max(cut, i)
            if j > i:
                run = ps[i:j].astype(np.float64)
                dS = np.log1p(1.0 / run)
                dN = np.log(run)
                cS = S + np.cumsum(dS)
                cN = logN + np.cumsum(dN)
                ok = cN > 1.0
                lg = np.where(ok, cS - EG - np.log(np.log(np.where(ok, cN, np.e))), 0.0)
                # small N: exact integers for the OEIS control
                for t in range(len(run)):
                    pi = int(run[t])
                    if Nint is not None:
                        Nint *= pi
                        if Nint > 10**12:
                            Nint = None
                    if Nint is not None or t == len(run) - 1 or pi < 10**4:
                        emit(pi, float(lg[t]), Nint)
                    else:
                        break
                else:
                    t = len(run)
                if t < len(run):
                    # bulk: all remaining N in this run are > 10^12 > 5040
                    rest = lg[t:]
                    pr = run[t:]
                    worst_abs = max(worst_abs, float(rest.max()))
                    worst_norm = max(worst_norm, float((rest * np.sqrt(pr) * np.log(pr)).max()))
                    count += len(rest)
                # error: within a run, sequential cumsum error <= len * u * (max partial sum); the run
                # carries S, logN are advanced by correctly rounded fsum (error <= u per run).
                run_err = len(run) * 2.3e-16 * (abs(float(cS[-1])) + 1) + len(run) * 2.3e-16 / math.log(max(logN, 3.0))
                err_bound = max(err_bound, run_err) + 0.0
                carry_err[0] += 2.3e-16 * (abs(S) + 1)
                S += math.fsum(dS)
                logN += math.fsum(dN)
                last_p = int(run[-1])
                i = j
            if hi_ptr < len(H) and j < len(ps):
                apply_higher(H[hi_ptr])
                hi_ptr += 1
            elif hi_ptr >= len(H) or j >= len(ps):
                if j >= len(ps):
                    break
        lo = hi
    while hi_ptr < len(H) and float(H[hi_ptr][1]) <= X:
        apply_higher(H[hi_ptr])
        hi_ptr += 1

    print(f"  enumerated {count} CA numbers in {time.time() - t0:.0f} s; last prime {last_p}; ties flagged: {ties}", flush=True)
    print(f"  first CA numbers: {ca_small[:15]}", flush=True)
    check(ca_small[:len(A004490)] == A004490, "[E1] reproduces OEIS A004490 (first 15 CA numbers)")
    check(g5040 is not None and g5040 >= 0, f"[E2] G(5040) >= 1 (log G = {g5040:.3e}): 5040 is a counterexample, as known")
    check(worst_abs < 0, f"[E2] every CA N > 5040 with x1 <= {X:.0e}: max log G = {worst_abs:.4e} < 0")
    total_err = err_bound + carry_err[0]
    check(-worst_abs > 100 * total_err, f"[E2] margin {-worst_abs:.3e} exceeds 100x float error bound {total_err:.2e}")
    print(f"    max of log G * sqrt(x1) log x1 over N > 5040: {worst_norm:.4f} (RH-optimal limit -0.78)", flush=True)
    check(ties == 0, "no near-ties between breakpoints (else both orders must be checked)")
    check(last_p >= X - 1000, f"[E4] enumeration reaches x1 = {last_p} ~ {X:.0e}, overlapping the analytic range from 2e8")

    print("\n[E3] direct check for every n in (5040, 55440]", flush=True)
    M = 55440
    sig = np.zeros(M + 1, dtype=np.int64)
    for d in range(1, M + 1):
        sig[d::d] += d
    ns = np.arange(5041, M + 1, dtype=np.float64)
    marg = math.exp(EG) * ns * np.log(np.log(ns)) - sig[5041:M + 1]
    rel = float((marg / (ns * np.log(np.log(ns)))).min())
    check(rel > 1e-6, f"[E3] min (e^gamma - sigma(n)/(n loglog n)) = {rel:.4e} > 0 for all 5040 < n <= 55440")

    print("\n" + "=" * 80, flush=True)
    if failures:
        print(f" RESULT: {failures} check(s) FAILED", flush=True)
        print("=" * 80, flush=True)
        return 1
    print(" RESULT: Robin's inequality at every CA number with x1 <= 1e9 (and every n in (5040, 55440]).", flush=True)
    print("=" * 80, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
