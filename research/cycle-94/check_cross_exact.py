import numpy as np
from scipy.integrate import quad, fixed_quad
import math
from scipy.special import legendre
from mpmath import mp
mp.dps = 20

a = 0.5
def P_n(n, x):
    return legendre(n)(x/a) * math.sqrt((2*n+1)/(2*a))
L = math.log(2)

def g_nm(n, m, u):
    val1, _ = fixed_quad(lambda x: P_n(n, x) * P_n(m, x-u), -a+u, a, n=30)
    val2, _ = fixed_quad(lambda x: P_n(m, x) * P_n(n, x-u), -a+u, a, n=30)
    return 0.5 * (val1 + val2)

def spatial_arch(n, m):
    g0 = g_nm(n, m, 0.0)
    def arch_integrand(u):
        if u == 0: return -2.5 * g0
        return g0 * math.exp(-2*u)/u - g_nm(n, m, u) * 2 * math.exp(-u/2)/(1 - math.exp(-2*u))
    val, _ = quad(arch_integrand, 0, 2*a, limit=100)
    return val

def fourier_arch(n, m):
    def fhat_re(k, r):
        v, _ = quad(lambda x: P_n(k, x) * math.cos(r*x), -a, a, limit=100)
        return v
    def fhat_im(k, r):
        v, _ = quad(lambda x: P_n(k, x) * math.sin(r*x), -a, a, limit=100)
        return -v
    
    def integrand(r):
        re_n, im_n = fhat_re(n, r), fhat_im(n, r)
        re_m, im_m = fhat_re(m, r), fhat_im(m, r)
        h_r = re_n * re_m + im_n * im_m
        return h_r * float(mp.re(mp.digamma(0.25 + 0.5j * r)))
    
    val, _ = quad(integrand, 0, 200, limit=200)
    return val / math.pi

s = spatial_arch(0, 1)
f = fourier_arch(0, 1)
print(f"(0,1) Spatial: {s:.4f}  Fourier(200): {f:.4f}")

s = spatial_arch(0, 2)
f = fourier_arch(0, 2)
print(f"(0,2) Spatial: {s:.4f}  Fourier(200): {f:.4f}")

s = spatial_arch(1, 1)
f = fourier_arch(1, 1)
print(f"(1,1) Spatial: {s:.4f}  Fourier(200): {f:.4f}")
