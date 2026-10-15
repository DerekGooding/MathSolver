import numpy as np
import scipy.linalg
from scipy.integrate import quad, fixed_quad
import math
from scipy.special import legendre

a = 0.5
def P_n(n, x):
    return legendre(n)(x/a) * math.sqrt((2*n+1)/(2*a))
L = math.log(2)

A0 = quad(lambda x: P_n(0, x) * math.exp(-x/2), -a, a)[0]
pole = 2 * A0**2

def g_nm(n, m, u):
    val1, _ = fixed_quad(lambda x: P_n(n, x) * P_n(m, x-u), -a+u, a, n=30)
    val2, _ = fixed_quad(lambda x: P_n(m, x) * P_n(n, x-u), -a+u, a, n=30)
    return 0.5 * (val1 + val2)

g0 = g_nm(0, 0, 0.0)
def arch_integrand(u):
    if u == 0: return -2.5 * g0
    return g0 * math.exp(-2*u)/u - g_nm(0, 0, u) * 2 * math.exp(-u/2)/(1 - math.exp(-2*u))
    
val, _ = quad(arch_integrand, 0, 2*a, limit=100)
logterm = -g0 * math.log(math.pi)
primeterm = -math.sqrt(2) * L * g_nm(0, 0, L)

R00 = val + logterm + primeterm
print(f"Pole: {pole}")
print(f"Arch: {val}")
print(f"Log: {logterm}")
print(f"Prime: {primeterm}")
print(f"R00: {R00}")
print(f"Total zero sum: {pole + R00}")

# Fourier side check
def fhat(r):
    val, _ = quad(lambda x: P_n(0, x) * math.cos(r*x), -a, a)
    return val

z_sum = 0
for g in range(1, 100):
    z_sum += 2 * fhat(g*14.1347)**2
# We won't use exact zeros, just a quick test
