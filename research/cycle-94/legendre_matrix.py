import numpy as np
import scipy.linalg
from scipy.integrate import quad, fixed_quad
import math
from scipy.special import legendre

a = 0.5
M = 24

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
eigs = scipy.linalg.eigvalsh(R_V)
print(f"M={M}")
print("Legendre minimum eigenvalue on V_a:", eigs[0])
print("All eigenvalues on V_a:", eigs)
