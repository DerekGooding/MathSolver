#!/usr/bin/env python3
r"""
================================================================================
ROUND 9 / ATTACK XXXVIII (REVISED): GUE SPACING DIAGNOSTIC FOR ZETA ZEROS
================================================================================

The original Round 9 plan proposed to "exclude off-line zeros as too improbable"
via GUE statistics, with a pass criterion of "< 1% deviation from GUE" for the
first 1000 zeros. Two problems:

  * Statistics cannot prove RH. The zeros are a fixed deterministic sequence;
    a single off-line pair 1/2 +/- delta + i*gamma has the SAME ordinate gamma
    twice, i.e. it inserts one spacing of 0 among N spacings. Its effect on any
    spacing statistic is O(1/N), far below natural fluctuation.
  * For N = 1000 the natural (sampling) fluctuation of the spacing CDF is a few
    percent, so "< 1%" is not met by GUE itself at this sample size.

This script reports what the data actually show:
  [1] nearest-neighbour spacing CDF of the first N unfolded zeros vs the exact
      sine-kernel (GUE, N -> infinity) spacing CDF, computed as a Fredholm
      determinant (Bornemann's quadrature method);
  [2] the natural fluctuation of the same statistics for Haar-random unitary
      (CUE) matrices of the same size -- the honest null distribution;
  [3] the effect of inserting a hypothetical off-line pair (a duplicated
      ordinate) on those statistics.

Exit code gates ONLY on computational integrity (zero counting consistent with
Riemann-von Mangoldt, unit mean spacing, GUE reference sanity). The GUE
comparison itself is a DIAGNOSTIC: it has no RH pass/fail outcome.

Verdict for the RH program: Attack XXXVIII is KILLED as a proof strategy
(statistical evidence cannot exclude an individual zero); retained as an
empirical diagnostic.

Usage: python gue_spacing_diagnostic.py [N_ZEROS]   (default 1000)
================================================================================
"""

import sys
import numpy as np
import mpmath as mp
from scipy.stats import unitary_group

mp.mp.dps = 20
RNG_SEED = 20261112
CUE_SAMPLES = 40


# ---------- GUE (sine-kernel) spacing distribution via Fredholm determinant ----------
_GL_X, _GL_W = np.polynomial.legendre.leggauss(60)


def gap_probability(s):
    """E(0; s) = det(I - K_sine) on [0, s] (Bornemann 2010)."""
    if s <= 0:
        return 1.0
    x = 0.5 * s * (_GL_X + 1.0)
    w = 0.5 * s * _GL_W
    d = x[:, None] - x[None, :]
    K = np.sinc(d)                         # numpy sinc(x) = sin(pi x)/(pi x)
    sw = np.sqrt(w)
    return float(np.linalg.det(np.eye(len(x)) - sw[:, None] * K * sw[None, :]))


def gue_spacing_cdf(s, eps=1e-4):
    """F(s) = 1 + dE/ds (spacing density p = E'')."""
    return 1.0 + (gap_probability(s + eps) - gap_probability(max(s - eps, 0.0))) / (2 * eps if s > eps else s + eps)


def gue_spacing_variance():
    """E[s^2] = 2 int_0^inf E(0;s) ds  =>  Var = E[s^2] - 1."""
    grid = np.linspace(0.0, 6.0, 601)
    vals = np.array([gap_probability(s) for s in grid])
    return 2.0 * np.trapezoid(vals, grid) - 1.0


# ---------- statistics ----------
def ks_distance(spacings, grid, F_ref):
    s_sorted = np.sort(spacings)
    F_emp = np.searchsorted(s_sorted, grid, side="right") / len(s_sorted)
    return float(np.max(np.abs(F_emp - F_ref))), F_emp


def impurity_energy(F_emp, F_ref, grid):
    """Plan's 'spectral impurity energy': int |F_emp - F_GUE|^2 ds."""
    return float(np.trapezoid((F_emp - F_ref) ** 2, grid))


def zeta_unfolded(n_zeros):
    gammas = [mp.zetazero(k).imag for k in range(1, n_zeros + 1)]
    unfolded = np.array([float(mp.siegeltheta(g) / mp.pi + 1) for g in gammas])
    return gammas, unfolded


def cue_spacings(n, rng):
    U = unitary_group.rvs(n, random_state=rng)
    theta = np.sort(np.angle(np.linalg.eigvals(U)) % (2 * np.pi))
    x = theta * n / (2 * np.pi)
    return np.diff(np.concatenate([x, [x[0] + n]]))   # include wrap-around spacing


