import mpmath
from mpmath import mp
import numpy as np
from scipy.stats import linregress

mp.dps = 50

# Track the closest pairs in the first 50 zeros
N_active = 200

def get_zeros(max_N):
    print(f"Fetching {max_N} zeros...")
    zeros = []
    for k in range(1, max_N + 1):
        zeros.append(mp.mpf(mp.zetazero(k).imag))
    return zeros

zeros_all = get_zeros(2000)

def find_closest_pairs(zeros, count=3, limit=50):
    gaps = [(i, float(zeros[i+1] - zeros[i])) for i in range(limit - 1)]
    gaps.sort(key=lambda x: x[1])
    return gaps[:count]

closest_pairs = find_closest_pairs(zeros_all, count=3, limit=50)
print("\nClosest pairs in first 50 zeros:")
for idx, gap in closest_pairs:
    print(f"gamma_{idx+1} & gamma_{idx+2} (gap = {gap:.4f}, 2-body t_c = {-gap**2 / 8:.5f})")

def run_simulation(N_tail):
    print(f"\n--- Running ODE with N_tail = {N_tail} ---")
    X = [z for z in zeros_all[:N_active]]
    
    # Precompute static tail
    tail_forces = []
    for j in range(N_active):
        xj = X[j]
        f = mp.mpf(0)
        for k in range(N_active, N_tail):
            xk = zeros_all[k]
            # +2/(xj-xk) + 2/(xj+xk) = 4*xj / (xj^2 - xk^2)
            f += (mp.mpf(4) * xj) / (xj**2 - xk**2)
        tail_forces.append(f)
        
    def F(X_state):
        dX = [mp.mpf(0)] * N_active
        for j in range(N_active):
            xj = X_state[j]
            force = mp.mpf(0)
            # contribution from -xj: 2/(xj - (-xj)) = 1/xj
            force += mp.mpf(1) / xj
            for k in range(N_active):
                if j != k:
                    xk = X_state[k]
                    force += mp.mpf(2) / (xj - xk)
                    force += mp.mpf(2) / (xj + xk)
            force += tail_forces[j]
            dX[j] = force
        return dX

    def rk4_step(X_state, dt):
        k1 = F(X_state)
        X2 = [X_state[i] + mp.mpf(0.5)*dt*k1[i] for i in range(N_active)]
        k2 = F(X2)
        X3 = [X_state[i] + mp.mpf(0.5)*dt*k2[i] for i in range(N_active)]
        k3 = F(X3)
        X4 = [X_state[i] + dt*k3[i] for i in range(N_active)]
        k4 = F(X4)
        
        X_new = [mp.mpf(0)] * N_active
        for i in range(N_active):
            X_new[i] = X_state[i] + (dt/mp.mpf(6.0)) * (k1[i] + mp.mpf(2)*k2[i] + mp.mpf(2)*k3[i] + k4[i])
        return X_new

    # We will step backward in time dt = -0.005 up to t = -0.04
    t = mp.mpf(0)
    dt = mp.mpf('-0.005')
    
    # Track d^2(t) for the chosen pairs
    history = {idx: [] for idx, _ in closest_pairs}
    t_vals = []
    
    X_curr = list(X)
    for step in range(9): # t=0 to -0.040
        t_vals.append(float(t))
        for idx, _ in closest_pairs:
            d = float(X_curr[idx+1] - X_curr[idx])
            history[idx].append(d**2)
            
        if step < 8:
            X_curr = rk4_step(X_curr, dt)
            t += dt

    # Extrapolate t_c
    for idx, gap in closest_pairs:
        d2 = history[idx]
        slope, intercept, r_value, p_value, std_err = linregress(t_vals, d2)
        t_c_extrap = -intercept / slope
        two_body = -gap**2 / 8
        print(f"Pair {idx+1}&{idx+2} (gap {gap:.4f}): 2-body t_c = {two_body:.5f} | Extrapolated t_c = {t_c_extrap:.5f}")

run_simulation(400)
run_simulation(2000)
