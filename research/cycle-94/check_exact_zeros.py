import numpy as np
import scipy.linalg
from scipy.integrate import quad, fixed_quad
import math
from scipy.special import legendre
from mpmath import mp

a = 0.5
M = 8
def P_n(n, x):
    return legendre(n)(x/a) * math.sqrt((2*n+1)/(2*a))

A = np.zeros(M)
B = np.zeros(M)
for n in range(M):
    A[n] = quad(lambda x: P_n(n, x) * math.exp(-x/2), -a, a)[0]
    B[n] = quad(lambda x: P_n(n, x) * math.exp(x/2), -a, a)[0]

R = np.zeros((M, M))
L = math.log(2)

def g_nm(n, m, u):
    if u >= 2*a: return 0.0
    val1, _ = fixed_quad(lambda x: P_n(n, x) * P_n(m, x-u), -a+u, a, n=30)
    val2, _ = fixed_quad(lambda x: P_n(m, x) * P_n(n, x-u), -a+u, a, n=30)
    return 0.5 * (val1 + val2)

for n in range(M):
    for m in range(M):
        if n > m:
            R[n, m] = R[m, n]
            continue
        g0 = g_nm(n, m, 0.0)
        def arch_integrand(u):
            if u == 0: return -2.5 * g0
            return g0 * math.exp(-2*u)/u - g_nm(n, m, u) * 2 * math.exp(-u/2)/(1 - math.exp(-2*u))
        val, _ = quad(arch_integrand, 0, 2*a, limit=100)
        val -= g0 * math.log(math.pi)
        if L < 2*a:
            val -= math.sqrt(2) * L * g_nm(n, m, L)
        R[n, m] = val

C = np.vstack((A, B))
U, S, Vh = scipy.linalg.svd(C)
V = Vh[2:].T
R_V = V.T @ R @ V
eigs, evecs = scipy.linalg.eigh(R_V)
min_vec = V @ evecs[:, 0]
print(f"R_a (spatial): {eigs[0]}")

# Compute EXACT sum over first 100 zeros
def fhat_exact(r):
    vre, vim = 0, 0
    for n in range(M):
        r_val, _ = quad(lambda x: P_n(n, x) * math.cos(r*x), -a, a, limit=100)
        i_val, _ = quad(lambda x: P_n(n, x) * math.sin(r*x), -a, a, limit=100)
        vre += min_vec[n] * r_val
        vim += min_vec[n] * i_val
    return vre, -vim

mp.dps = 20
z_sum = 0
for i in range(1, 101):
    gamma = float(mp.zetazero(i).imag)
    vre, vim = fhat_exact(gamma)
    val = vre**2 + vim**2
    z_sum += 2 * val
    
print(f"Sum over first 100 zeros: {z_sum}")
