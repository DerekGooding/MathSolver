import numpy as np
from scipy.linalg import eigh

# Parameters
T = 12.0
delta = 0.25
gamma = 14.13 # Just use the first zeta zero height
N = 200 # Discretization size

# Discretize [0, T]
t = np.linspace(0, T, N)
dt = T / N

# The kernel for Re(b a_bar) is K(t,s) = e^{-i gamma (t-s)} cosh(delta(t-s))
# The quadratic form Q_orbit(f) = 4 Re(b a_bar)
K_orbit = 4 * np.exp(-1j * gamma * (t[:, None] - t[None, :])) * np.cosh(delta * (t[:, None] - t[None, :])) * dt

# The total form is just the orbit form, since we are analyzing the inertia of the orbit
# Wait, "Build a finite-section quadratic form for the Weil-type functional ... Insert the synthetic orbit"
# The full quadratic form Q_T[f] = sum_rho Phi(rho)
# Q_T[f] = Q_orbit(f) + Q_trivial(f)
# Q_trivial is the Archimedean and prime stuff.
# BUT we are just testing if restricting annihilates the 2 negative eigenvalues from the ORBIT.
# Let's test just Q_orbit first to see its inertia.
vals_orbit, vecs_orbit = eigh(K_orbit)
neg_evals_orbit = [v for v in vals_orbit if v < -1e-5]
pos_evals_orbit = [v for v in vals_orbit if v > 1e-5]
print(f"Orbit form inertia (before restriction): {len(neg_evals_orbit)} negative, {len(pos_evals_orbit)} positive")
print(f"Negative eigenvalues: {neg_evals_orbit}")

# The exact analytical minimum eigenvalue of Q_orbit is 4 * 1/2 * (T - sinh(delta T)/delta)
exact_min = 2 * (T - np.sinh(delta * T) / delta)
print(f"Analytical exact minimum: {exact_min}")

# Now build the restriction space orthogonal to the poles
# Pole functions: p1(t) = e^{t/2}, p2(t) = e^{-t/2}
p1 = np.exp(0.5 * t)
p2 = np.exp(-0.5 * t)

# We want the subspace orthogonal to p1 and p2.
# We project K_orbit onto the orthogonal complement of span(p1, p2).
# Or we can just find an orthogonal basis for the complement.
# Let P be the projection matrix onto span(p1, p2)^\perp
A = np.column_stack([p1, p2])
Q, R = np.linalg.qr(A)
# Q is N x 2 orthonormal basis for span(p1, p2)
P = np.eye(N) - Q @ Q.T

# Restricted quadratic form: P * K_orbit * P
K_restricted = P @ K_orbit @ P
vals_restricted, vecs_restricted = eigh(K_restricted)

# Because P projects onto a subspace of dimension N-2, there will be at least 2 exact zero eigenvalues from the nullspace of P.
neg_evals_restr = [v for v in vals_restricted if v < -1e-5]
pos_evals_restr = [v for v in vals_restricted if v > 1e-5]
print(f"Orbit form inertia (after restriction to pole complement): {len(neg_evals_restr)} negative, {len(pos_evals_restr)} positive")
print(f"Negative eigenvalues after restriction: {neg_evals_restr}")

