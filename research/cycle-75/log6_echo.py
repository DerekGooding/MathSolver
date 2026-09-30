import math
from collections import defaultdict

def schur_step(U_dict, current_t):
    if not U_dict: return None, None, {}
    
    # Earliest arrival delay (relative to current_t)
    d1 = min(U_dict.keys())
    r1 = U_dict[d1]
    
    # Absolute time of this reflector
    abs_t1 = round(current_t + d1, 6)
    
    V = defaultdict(float)
    for d, A in U_dict.items():
        if d > d1 + 1e-9:
            V[round(d - d1, 6)] = A
            
    MAX_DELAY = 5.0
    
    S1 = defaultdict(float)
    
    current_power = defaultdict(float)
    for d, A in V.items():
        if d <= MAX_DELAY:
            current_power[d] = A / (1 - r1**2)
            S1[d] += current_power[d]
            
    factor = r1 / (1 - r1**2)
    
    for power in range(1, 4): # Up to cubic interaction
        next_power = defaultdict(float)
        for dA, A in current_power.items():
            for dB, B in V.items():
                d_new = round(dA + dB, 6)
                if d_new <= MAX_DELAY:
                    next_power[d_new] += A * B * factor
        current_power = next_power
        
        for d, A in current_power.items():
            S1[d] += A
            
        if not current_power:
            break
            
    return abs_t1, r1, S1

w = defaultdict(float)
w[round(math.log(2), 6)] = -math.log(2) / math.sqrt(2)
w[round(math.log(3), 6)] = -math.log(3) / math.sqrt(3)
w[round(math.log(4), 6)] = -math.log(2) / 2.0
w[round(math.log(5), 6)] = -math.log(5) / math.sqrt(5)
w[round(math.log(6), 6)] = 0.0 # No prime power at 6

U = w
current_t = 0.0
print(f"{'Abs Time':<10} | {'exp(Time)':<10} | {'r_n'}")
print("-" * 40)

for i in range(15):
    if not U: break
    abs_t1, r1, U = schur_step(U, current_t)
    if abs_t1 is None: break
    
    val_exp = math.exp(abs_t1)
    print(f"{abs_t1:<10.6f} | {val_exp:<10.4f} | {r1:.6f}")
    
    current_t = abs_t1
    
