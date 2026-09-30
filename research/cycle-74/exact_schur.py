import math
from collections import defaultdict

def schur_step(U_dict):
    if not U_dict: return None, None, {}
    
    # Earliest arrival
    t1 = min(U_dict.keys())
    r1 = U_dict[t1]
    
    # We must compute S_1(s) = (S_0(s)*e^{s t1} - r1) / (1 - r1 S_0(s)*e^{s t1})
    # Let S_0(s) = sum_j A_j e^{-s t_j}
    # S_0(s)*e^{s t1} = r1 + sum_{t_j > t1} A_j e^{-s (t_j - t1)}
    # Let V(s) = sum_{t_j > t1} A_j e^{-s (t_j - t1)}
    
    V = defaultdict(float)
    for t, A in U_dict.items():
        if t > t1 + 1e-9:
            V[t - t1] = A
            
    # S_1(s) = V(s) / (1 - r1^2 - r1 V(s))
    # S_1(s) = V(s)/(1-r1^2) * [ 1 + (r1/(1-r1^2)) V(s) + ((r1/(1-r1^2)) V(s))^2 + ... ]
    # We only compute terms up to a certain delay to avoid infinite loops
    MAX_DELAY = 3.0
    
    S1 = defaultdict(float)
    
    # Base V(s) / (1-r1^2)
    current_power = defaultdict(float)
    for t, A in V.items():
        if t <= MAX_DELAY:
            current_power[t] = A / (1 - r1**2)
            S1[t] += current_power[t]
            
    # Powers of [ (r1 / (1-r1^2)) V(s) ]
    # We multiply current_power by V(s) and scale
    factor = r1 / (1 - r1**2)
    
    for power in range(1, 5):
        next_power = defaultdict(float)
        for tA, A in current_power.items():
            for tB, B in V.items():
                if tA + tB <= MAX_DELAY:
                    next_power[tA + tB] += A * B * factor
        current_power = next_power
        
        for t, A in current_power.items():
            S1[t] += A
            
        if not current_power:
            break
            
    # Now S1 is the delay spectrum. To get the absolute times,
    # the new "surface" is at t1.
    # So absolute time T = t1 + delay
    U_next = defaultdict(float)
    for d, A in S1.items():
        # Clean up floating point to avoid dictionary explosion
        abs_t = round(t1 + d, 6)
        if abs_t <= 3.0:
            U_next[abs_t] += A
            
    return t1, r1, U_next

w = defaultdict(float)
# prime powers
# 2, 3, 4, 5, 7, 8
w[round(math.log(2), 6)] = -math.log(2) / math.sqrt(2)
w[round(math.log(3), 6)] = -math.log(3) / math.sqrt(3)
w[round(math.log(4), 6)] = -math.log(2) / math.sqrt(4)
w[round(math.log(5), 6)] = -math.log(5) / math.sqrt(5)

U = w
print(f"{'Time':<10} | {'exp(Time)':<10} | {'r_n'}")
print("-" * 40)

for i in range(10):
    if not U: break
    t, r, U = schur_step(U)
    if t is None: break
    print(f"{t:<10.6f} | {math.exp(t):<10.4f} | {r:.6f}")