def main():
    n_zeros = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    print("=" * 80)
    print(" ROUND 9 / ATTACK XXXVIII (REVISED): GUE SPACING DIAGNOSTIC")
    print("=" * 80)
    failures = []

    # GUE reference
    grid = np.linspace(0.0, 4.0, 401)
    F_ref = np.array([gue_spacing_cdf(s) for s in grid])
    var_gue = gue_spacing_variance()
    print(f"GUE reference: F(4) = {F_ref[-1]:.10f}, spacing variance = {var_gue:.6f} (literature ~0.1800)")
    if not (abs(F_ref[-1] - 1.0) < 1e-6 and abs(var_gue - 0.1800) < 2e-3):
        failures.append("GUE reference sanity")

    # Zeta zeros
    print(f"\nComputing first {n_zeros} zeta zeros (mpmath, {mp.mp.dps} digits)...")
    gammas, x = zeta_unfolded(n_zeros)
    count_dev = np.max(np.abs(x - (np.arange(1, n_zeros + 1) - 0.5)))
    spacings = np.diff(x)
    mean_sp = float(np.mean(spacings))
    print(f"  gamma_1 = {mp.nstr(gammas[0], 12)}, gamma_N = {mp.nstr(gammas[-1], 12)}")
    print(f"  max |N_smooth(gamma_n) - (n - 1/2)| = {count_dev:.4f}  (= max|S(gamma_n)|; must be < 1.5)")
    print(f"  mean unfolded spacing = {mean_sp:.6f}  (must be within 1% of 1)")
    if count_dev >= 1.5:
        failures.append("zero counting consistency")
    if abs(mean_sp - 1.0) > 0.01:
        failures.append("unit mean spacing")

    D_zeta, F_zeta = ks_distance(spacings, grid, F_ref)
    E_zeta = impurity_energy(F_zeta, F_ref, grid)
    var_zeta = float(np.var(spacings))

    # Null distribution from CUE of matching size
    rng = np.random.default_rng(RNG_SEED)
    D_null, E_null = [], []
    for _ in range(CUE_SAMPLES):
        sp = cue_spacings(n_zeros, rng)
        d, F = ks_distance(sp, grid, F_ref)
        D_null.append(d)
        E_null.append(impurity_energy(F, F_ref, grid))
    D_null, E_null = np.array(D_null), np.array(E_null)

    print("\n[1]-[2] Zeta spacings vs exact GUE, against CUE null of the same size")
    print(f"  KS distance sup|F_emp - F_GUE|   zeta = {D_zeta:.4f}   CUE median = {np.median(D_null):.4f}, "
          f"95th pct = {np.quantile(D_null, 0.95):.4f}")
    print(f"  impurity energy int|dF|^2 ds     zeta = {E_zeta:.3e}  CUE median = {np.median(E_null):.3e}, "
          f"95th pct = {np.quantile(E_null, 0.95):.3e}")
    print(f"  spacing variance                 zeta = {var_zeta:.4f}   GUE = {var_gue:.4f}  "
          f"(low-height zeta zeros are known to be more rigid: Bogomolny-Keating corrections)")
    met = D_zeta < 0.01
    print(f"  Original plan criterion 'deviation < 1%': {'MET' if met else 'NOT MET'} "
          f"(KS = {100 * D_zeta:.2f}%; CUE itself typically gives {100 * np.median(D_null):.2f}% at this N)")

    print("\n[3] Hypothetical off-line pair: duplicate ordinate gamma_{N/2} (one extra spacing of 0)")
    k = n_zeros // 2
    x_imp = np.sort(np.concatenate([x, [x[k]]]))
    sp_imp = np.diff(x_imp)
    D_imp, F_imp = ks_distance(sp_imp, grid, F_ref)
    E_imp = impurity_energy(F_imp, F_ref, grid)
    print(f"  KS distance: {D_zeta:.4f} -> {D_imp:.4f}  (change {D_imp - D_zeta:+.4f}; 1/N = {1 / n_zeros:.4f})")
    print(f"  impurity energy: {E_zeta:.3e} -> {E_imp:.3e}")
    threshold = np.quantile(E_null, 0.95)
    spread = float(np.std(E_null))
    print(f"  A '5% GUE rejection' threshold (CUE 95th pct = {threshold:.3e}) "
          f"{'ALREADY REJECTS the true zeros' if E_zeta > threshold else 'does not reject the true zeros'} "
          f"(finite-height deviation), so it cannot single out an impurity.")
    print(f"  Impurity-induced change |dE| = {abs(E_imp - E_zeta):.3e} vs CUE sample spread {spread:.3e} "
          f"({abs(E_imp - E_zeta) / spread:.2f} sigma): an off-line pair is statistically invisible.")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: integrity check(s) FAILED: {', '.join(failures)}")
        print("=" * 80)
        return 1
    print(" RESULT: computation consistent. GUE comparison reported as a diagnostic only.")
    print(" RH VERDICT FOR ATTACK XXXVIII: KILLED as a proof strategy (statistics cannot exclude a zero).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
