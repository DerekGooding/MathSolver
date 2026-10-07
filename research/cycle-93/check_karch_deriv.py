import math

def arch_kern(u):
    if u == 0: return -2.5
    u = abs(u)
    return math.exp(-2*u)/u - 2*math.exp(-u/2)/(1-math.exp(-2*u))

def karch_deriv(u):
    h = 1e-8
    return (arch_kern(u+h) - arch_kern(u-h)) / (2*h)

u_vals = [0.001, 0.01, 0.1, 0.5, 1.0]
for u in u_vals:
    print(f"u={u}: K'={karch_deriv(u)}")
