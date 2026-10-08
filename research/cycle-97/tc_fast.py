import numpy as np
from scipy.stats import linregress
from mpmath import mp

def run_fast():
    # Use mpmath just to get the zeros
    mp.dps = 15 # Don't need 50 dps for float64 target
    zeros = [float(mp.zetazero(k).imag) for k in range(1, 2001)]
    
    X = np.array(zeros[:200])
    N_active = 200
    
    # 3 closest pairs in first 50
    gaps = [(i, zeros[i+1] - zeros[i]) for i in range(49)]
    gaps.sort(key=lambda x: x[1])
    closest = gaps[:3]
    print("Pairs:")
    for idx, gap in closest:
        print(f"gamma_{idx+1} & gamma_{idx+2}: gap = {gap:.4f}, 2-body tc = {-gap**2/8:.5f}")
        
    def get_tc(N_tail):
        tail_forces = np.zeros(N_active)
        for j in range(N_active):
            xj = X[j]
            xk = np.array(zeros[N_active:N_tail])
            tail_forces[j] = np.sum(4 * xj / (xj**2 - xk**2))
            
        def F(X_state):
            dX = np.zeros(N_active)
            for j in range(N_active):
                xj = X_state[j]
                diff = xj - X_state
                sum_diff = xj + X_state
                # ignore j=k
                diff[j] = np.inf
                sum_diff[j] = np.inf
                dX[j] = np.sum(2 / diff) + np.sum(2 / sum_diff) + 1/xj + tail_forces[j]
            return dX

        # RK4
        t_vals = []
        history = {idx: [] for idx, _ in closest}
        
        t = 0
        dt = -0.005
        X_curr = X.copy()
        
        for step in range(9):
            t_vals.append(t)
            for idx, _ in closest:
                d = X_curr[idx+1] - X_curr[idx]
                history[idx].append(d**2)
                
            if step < 8:
                k1 = F(X_curr)
                k2 = F(X_curr + 0.5*dt*k1)
                k3 = F(X_curr + 0.5*dt*k2)
                k4 = F(X_curr + dt*k3)
                X_curr = X_curr + (dt/6.0)*(k1 + 2*k2 + 2*k3 + k4)
            t += dt
            
        print(f"--- Extrapolation for N_tail = {N_tail} ---")
        for idx, gap in closest:
            slope, intercept, r_value, p_value, std_err = linregress(t_vals, history[idx])
            tc = -intercept / slope
            print(f"Pair {idx+1}&{idx+2}: tc = {tc:.5f}")
            
    get_tc(400)
    get_tc(2000)

run_fast()
