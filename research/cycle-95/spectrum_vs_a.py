import numpy as np
import scipy.linalg
from scipy.integrate import quad, fixed_quad
import math
from scipy.special import legendre

def get_primes_lam(N):
    lam = [0.0] * (N + 1)
    sieve = list(range(N + 1))
    for p in range(2, N + 1):
        if sieve[p] == p:
            for m in range(p, N + 1, p):
                if sieve[m] == m:
                    sieve[m] = p
            pk = p
            while pk <= N:
                lam[pk] = math.log(p)
                pk *= p
    return lam

M = 24
a_vals = [0.5, 1.0, 1.5, 2.0, 3.0]

for a in a_vals:
    def P_n(n, x):
        return legendre(n)(x/a) * math.sqrt((2*n+1)/(2*a))

    A = np.zeros(M)
    B = np.zeros(M)
    for n in range(M):
        A[n] = quad(lambda x: P_n(n, x) * math.exp(-x/2), -a, a)[0]
        B[n] = quad(lambda x: P_n(n, x) * math.exp(x/2), -a, a)[0]

    R = np.zeros((M, M))
    Nmax = int(math.exp(2*a)) + 1
    lam = get_primes_lam(Nmax)

    def g_nm(n, m, u):
        if u >= 2*a: return 0.0
        val1, _ = fixed_quad(lambda x: P_n(n, x) * P_n(m, x-u), -a+u, a, n=40)
        val2, _ = fixed_quad(lambda x: P_n(m, x) * P_n(n, x-u), -a+u, a, n=40)
        return 0.5 * (val1 + val2)

    for n in range(M):
        for m in range(n, M):
            g0 = g_nm(n, m, 0.0)
            def arch_integrand(u):
                if u == 0: return -2.5 * g0
                return g0 * math.exp(-2*u)/u - g_nm(n, m, u) * 2 * math.exp(-u/2)/(1 - math.exp(-2*u))
            
            val, _ = quad(arch_integrand, 0, 2*a, limit=100)
            val -= g0 * math.log(math.pi)
            
            prime_sum = 0.0
            for k in range(2, Nmax + 1):
                if lam[k] > 0:
                    L = math.log(k)
                    if L < 2*a:
                        prime_sum += 2 * (lam[k] / math.sqrt(k)) * g_nm(n, m, L)
            
            val -= prime_sum
            R[n, m] = val
            if n != m:
                R[m, n] = val

    C = np.vstack((A, B))
    U, S, Vh = scipy.linalg.svd(C)
    V = Vh[2:].T
    
    R_V = V.T @ R @ V
    eigs = scipy.linalg.eigvalsh(R_V)
    neg_eigs = eigs[eigs < 0]
    
    print(f"--- a = {a} (2a = {2*a}) ---")
    print(f"Total Negative Eigenvalues: {len(neg_eigs)}")
    print(f"Negative Eigenvalues: {neg_eigs}")
    print(f"Smallest Positive Eigenvalues: {eigs[eigs >= 0][:3]}")
    print()
