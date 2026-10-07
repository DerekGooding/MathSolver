import math

def arch_kern(u):
    if u == 0: return -2.5
    u = abs(u)
    return math.exp(-2*u)/u - 2*math.exp(-u/2)/(1-math.exp(-2*u))

print("u=0.1: ", arch_kern(0.1))
print("u=0.01: ", arch_kern(0.01))
print("u=0.001: ", arch_kern(0.001))
print("u=0.0001: ", arch_kern(0.0001))
