"""(1) bisection for the support width at which the DH Weil form first acquires a negative eigenvalue
   (2) 30-digit mpmath cross-check of the zeta minimum eigenvalue at width 4, M = 32."""
import math, sys
import numpy as np, mpmath as mp
from scipy.linalg import eigh
from weil_form import weil_matrix_float, weil_matrix_mp
from sweep import dh_coeffs

def dh_min(width, h=0.02):
    M = max(64, int(width / h))
    Q, *_ , w, _ = weil_matrix_float(width / 2, M, kind="L", coeffs=dh_coeffs(int(math.exp(width)) + 2), q=5.0, kappa=1)
    return eigh(Q / w, eigvals_only=True)[0]

lo, hi = 4.0, 6.0
for _ in range(12):
    mid = (lo + hi) / 2
    m = dh_min(mid)
    print(f"DH width {mid:.5f}: minQ = {m:.3e}"); sys.stdout.flush()
    if m < 0: hi = mid
    else: lo = mid
print(f"DH first negative between widths {lo:.5f} and {hi:.5f} (grid h=0.02)")
for h in [0.04, 0.01]:
    print(f"  grid check h={h}: minQ({hi:.4f}) = {dh_min(hi, h):.3e}, minQ({lo:.4f}) = {dh_min(lo, h):.3e}")

Qm, Rm, A, B, w, T = weil_matrix_mp(2, 32, dps=30)
ev = mp.eigsy(Qm / w, eigvals_only=True)
print("mpmath 30-digit min eig (zeta, width 4, M=32):", min(ev))
Qf, *_ , wf, _ = weil_matrix_float(2.0, 32)
print("float64           min eig (zeta, width 4, M=32):", eigh(Qf / wf, eigvals_only=True)[0])
