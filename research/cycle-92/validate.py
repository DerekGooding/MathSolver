"""Regression test against the only independently computed Cycle 91 numbers (Task 3, f = 1 on width 12):
   pole 3211.45017795929, log-pi -13.7367586301928, arch (r-domain quad) -42.1483237022976,
   prime 3155.50434770423, RHS 0.0607479225741372, zero side (2900 zeros) 0.0571..0.0576."""
import math, mpmath as mp
from weil_form import weil_matrix_float, weil_matrix_mp

Qf, Rf, A, B, w, T = weil_matrix_float(6.0, 1)
print("float64 : Q =", Qf[0, 0], " pole =", 2 * A[0] * B[0])
Qm, Rm, A, B, w, T = weil_matrix_mp(6, 1, dps=30)
print("mpmath  : Q =", Qm[0, 0], " pole =", 2 * A[0] * B[0])
arch_u = T[0] + 12 * mp.log(mp.pi) + mp.mpf("3155.50434770423")
print("u-domain arch =", arch_u, " vs r-domain -42.1483237022976")
print("target RHS 0.0607479225741372")
