import mpmath as mp
import json
import time

mp.dps = 45

print("Loading zeros...")
with open("zeros_5000.json", "r") as f:
    zeros_str = json.load(f)
zeros = [mp.mpf(s) for s in zeros_str]

def compute_explicit_formula_gaussian(a):
    print(f"\n--- Testing Gaussian h(r) = exp(-{a} r^2) ---")
    
    def h(r):
        return mp.exp(-a * r**2)
        
    def g(u):
        return 1 / (2 * mp.sqrt(a * mp.pi)) * mp.exp(-u**2 / (4 * a))

    zero_sum = mp.mpf(0)
    for gamma in zeros:
        zero_sum += 2 * h(gamma)
        
    last_gamma = zeros[-1]
    
    # Estimate truncation error. Int_{gamma_max}^infty 2 * h(r) n(r) dr
    # n(r) ~ 1/2pi * log(r / 2pi)
    def trunc_integrand(r):
        return 2 * h(r) * (1 / (2 * mp.pi)) * mp.log(r / (2 * mp.pi))
    trunc_error = mp.quad(trunc_integrand, [last_gamma, mp.inf])
    
    pole_term = h(mp.mpc(0, 0.5)) + h(mp.mpc(0, -0.5))
    log_pi_term = -g(0) * mp.log(mp.pi)
    
    def integrand(r):
        return h(r) * mp.re(mp.digamma(0.25 + 0.5 * mp.j * r))
        
    arch_term = (1 / mp.pi) * mp.quad(integrand, [0, mp.inf])
    
    prime_sum = mp.mpf(0)
    u_max = mp.sqrt(200 * a * mp.log(10))
    max_n = int(mp.exp(u_max)) + 1
    
    for n in range(2, max_n):
        log_n = mp.log(n)
        g_val = g(log_n)
        if g_val < 1e-45:
            continue
            
        is_pp = False
        p = 0
        k = 0
        for i in range(2, int(mp.sqrt(n)) + 2):
            if i > n: break
            if n % i == 0:
                p = i
                temp = n
                k = 0
                while temp % p == 0:
                    temp //= p
                    k += 1
                if temp == 1:
                    is_pp = True
                break
        if not is_pp and p == 0:
            p = n
            k = 1
            is_pp = True
            
        if is_pp:
            lambda_n = mp.log(p)
            term = 2 * lambda_n * mp.exp(-0.5 * log_n) * g_val
            prime_sum += term
        
    rhs = pole_term + log_pi_term + arch_term - prime_sum
    print(f"LHS (Zero sum) = {zero_sum}")
    print(f"RHS = {rhs}")
    print(f"Residual = {zero_sum - rhs}")
    print(f"Truncation Error = {trunc_error}")
    print(f"  Pole Term: {pole_term}")
    print(f"  Log Pi Term: {log_pi_term}")
    print(f"  Archimedean: {arch_term}")
    print(f"  Prime Sum (-): {prime_sum}")
    
compute_explicit_formula_gaussian(1)
compute_explicit_formula_gaussian(0.2)
compute_explicit_formula_gaussian(0.05)
compute_explicit_formula_gaussian(0.01)
