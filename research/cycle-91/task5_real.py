import numpy as np
from scipy.linalg import eigh

T = 12.0
delta = 0.25
gamma = 14.13
N = 200
t = np.linspace(0, T, N)
dt = T / N

# Real quadratic form
# a = int f(t) e^{-delta t} (cos(gamma t) + i sin(gamma t))
# b = int f(t) e^{delta t} (cos(gamma t) + i sin(gamma t))
# Re(a * b_bar)
cos_g = np.cos(gamma * t)
sin_g = np.sin(gamma * t)
e_md = np.exp(-delta * t)
e_pd = np.exp(delta * t)

u1 = e_md * cos_g * dt
u2 = e_md * sin_g * dt
v1 = e_pd * cos_g * dt
v2 = e_pd * sin_g * dt

# Re(a * b_bar) = (u1*f)(v1*f) + (u2*f)(v2*f)
# So Q_orbit(f) = 4 * [ (u1^T f)(v1^T f) + (u2^T f)(v2^T f) ]
K_real = 2 * (np.outer(u1, v1) + np.outer(v1, u1) + np.outer(u2, v2) + np.outer(v2, u2)) / dt

vals_real, vecs_real = eigh(K_real)
neg_evals_real = [v for v in vals_real if v < -1e-5]
pos_evals_real = [v for v in vals_real if v > 1e-5]
print(f"Real Orbit form inertia (before restriction): {len(neg_evals_real)} negative, {len(pos_evals_real)} positive")
print(f"Negative eigenvalues: {neg_evals_real}")

# Pole constraints for real f
p1 = np.exp(0.5 * t) * np.sqrt(dt)
p2 = np.exp(-0.5 * t) * np.sqrt(dt)
A = np.column_stack([p1, p2])
Q, R = np.linalg.qr(A)
P = np.eye(N) - Q @ Q.T

K_real_restr = P @ K_real @ P
vals_rr, vecs_rr = eigh(K_real_restr)
neg_evals_rr = [v for v in vals_rr if v < -1e-5]
pos_evals_rr = [v for v in vals_rr if v > 1e-5]
print(f"Real Orbit form inertia (after restriction): {len(neg_evals_rr)} negative, {len(pos_evals_rr)} positive")
print(f"Negative eigenvalues after restriction: {neg_evals_rr}")
