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
print(f"Min eigenvalue (R_a): {eigs[0]}")

# Check pole term
A_vec = np.dot(A, min_vec)
B_vec = np.dot(B, min_vec)
print(f"Pole A = {A_vec}, B = {B_vec}")

# Check Fourier transform
def fhat(r):
    val = 0
    for n in range(M):
        v, _ = quad(lambda x: P_n(n, x) * math.cos(r*x), -a, a)
        # Note: if P_n is odd, cos integrates to 0. We need complex fhat!
        # wait! min_vec might be a mix of even and odd!
        # fhat(r) = int f(x) e^{-irx} dx = int f(x) (cos(rx) - i sin(rx)) dx
        val += min_vec[n] * v
    return val

def fhat_c(r):
    v_re = 0
    v_im = 0
    for n in range(M):
        vre, _ = quad(lambda x: P_n(n, x) * math.cos(r*x), -a, a)
        vim, _ = quad(lambda x: P_n(n, x) * math.sin(r*x), -a, a)
        v_re += min_vec[n] * vre
        v_im += min_vec[n] * vim
    return v_re, -v_im

mp.dps = 20
z_sum = 0
for i in range(1, 100):
    gamma = float(mp.zetazero(i).imag)
    vre, vim = fhat_c(gamma)
    val = vre**2 + vim**2
    z_sum += 2 * val
print(f"Sum over first 100 zeros: {z_sum}")
