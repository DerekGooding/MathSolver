import numpy as np
from scipy.integrate import quad, fixed_quad
import math
from scipy.special import legendre
from mpmath import mp
mp.dps = 20

a = 0.5
M = 6
def P_n(n, x):
    return legendre(n)(x/a) * math.sqrt((2*n+1)/(2*a))
    
def g_nm(n, m, u):
    val1, _ = fixed_quad(lambda x: P_n(n, x) * P_n(m, x-u), -a+u, a, n=30)
    val2, _ = fixed_quad(lambda x: P_n(m, x) * P_n(n, x-u), -a+u, a, n=30)
    return 0.5 * (val1 + val2)

g0 = g_nm(0, 0, 0.0)
def arch_integrand(u):
    if u == 0: return -2.5 * g0
    return g0 * math.exp(-2*u)/u - g_nm(0, 0, u) * 2 * math.exp(-u/2)/(1 - math.exp(-2*u))
    
val_spatial, _ = quad(arch_integrand, 0, 2*a, limit=100)

def fhat_c(r):
    vre, _ = quad(lambda x: P_n(0, x) * math.cos(r*x), -a, a)
    vim, _ = quad(lambda x: P_n(0, x) * math.sin(r*x), -a, a)
    return vre, -vim

def integrand_fourier(r):
    vre, vim = fhat_c(r)
    h_r = vre**2 + vim**2
    return h_r * float(mp.re(mp.digamma(0.25 + 0.5j * r)))

# Integrate 0 to infinity. Since h(r) decays as 1/r^2 for P0, this converges.
val_fourier, _ = quad(integrand_fourier, 0, 200, limit=200)
val_fourier /= math.pi

print(f"Spatial Arch: {val_spatial}")
print(f"Fourier Arch: {val_fourier}")
print(f"Difference: {val_spatial - val_fourier}")
