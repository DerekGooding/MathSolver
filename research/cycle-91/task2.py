import mpmath as mp
import time

mp.dps = 45

print("Precomputing 5000 Riemann zeros...")
start = time.time()
zeros = [mp.zetazero(i) for i in range(1, 5001)]
print(f"Precomputed 5000 zeros in {time.time() - start:.2f} seconds.")

def compute_explicit_formula_fejer(T):
    print(f"\n--- Testing Fejer kernel T = {T} ---")
    
    # h(r) = 2 * (1 - cos(rT)) / (T * r^2)
    def h(r):
        if mp.almosteq(r, 0):
            return mp.mpf(T)
        return 2 * (1 - mp.cos(r * T)) / (T * r**2)
        
    # g(u) = 1 - |u|/T for |u| <= T, 0 otherwise
    def g(u):
        abs_u = mp.fabs(u)
        if abs_u <= T:
            return 1 - abs_u / T
        return mp.mpf(0)

    zero_sum = mp.mpf(0)
    for z in zeros:
        gamma = mp.im(z)
        zero_sum += 2 * h(gamma)
        
    last_gamma = mp.im(zeros[-1])
    print(f"Last gamma used: {last_gamma}")
    
    # Pole terms h(i/2) + h(-i/2)
    pole_term = h(mp.mpc(0, 0.5)) + h(mp.mpc(0, -0.5))
    
    log_pi_term = -g(0) * mp.log(mp.pi)
    
    def integrand(r):
        return h(r) * mp.re(mp.digamma(0.25 + 0.5 * mp.j * r))
        
    arch_term = (1 / mp.pi) * mp.quad(integrand, [0, mp.inf])
    
    prime_sum = mp.mpf(0)
    max_n = int(mp.exp(T))
    print(f"Max n for prime sum: {max_n}")
    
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
    print(f"LHS (Zero sum) = {zero_sum}")
    print(f"RHS = {rhs}")
    print(f"Residual = {zero_sum - rhs}")
    print(f"  Pole Term: {pole_term}")
    print(f"  Log Pi Term: {log_pi_term}")
    print(f"  Archimedean: {arch_term}")
    print(f"  Prime Sum (-): {prime_sum}")

compute_explicit_formula_fejer(1)
compute_explicit_formula_fejer(2)
compute_explicit_formula_fejer(5)
