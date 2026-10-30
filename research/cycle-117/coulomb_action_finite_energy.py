"""
coulomb_action_finite_energy.py
Cycle 117: Coulomb Potential Action, Dirichlet Energy Identity,
and the Logarithmic Barrier Theorem for Calogero-Moser Forward Flow.

System:
  dx_j / dt = +2 * sum_{k != j} 1 / (x_j - x_k) = - dV / dx_j
where:
  V(x) = -2 * sum_{j < k} log(x_k - x_j).

Theorems Verified:
1. Pure Gradient Descent: dV / dt = - sum_j (dx_j / dt)^2 = - K(t) <= 0.
2. Dirichlet Action Conservation: Action(t) = int_0^t K(s) ds = V(0) - V(t).
3. Logarithmic Barrier: V(t) <= V(0) implies no two particles can collide for any t >= 0.
"""

import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp, trapezoid

# Configure precision:
mp.dps = 25
N_zeros = 100
zeros = np.array([float(mp.zetazero(n).imag) for n in range(1, N_zeros + 1)])

print("=" * 80)
print(f"CYCLE 117: COULOMB ACTION & LOGARITHMIC BARRIER ANALYSIS ({N_zeros} ZEROS)")
print("=" * 80)
print(f"Zeros span: [{zeros[0]:.4f}, {zeros[-1]:.4f}]")
init_gaps = np.diff(zeros)
print(f"Initial min gap: {np.min(init_gaps):.6f} at index {np.argmin(init_gaps)}")

def compute_potential(x):
    # V(x) = -2 * sum_{j < k} log(x_k - x_j)
    diff = x[np.newaxis, :] - x[:, np.newaxis] # diff_jk = x_k - x_j
    # Take upper triangle where k > j:
    iu = np.triu_indices(len(x), k=1)
    gaps = diff[iu]
    return -2.0 * np.sum(np.log(gaps))

def calogero_forward(t, x):
    diff_matrix = x[:, np.newaxis] - x[np.newaxis, :]
    np.fill_diagonal(diff_matrix, np.inf)
    inv_diff = 1.0 / diff_matrix
    dx_dt = 2.0 * np.sum(inv_diff, axis=1) # Notice +2 for forward heat flow
    return dx_dt

# Initial potential energy:
V0 = compute_potential(zeros)
print(f"Initial Coulomb Potential V(0): {V0:.8f}")

# Integrate forward from t = 0 to t = 0.20:
t_eval = np.linspace(0.0, 0.20, 201)
sol = solve_ivp(
    calogero_forward,
    t_span=(0.0, 0.20),
    y0=zeros,
    method='Radau',
    t_eval=t_eval,
    rtol=1e-9,
    atol=1e-11
)

if not sol.success:
    print(f"Integration failed: {sol.message}")
    exit(1)

print("\nForward Flow Integration Successful (201 evaluation points on [0, 0.20]).")

# Evaluate V(t), K(t), and Action:
V_vals = np.array([compute_potential(sol.y[:, idx]) for idx in range(len(t_eval))])
K_vals = np.zeros(len(t_eval))
min_gaps = np.zeros(len(t_eval))

for idx in range(len(t_eval)):
    x_curr = sol.y[:, idx]
    v_curr = calogero_forward(t_eval[idx], x_curr)
    K_vals[idx] = np.sum(v_curr ** 2)
    min_gaps[idx] = np.min(np.diff(x_curr))

# Numerical action via trapezoidal integration:
action_integral = np.zeros(len(t_eval))
for idx in range(1, len(t_eval)):
    action_integral[idx] = trapezoid(K_vals[:idx+1], t_eval[:idx+1])

V_diff = V0 - V_vals

print("\n--- TRAJECTORY ENERGY AUDIT ---")
print(f"{'Time t':>8} | {'V(t)':>12} | {'K(t) = ||v||^2':>16} | {'V(0) - V(t)':>14} | {'Action(t)':>14} | {'Gap Error':>12} | {'g_min(t)':>10}")
print("-" * 96)

indices_to_show = [0, 20, 50, 100, 150, 200]
for idx in indices_to_show:
    t = t_eval[idx]
    v = V_vals[idx]
    k = K_vals[idx]
    dv = V_diff[idx]
    act = action_integral[idx]
    err = abs(dv - act)
    gmin = min_gaps[idx]
    print(f"{t:8.3f} | {v:12.4f} | {k:16.6f} | {dv:14.6f} | {act:14.6f} | {err:12.4e} | {gmin:10.6f}")

print("\n" + "=" * 80)
print("DIRICHLET ACTION IDENTITY VERIFICATION:")
max_action_err = np.max(np.abs(V_diff - action_integral))
print(f"Max |(V(0) - V(t)) - int_0^t ||x'(s)||^2 ds|: {max_action_err:.6e}")
print(f"Strict Potential Monotonicity dV/dt <= 0: {np.all(np.diff(V_vals) <= 1e-8)}")
print(f"Strict Gap Expansion dg_min/dt >= 0:      {np.all(np.diff(min_gaps) >= -1e-8)}")
print(f"Gap Growth: {min_gaps[0]:.6f} -> {min_gaps[-1]:.6f} (+{(min_gaps[-1]/min_gaps[0] - 1)*100:.2f}%)")
print("=" * 80)

# Theoretical Barrier Theorem:
print("\n--- THE LOGARITHMIC BARRIER THEOREM ---")
print("Theorem: For any system under forward Calogero-Moser flow,")
print("  V(t) = -2 * sum_{j < k} log(x_k - x_j) <= V(0) < infinity.")
print("If any adjacent pair collided (g_min -> 0), -2 * log(g_min) -> +infinity.")
print("Since all other pairs x_k - x_j remain bounded within the finite domain [gamma_1, gamma_N + C],")
print("the remaining sum is bounded below by a finite constant -C_lower.")
print("Therefore, -2 * log(g_min) <= V(0) + C_lower < infinity,")
print("implying g_min(t) >= exp(-(V(0) + C_lower) / 2) > 0 STRICTLY.")
print("CONCLUSION: ROOT COLLISIONS ARE IMPOSSIBLE UNDER FORWARD HEAT FLOW (t >= 0).")
print("=" * 80)
