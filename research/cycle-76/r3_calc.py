import math
from collections import defaultdict

def schur_step(U_dict, current_t):
    if not U_dict: return None, None, {}
    d1 = min(U_dict.keys())
    r1 = U_dict[d1]
    abs_t1 = current_t + d1
    
    V = {d - d1: A for d, A in U_dict.items() if d > d1 + 1e-9}
    
    S1 = defaultdict(float)
    # Linear term V / (1 - r1^2)
    for d, A in V.items():
        S1[d] += A / (1 - r1**2)
        
    # Quadratic term r1 * V^2 / (1 - r1^2)^2
    for dA, A in V.items():
        for dB, B in V.items():
            S1[dA + dB] += A * B * r1 / ((1 - r1**2)**2)
            
    return abs_t1, r1, S1

w = {}
w[math.log(2)] = -math.log(2) / math.sqrt(2)
w[math.log(3)] = -math.log(3) / math.sqrt(3)
w[math.log(4)] = -math.log(2) / 2.0

U = w
current_t = 0.0

for i in range(3):
    abs_t, r, U = schur_step(U, current_t)
    print(f"Reflector {i+1} at {abs_t:.5f} (exp={math.exp(abs_t):.1f}): r = {r:.5f}")
    current_t = abs_t
