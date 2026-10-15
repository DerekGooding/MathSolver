import mpmath
import numpy as np
mpmath.mp.dps = 15
z = [float(2*mpmath.zetazero(k).imag) for k in range(1, 2000)]
z += [-x for x in z]
z = np.array(z)
pairs = [(33,34), (26,27), (44,45)]
for p1, p2 in pairs:
    z1, z2 = z[p1], z[p2]
    d0 = z2 - z1
    mask = np.ones(len(z), dtype=bool)
    mask[p1] = False
    mask[p2] = False
    zk = z[mask]
    T0 = np.sum(2*(1/(z2-zk) - 1/(z1-zk)))
    tc2 = -d0**2/8
    shift = T0 * d0**3 / 48
    print(f'Pair {p1+1}&{p2+1}: d0={d0:.4f}, tc2={tc2:.4f}, T0={T0:.4f}, shift={shift:.4f}, tc_pred={tc2+shift:.4f}')
