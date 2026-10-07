import math
import cmath
from scipy.special import digamma

def m(r):
    val = digamma(0.25 + 0.5j*r)
    return val.real - math.log(math.pi)

print("r=0:", m(0))
for r in [0, 10, 14.13, 20, 30, 50, 100]:
    print(f"r={r}: {m(r)}")
