import mpmath as mp
import json

mp.dps = 45

try:
    with open("zeros_5000.json", "r") as f:
        zeros_str = json.load(f)
        zeros = [mp.mpf(s) for s in zeros_str]
except:
    zeros = [mp.im(mp.zetazero(i)) for i in range(1, 1001)]

def diagnose():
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

    zero_sum = mp.mpf(0)
    for gamma in zeros:
        zero_sum += 2 * h(gamma)
        
    pole_term = h(mp.mpc(0, 0.5)) + h(mp.mpc(0, -0.5))
    log_pi_term = -g(0) * mp.log(mp.pi)
    
    def integrand(r):
        return h(r) * mp.re(mp.digamma(0.25 + 0.5 * mp.j * r))
        
    arch_term = (1 / mp.pi) * mp.quad(integrand, [0, mp.inf])
    
    prime_sum = mp.mpf(0)
    max_n = int(mp.exp(T))
    
    for n in range(2, max_n + 1):
        log_n = mp.log(n)
        g_val = g(log_n)
        if g_val <= 0: continue
            
        is_pp, p = False, 0
        for i in range(2, int(mp.sqrt(n)) + 2):
            if i > n: break
            if n % i == 0:
                p, temp = i, n
                while temp % p == 0: temp //= p
                if temp == 1: is_pp = True
                break
        if not is_pp and p == 0:
            p = n; is_pp = True
            
        if is_pp:
            prime_sum += 2 * mp.log(p) * mp.exp(-0.5 * log_n) * g_val
            
    # Base RHS
    rhs_base = pole_term + log_pi_term + arch_term - prime_sum
    
    # Claim 1: factor 2 from symmetrization
    # If the Prime sum was missing a factor of 2
    rhs_no_factor_2 = pole_term + log_pi_term + arch_term - (prime_sum / 2)
    
    # Claim 2: sign of the Gamma'/Gamma term
    # If arch_term had the opposite sign
    rhs_wrong_sign = pole_term + log_pi_term - arch_term - prime_sum
    
    # What if we combined the errors?
    rhs_combined = pole_term + log_pi_term - arch_term - (prime_sum / 2)
    
    print(f"Base RHS: {rhs_base}")
    print(f"Zero Sum (LHS): {zero_sum}")
    print(f"RHS without factor 2 in prime sum: {rhs_no_factor_2}")
    print(f"RHS with wrong sign of Arch term: {rhs_wrong_sign}")
    print(f"RHS combined (no factor 2, wrong sign): {rhs_combined}")
    
    # Let's search for -5.83
    # Maybe the pole term was not included?
    print(f"RHS without pole term: {log_pi_term + arch_term - prime_sum}")
    
    # Maybe h(r) = 4 sin^2(6r) / r^2 was defined differently?
    # What if h(r) = (sin(6r)/r)^2 ?
    # Then it's off by a factor of 4.
    print(f"Base RHS / 4: {rhs_base / 4}")

diagnose()
