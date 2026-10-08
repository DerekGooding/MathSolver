import mpmath
from mpmath import mp
import numpy as np

# Precision: 50 decimal places as pre-registered
mp.dps = 50

N_active = 200
N_tail = 1000

print("Fetching Riemann zeros...")
# Fetch initial zeros at t=0
zeros = []
for k in range(1, N_tail + 1):
    z = mp.zetazero(k).imag
    zeros.append(z)

X_init = np.array([float(z) for z in zeros[:N_active]]) # Work in float64 for speed if possible? 
# No, we must use mpmath for RK4 to maintain precision.
X_mp = [mp.mpf(z) for z in zeros[:N_active]]

print("Computing static tail forces...")
# Precompute static tail for j in 1..N_active
def compute_tail(j_idx, X_current):
    xj = X_current[j_idx]
    tail_force = mp.mpf(0)
    for k in range(N_active, N_tail):
        xk = mp.mpf(zeros[k])
        # Force from xk and -xk: -2/(xj - xk) - 2/(xj + xk) = -4*xj / (xj^2 - xk^2)
        tail_force += (-mp.mpf(4) * xj) / (xj**2 - xk**2)
    return tail_force

tail_forces = [compute_tail(j, X_mp) for j in range(N_active)]

def F(X):
    dX = [mp.mpf(0)] * N_active
    for j in range(N_active):
        xj = X[j]
        force = mp.mpf(0)
        # Force from -xj
        force += -mp.mpf(1) / xj
        for k in range(N_active):
            if j != k:
                xk = X[k]
                force += -mp.mpf(2) / (xj - xk)
                force += -mp.mpf(2) / (xj + xk)
        force += tail_forces[j]
        dX[j] = force
    return dX

def rk4_step(X, dt):
    k1 = F(X)
    X2 = [X[i] + mp.mpf(0.5)*dt*k1[i] for i in range(N_active)]
    k2 = F(X2)
    X3 = [X[i] + mp.mpf(0.5)*dt*k2[i] for i in range(N_active)]
    k3 = F(X3)
    X4 = [X[i] + dt*k3[i] for i in range(N_active)]
    k4 = F(X4)
    
    X_new = [mp.mpf(0)] * N_active
    for i in range(N_active):
        X_new[i] = X[i] + (dt/mp.mpf(6.0)) * (k1[i] + mp.mpf(2)*k2[i] + mp.mpf(2)*k3[i] + k4[i])
    return X_new

def min_gap(X, limit=50):
    gap = X[1] - X[0]
    for i in range(1, limit - 1):
        g = X[i+1] - X[i]
        if g < gap:
            gap = g
    return gap

print("Starting forward heat flow (t > 0)...")
t = mp.mpf(0)
dt = mp.mpf('0.001')
X_current = list(X_mp)

gap_0 = min_gap(X_current)
print(f"t=0.000, Min Gap (first 50) = {gap_0}")

# We will run forward until gap collapses (which defines the exit time) or up to t=0.1
exit_time = None
for step in range(1, 101):
    X_current = rk4_step(X_current, dt)
    t += dt
    gap = min_gap(X_current)
    if step % 10 == 0:
        print(f"t={float(t):.3f}, Min Gap = {float(gap):.8f}")
    if gap < 0.00000001:
        exit_time = t
        print(f"Collision detected at t = {float(t):.6f}")
        break

if exit_time is None:
    print("No collision detected up to t = 0.1")

print("\nStarting backward heat flow (t < 0)...")
t = mp.mpf(0)
dt = mp.mpf('-0.001')
X_current = list(X_mp)
for step in range(1, 11):
    X_current = rk4_step(X_current, dt)
    t += dt
    gap = min_gap(X_current)
    print(f"t={float(t):.3f}, Min Gap = {float(gap):.8f}")
