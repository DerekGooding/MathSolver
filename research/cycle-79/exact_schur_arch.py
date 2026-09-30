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

def run_exact_schur_with_arch():
    w = defaultdict(float)
    
    # Exact prime data
    w[math.log(2)] += -math.log(2) / math.sqrt(2)
    w[math.log(3)] += -math.log(3) / math.sqrt(3)
    w[math.log(4)] += -math.log(2) / 2.0
    
    # Exact Archimedean drift evaluated at the same delay times!
    # Wait, the scattering data has delays at log 2, log 3, log 4.
    # We must add the continuous term W_arch evaluated at these times.
    # W_arch(t) + W_poles(t) = e^{t/2} / (e^{2t} - 1) + 2 \cosh(t/2)
    # Let's use the exact positive form derived in Cycle 77
    def W_cont(t):
        return math.exp(t/2) / (math.exp(2*t) - 1) + 2 * math.cosh(t/2)
        
    w[math.log(2)] += W_cont(math.log(2))
    w[math.log(3)] += W_cont(math.log(3))
    w[math.log(4)] += W_cont(math.log(4))
    
    U = w
    current_t = 0.0

    for i in range(3):
        abs_t, r, U = schur_step(U, current_t)
        print(f"Reflector {i+1} at {abs_t:.5f} (exp={math.exp(abs_t):.1f}): r = {r:.5f}")
        current_t = abs_t

run_exact_schur_with_arch()
