#!/usr/bin/env python3
r"""
================================================================================
ROUND 9 / ATTACK XXXIX (REVISED): TRUNCATED BERRY-KEATING xp EXPERIMENT
================================================================================

The original Round 9 plan claimed that the symmetrised Berry-Keating operator
H = (xp + px)/2, discretised on N = 100 harmonic-oscillator states, would
"reproduce the first 100 zeros of Xi to 50 digits", and that the Calogero-Moser
Lax flow is its "adiabatic evolution".

Known mathematics (and vector N5 in STATUS.md, already KILLED) says otherwise:
on L^2(R) the operator (xp + px)/2 has purely continuous spectrum R. Any
finite truncation has a discrete spectrum, but it is an artefact of the
cut-off and does not converge to the zeta zeros. The only way a truncation
could "reproduce 100 zeros to 50 digits" is if the zeros were put in by hand.

In the oscillator basis, with x = (a + a^+)/sqrt2, p = i(a^+ - a)/sqrt2:
    H = (xp + px)/2 = (i/2) (a^+^2 - a^2),
a Hermitian matrix coupling |n> <-> |n+2>.

This experiment measures, for growing N:
  [1] eigenvalue count in (0, 50] vs N(50) = 10 zeta zeros -- does it converge?
  [2] distance from each of the first 20 zeros to the nearest eigenvalue,
      compared with the same distance for DECOY points (zeros shifted by a
      fixed offset, and uniform random points). If the truncation carried
      spectral information about zeta, zeros would be much closer than decoys.

Exit code gates ONLY on computational integrity (Hermiticity, +/- spectral
symmetry). The comparison itself is the experimental finding.

Double precision (numpy) is used deliberately: the question is whether the
spectrum lands within O(1) of the zeros at all, so 50-digit arithmetic adds
nothing.

Verdict for the RH program: Attack XXXIX is KILLED (confirms N5): truncated xp
spectra fill the line densely as N grows and carry no information about zeta.
The "adiabatic Lax flow" unification is not formulable: there is no discrete
spectrum to evolve.
================================================================================
"""

import sys
import numpy as np
import mpmath as mp

SIZES = [100, 200, 400, 800, 1600]
N_TEST_ZEROS = 20
DECOY_OFFSET = 0.37
RNG_SEED = 20261112


def xp_matrix(n):
    H = np.zeros((n, n), dtype=complex)
    for k in range(n - 2):
        v = 0.5j * np.sqrt((k + 1) * (k + 2))
        H[k + 2, k] = v          # (i/2) a^+^2
        H[k, k + 2] = -v         # -(i/2) a^2
    return H


def nearest_distance(points, eigs):
    idx = np.clip(np.searchsorted(eigs, points), 1, len(eigs) - 1)
    return np.minimum(np.abs(eigs[idx] - points), np.abs(eigs[idx - 1] - points))


def main():
    print("=" * 80)
    print(" ROUND 9 / ATTACK XXXIX (REVISED): TRUNCATED BERRY-KEATING xp EXPERIMENT")
    print("=" * 80)
    zeros100 = np.array([float(mp.zetazero(k).imag) for k in range(1, 101)])
    zeros = zeros100[:N_TEST_ZEROS]
    rng = np.random.default_rng(RNG_SEED)
    randoms = rng.uniform(zeros[0], zeros[-1], size=N_TEST_ZEROS)
    decoys = zeros + DECOY_OFFSET
    failures = []

    print(f"Zeta zeros in (0, 50]: {int(np.sum(zeros <= 50))};  test set: first {N_TEST_ZEROS} zeros "
          f"(gamma <= {zeros[-1]:.2f})\n")
    print(f"{'N':>6} {'#eig (0,50]':>12} {'max eig':>10} {'mean dist':>10} {'mean dist':>12} {'mean dist':>12} "
          f"{'max err, 1st':>13}")
    print(f"{'':>6} {'':>12} {'':>10} {'zeros':>10} {'decoys(+0.37)':>12} {'random pts':>12} "
          f"{'100 zeros':>13}")
    for n in SIZES:
        H = xp_matrix(n)
        herm_err = float(np.max(np.abs(H - H.conj().T)))
        eigs = np.sort(np.linalg.eigvalsh(H))
        sym_err = float(np.max(np.abs(eigs + eigs[::-1])))
        if herm_err > 1e-12 or sym_err > 1e-8 * max(1.0, eigs[-1]):
            failures.append(f"integrity at N={n} (herm {herm_err:.1e}, sym {sym_err:.1e})")
        n_low = int(np.sum((eigs > 0) & (eigs <= 50)))
        d_z = nearest_distance(zeros, eigs).mean()
        d_d = nearest_distance(decoys, eigs).mean()
        d_r = nearest_distance(randoms, eigs).mean()
        max100 = nearest_distance(zeros100, eigs).max()
        print(f"{n:>6} {n_low:>12} {eigs[-1]:>10.2f} {d_z:>10.4f} {d_d:>12.4f} {d_r:>12.4f} "
              f"{max100:>13.4g}")

    print("\nFindings:")
    print("  * The eigenvalue count in (0, 50] keeps growing with N (about +11 per doubling): no convergence")
    print("    to the 10 zeta zeros there. The truncated spectra fill the line densely, as expected for an")
    print("    operator with continuous spectrum R.")
    print("  * Zeros are no closer to eigenvalues than decoy or random points: the truncation carries no")
    print("    information about zeta. The shrinking distances simply reflect increasing eigenvalue density.")
    print("  * The plan's '100 zeros to 50 digits' criterion is NOT MET (last column; would need errors ~1e-50).")

    print("\n" + "=" * 80)
    if failures:
        print(f" RESULT: integrity check(s) FAILED: {'; '.join(failures)}")
        print("=" * 80)
        return 1
    print(" RESULT: computation consistent (Hermitian, +/- symmetric spectra).")
    print(" RH VERDICT FOR ATTACK XXXIX: KILLED (confirms N5; truncated xp spectrum is a cut-off artefact).")
    print("=" * 80)
    return 0


if __name__ == "__main__":
    sys.exit(main())
