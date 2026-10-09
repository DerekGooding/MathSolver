import mpmath
from mpmath import mp
import numpy as np

mp.dps = 50

# We need the zeros in standard z = 2*gamma coordinates
def get_zeros(max_N):
    zeros = []
    for k in range(1, max_N + 1):
        zeros.append(float(2 * mp.zetazero(k).imag))
    return zeros

z = get_zeros(2000)

pairs = [(33, 34), (26, 27), (44, 45)] # 0-indexed indices for gamma_34&35, gamma_27&28, gamma_45&46

for p1, p2 in pairs:
    z1 = z[p1]
    z2 = z[p2]
    d0 = z2 - z1
    
    T0 = 0.0
    for k in range(2000):
        if k != p1 and k != p2:
            zk = z[k]
            T0 += 2 * (1.0 / (z2 - zk) - 1.0 / (z1 - zk))
            
    # Include the negative roots!
    # z_{-k} = -z_k
    for k in range(2000):
        zk = -z[k]
        T0 += 2 * (1.0 / (z2 - zk) - 1.0 / (z1 - zk))
        
    t_c_2body = - d0**2 / 8.0
    shift = T0 * (d0**3) / 48.0
    t_c_predicted = t_c_2body + shift
    
    print(f"Pair {p1+1}&{p2+1}:")
    print(f"  d0 = {d0:.5f}")
    print(f"  T0 (tidal accel) = {T0:.5f}")
    print(f"  2-body t_c = {t_c_2body:.5f}")
    print(f"  predicted shift = {shift:.5f}")
    print(f"  predicted many-body t_c = {t_c_predicted:.5f}")
