import numpy as np
import scipy.linalg
from scipy.integrate import dblquad, quad
import math
from scipy.special import legendre

a = 0.5
M = 8

def P_n(n, x):
    return legendre(n)(x/a) * np.sqrt((2*n+1)/(2*a))

A = np.zeros(M)
B = np.zeros(M)
for n in range(M):
    A[n] = quad(lambda x: P_n(n, x) * math.exp(-x/2), -a, a)[0]
    B[n] = quad(lambda x: P_n(n, x) * math.exp(x/2), -a, a)[0]

def arch_kern(u):
    if u == 0: return -2.5
    u = abs(u)
    return math.exp(-2*u)/u - 2*math.exp(-u/2)/(1-math.exp(-2*u))

R = np.zeros((M, M))
for n in range(M):
    for m in range(M):
        # archimedean
        val, _ = dblquad(lambda y, x: arch_kern(x-y) * P_n(n, x) * P_n(m, y), -a, a, lambda x: -a, lambda x: a)
        # log pi
        if n == m:
            val -= math.log(math.pi)
        # prime
        # int P_n(x) P_n(x - log2) dx.  x in [-0.5, 0.5], x-log2 in [-0.5, 0.5] => x in [log2-0.5, 0.5]
        L = math.log(2)
        p_val, _ = quad(lambda x: P_n(n, x) * P_n(m, x-L), L-a, a)
        p_val += quad(lambda x: P_n(m, x) * P_n(n, x-L), L-a, a)[0] # symmetrize
        
        val -= L * p_val / math.sqrt(2)
        R[n, m] = val

C = np.vstack((A, B))
U, S, Vh = scipy.linalg.svd(C)
V = Vh[2:].T

R_V = V.T @ R @ V
eigs = scipy.linalg.eigvalsh(R_V)
print("Legendre minimum eigenvalue:", eigs[0])
