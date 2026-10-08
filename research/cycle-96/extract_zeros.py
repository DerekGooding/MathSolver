import numpy as np
import scipy.linalg
from scipy.integrate import quad, fixed_quad
import math
from scipy.special import legendre, spherical_jn
from mpmath import mp

# We will use the exact spherical Bessel formula for the Fourier transform!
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
a = 3.0 # 2a = 6.0
Nmax = int(math.exp(2*a)) + 1
lam = get_primes_lam(Nmax)

def P_n(n, x):
    return legendre(n)(x/a) * math.sqrt((2*n+1)/(2*a))

A = np.zeros(M)
B = np.zeros(M)
for n in range(M):
    A[n] = quad(lambda x: P_n(n, x) * math.exp(-x/2), -a, a)[0]
    B[n] = quad(lambda x: P_n(n, x) * math.exp(x/2), -a, a)[0]

R = np.zeros((M, M))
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
eigs, evecs = scipy.linalg.eigh(R_V)

print(f"Eigenvalues: {eigs[:5]}")

# Extract Riemann Zeros to compare
mp.dps = 20
true_zeros = [float(mp.zetazero(i).imag) for i in range(1, 10)]

# Analyze the Fourier transform of the dominant negative eigenvector
# fhat(r) = sqrt(2a) * sum c_n sqrt(2n+1) (-i)^n j_n(ar)
for ev_idx in range(3): # Check the first 3 negative eigenvectors
    c = V @ evecs[:, ev_idx]
    
    def fhat_sq(r):
        real_part = 0.0
        imag_part = 0.0
        for n in range(M):
            term = c[n] * math.sqrt(2*n+1) * spherical_jn(n, a * r)
            if n % 4 == 0:
                real_part += term
            elif n % 4 == 1:
                imag_part -= term
            elif n % 4 == 2:
                real_part -= term
            elif n % 4 == 3:
                imag_part += term
        
        real_part *= math.sqrt(2*a)
        imag_part *= math.sqrt(2*a)
        return real_part**2 + imag_part**2

    # Find roots/peaks
    r_vals = np.linspace(0, 50, 5000)
    h_vals = [fhat_sq(r) for r in r_vals]
    
    # Find local minima (roots) and local maxima (peaks)
    from scipy.signal import find_peaks
    peaks, _ = find_peaks(h_vals)
    roots, _ = find_peaks([-h for h in h_vals])
    
    print(f"\nEigenvector {ev_idx} (eval={eigs[ev_idx]}):")
    print("Peaks of |fhat(r)|^2:")
    for p in peaks[:5]:
        print(f"  {r_vals[p]:.4f}")
    
    print("Roots of |fhat(r)|^2:")
    for r in roots[:5]:
        print(f"  {r_vals[r]:.4f}")

print("\nTrue Riemann Zeros:")
for z in true_zeros:
    print(f"  {z:.4f}")
