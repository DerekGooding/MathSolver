import mpmath as mp
import json

mp.dps = 45

# Load a smaller number of zeros for testing
# (Cycle 85 probably didn't use 5000 zeros, maybe 500 or 1000)
try:
    with open("zeros_5000.json", "r") as f:
        zeros_str = json.load(f)
        zeros = [mp.mpf(s) for s in zeros_str]
except:
    zeros = [mp.im(mp.zetazero(i)) for i in range(1, 1001)]

def compute_cycle_85():
    T = 12
    def h(r):
        if mp.almosteq(r, 0):
            return mp.mpf(T**2)
        return 2 * (1 - mp.cos(r * T)) / (r**2)
        
    def g(u):
        abs_u = mp.fabs(u)
        if abs_u <= T:
            return T - abs_u
        return mp.mpf(0)

    # LHS zero sum
    zero_sum = mp.mpf(0)
    for gamma in zeros:
        zero_sum += 2 * h(gamma)
        
    pole_term = h(mp.mpc(0, 0.5)) + h(mp.mpc(0, -0.5))
    log_pi_term = -g(0) * mp.log(mp.pi)
    
    def integrand(r):
        return h(r) * mp.re(mp.digamma(0.25 + 0.5 * mp.j * r))
        
    # We might need to handle the infinite integral properly
    # h(r) decays as 1/r^2, so it's a bit slow.
    arch_term = (1 / mp.pi) * mp.quad(integrand, [0, mp.inf])
    
    prime_sum = mp.mpf(0)
    max_n = int(mp.exp(T))
    
    for n in range(2, max_n + 1):
        log_n = mp.log(n)
        g_val = g(log_n)
        if g_val <= 0:
            continue
            
        is_pp = False
        p = 0
        for i in range(2, int(mp.sqrt(n)) + 2):
            if i > n: break
            if n % i == 0:
                p = i
                temp = n
                while temp % p == 0:
                    temp //= p
                if temp == 1:
                    is_pp = True
                break
        if not is_pp and p == 0:
            p = n
            is_pp = True
            
        if is_pp:
            lambda_n = mp.log(p)
            term = 2 * lambda_n * mp.exp(-0.5 * log_n) * g_val
            prime_sum += term
            
    rhs = pole_term + log_pi_term + arch_term - prime_sum
    print(f"Cycle 85 Diagnosis:")
    print(f"LHS (Zero sum over {len(zeros)} zeros) = {zero_sum}")
    print(f"RHS = {rhs}")
    print(f"Residual = {zero_sum - rhs}")
    print(f"  Pole Term: {pole_term}")
    print(f"  Log Pi Term: {log_pi_term}")
    print(f"  Archimedean: {arch_term}")
    print(f"  Prime Sum (-): {prime_sum}")
    
compute_cycle_85()
