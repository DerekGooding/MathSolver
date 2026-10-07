import math
from scipy.special import digamma

def m_full(r):
    return digamma(0.25 + 0.5j*r).real - math.log(math.pi) - math.sqrt(2)*math.log(2)*math.cos(r*math.log(2))

for r in [0, 5, 10, 14.13, 15, 20, 25, 30]:
    print(f"r={r:5.2f}: {m_full(r):.5f}")
